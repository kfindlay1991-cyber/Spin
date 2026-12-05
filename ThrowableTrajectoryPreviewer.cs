using System.Collections.Generic;
using UnityEngine;

[RequireComponent(typeof(LineRenderer))]
public class ThrowableTrajectoryPreviewer : MonoBehaviour
{
    [Header("Simulation Settings")]
    public int maxSteps = 120;
    public float timeStep = 0.02f;
    public float airDensity = 1.225f;
    public float crossSectionArea = 0.01f;
    public LayerMask collisionMask = ~0;

    [Header("Visual Indicators")]
    public Transform impactMarker;

    private LineRenderer lineRenderer;

    void Awake()
    {
        lineRenderer = GetComponent<LineRenderer>();
        lineRenderer.positionCount = 0;
        if (impactMarker != null) impactMarker.gameObject.SetActive(false);
    }

    public void UpdateTrajectory(
        ThrowableData config,
        Vector3 startPosition,
        Vector3 throwDirection,
        float throwImpulse,
        Vector3 spinAxis,
        float spinSpeed)
    {
        if (config == null)
        {
            HideTrajectory();
            return;
        }

        float totalMass = Mathf.Max(0.01f, config.emptyMass_kg + config.contentMass_kg);
        Vector3 currentPos = startPosition;
        Vector3 currentVel = throwDirection.normalized * (throwImpulse / totalMass);
        Vector3 angularVel = spinAxis.normalized * spinSpeed;

        List<Vector3> points = new List<Vector3> { currentPos };
        bool hitSurface = false;

        for (int i = 0; i < maxSteps; i++)
        {
            float speed = currentVel.magnitude;
            Vector3 netForce = Physics.gravity * totalMass;

            if (speed > 0.01f)
            {
                // 1. Aerodynamic Drag (Fd = 0.5 * rho * v^2 * Cd * A)
                float activeDrag = config.dragCoeff;
                if (config.shapeType == "Cylinder" && config.throwStyle == "Tumble")
                {
                    activeDrag *= 0.825f; // Average effective drag across a tumbling cycle
                }

                float dragMag = 0.5f * airDensity * (speed * speed) * activeDrag * crossSectionArea;
                netForce += -currentVel.normalized * dragMag;

                // 2. Magnus Lift Force
                if (config.magnusLift > 0f)
                {
                    netForce += Vector3.Cross(angularVel, currentVel) * config.magnusLift * 0.01f;
                }
            }

            // Semi-implicit Euler integration matching FixedUpdate
            Vector3 acceleration = netForce / totalMass;
            Vector3 nextVel = currentVel + acceleration * timeStep;
            Vector3 nextPos = currentPos + nextVel * timeStep;

            // Check for collision along segment
            Vector3 stepDelta = nextPos - currentPos;
            float stepDist = stepDelta.magnitude;

            if (stepDist > 0.0001f && Physics.Raycast(currentPos, stepDelta.normalized, out RaycastHit hit, stepDist, collisionMask))
            {
                points.Add(hit.point);
                hitSurface = true;

                if (impactMarker != null)
                {
                    impactMarker.gameObject.SetActive(true);
                    impactMarker.position = hit.point + hit.normal * 0.02f;
                    impactMarker.up = hit.normal;
                }
                break;
            }

            points.Add(nextPos);
            currentPos = nextPos;
            currentVel = nextVel;
        }

        if (!hitSurface && impactMarker != null)
        {
            impactMarker.gameObject.SetActive(false);
        }

        lineRenderer.positionCount = points.Count;
        lineRenderer.SetPositions(points.ToArray());
    }

    public void HideTrajectory()
    {
        lineRenderer.positionCount = 0;
        if (impactMarker != null) impactMarker.gameObject.SetActive(false);
    }
}
