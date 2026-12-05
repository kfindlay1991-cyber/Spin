using UnityEngine;

[System.Serializable]
public class ThrowableData
{
    public string id;
    public string displayName;
    public string shapeType;       // "Sphere" or "Cylinder"
    public string throwStyle;      // "Spin", "Spiral", or "Tumble"
    public string material;
    public float emptyMass_kg;
    public float contentMass_kg;
    public float fillRatio;        // 0.0 to 1.0
    public float dragCoeff;
    public float magnusLift;
    public float sloshInstability;
    public float restitution;
    public float breakImpulse;
    public string payloadEffect;
}

[RequireComponent(typeof(Rigidbody), typeof(Collider))]
public class ThrowablePhysicsController : MonoBehaviour
{
    [Header("Configuration")]
    public ThrowableData config;
    public float airDensity = 1.225f; // Standard sea-level air density (kg/m^3)
    public float crossSectionArea = 0.01f; // Approximate frontal area (m^2)

    private Rigidbody rb;
    private bool isBroken = false;
    private float totalMass;

    void Awake()
    {
        rb = GetComponent<Rigidbody>();
    }

    public void InitializeAndThrow(ThrowableData data, Vector3 throwDirection, float throwImpulse, Vector3 spinAxis, float spinSpeed)
    {
        config = data;
        isBroken = false;

        // 1. Set Total Mass & Material Bounce
        totalMass = Mathf.Max(0.01f, config.emptyMass_kg + config.contentMass_kg);
        rb.mass = totalMass;
        rb.linearDamping = 0f; // Handled manually via aerodynamic drag formula
        rb.angularDamping = 0.05f;

        PhysicsMaterial physMat = new PhysicsMaterial();
        physMat.bounciness = config.restitution;
        physMat.bounceCombine = PhysicsMaterialCombine.Maximum;
        GetComponent<Collider>().material = physMat;

        // 2. Apply Launch Velocity (v = J / m)
        float launchSpeed = throwImpulse / totalMass;
        rb.linearVelocity = throwDirection.normalized * launchSpeed;

        // 3. Apply Initial Spin / Gyroscopic Stability
        rb.angularVelocity = spinAxis.normalized * spinSpeed;
    }

    void FixedUpdate()
    {
        if (isBroken || config == null) return;

        Vector3 velocity = rb.linearVelocity;
        float speed = velocity.magnitude;

        if (speed > 0.01f)
        {
            ApplyAerodynamicDrag(velocity, speed);
            ApplyMagnusEffect(velocity);
        }

        ApplyLiquidSlosh();
    }

    private void ApplyAerodynamicDrag(Vector3 velocity, float speed)
    {
        // Formula: Fd = 0.5 * rho * v^2 * Cd * A
        float activeDragCoeff = config.dragCoeff;

        // If a cylinder is tumbling, drag fluctuates between end-on and broadside
        if (config.shapeType == "Cylinder" && config.throwStyle == "Tumble")
        {
            float alignment = Mathf.Abs(Vector3.Dot(transform.up, velocity.normalized));
            activeDragCoeff = Mathf.Lerp(config.dragCoeff, config.dragCoeff * 0.65f, alignment);
        }

        float dragMagnitude = 0.5f * airDensity * (speed * speed) * activeDragCoeff * crossSectionArea;
        Vector3 dragForce = -velocity.normalized * dragMagnitude;
        rb.AddForce(dragForce, ForceMode.Force);
    }

    private void ApplyMagnusEffect(Vector3 velocity)
    {
        if (config.magnusLift <= 0f) return;

        // Formula: Fm proportional to (AngularVelocity x LinearVelocity)
        Vector3 magnusForce = Vector3.Cross(rb.angularVelocity, velocity) * config.magnusLift * 0.01f;
        rb.AddForce(magnusForce, ForceMode.Force);
    }

    private void ApplyLiquidSlosh()
    {
        // Peaks at fillRatio = 0.5; equals 0.0 when empty (0) or completely full (1)
        float activeWobble = config.sloshInstability * 4f * config.fillRatio * (1f - config.fillRatio);

        if (activeWobble > 0.001f)
        {
            Vector3 randomSloshTorque = Random.insideUnitSphere * activeWobble * totalMass * 2.5f;
            rb.AddTorque(randomSloshTorque, ForceMode.Force);
        }
    }

    void OnCollisionEnter(Collision collision)
    {
        if (isBroken || config == null) return;

        // Calculate Impact Impulse: J = m * relativeSpeed
        float impactSpeed = collision.relativeVelocity.magnitude;
        float impactForce = totalMass * impactSpeed;

        if (impactForce >= config.breakImpulse)
        {
            TriggerRupture(collision.contacts[0].point);
        }
    }

    private void TriggerRupture(Vector3 impactPoint)
    {
        isBroken = true;
        Debug.Log($"[{config.displayName}] shattered/ruptured at {impactPoint}! Triggering: {config.payloadEffect}");
        
        // Instantiate particle effects, splash decals, or damage zones based on config.payloadEffect
        Destroy(gameObject);
    }
}
