using System.Collections.Generic;
using UnityEngine;

[System.Serializable]
public class ThrowableConfigList
{
    public List<ThrowableData> throwables;
}

public class ThrowableConfigLoader : MonoBehaviour
{
    [Header("JSON File Reference")]
    public TextAsset throwablesJsonFile;

    private Dictionary<string, ThrowableData> database = new Dictionary<string, ThrowableData>();

    void Awake()
    {
        LoadDatabase();
    }

    public void LoadDatabase()
    {
        database.Clear();

        if (throwablesJsonFile == null)
        {
            Debug.LogError("[ThrowableConfigLoader] No JSON TextAsset assigned!");
            return;
        }

        ThrowableConfigList parsedList = JsonUtility.FromJson<ThrowableConfigList>(throwablesJsonFile.text);

        if (parsedList != null && parsedList.throwables != null)
        {
            foreach (ThrowableData item in parsedList.throwables)
            {
                if (!database.ContainsKey(item.id))
                {
                    database.Add(item.id, item);
                }
            }
            Debug.Log($"[ThrowableConfigLoader] Loaded {database.Count} throwable presets.");
        }
    }

    public ThrowableData GetConfig(string id)
    {
        if (database.TryGetValue(id, out ThrowableData data))
        {
            return data;
        }

        Debug.LogWarning($"[ThrowableConfigLoader] ID '{id}' not found in database.");
        return null;
    }

    public List<ThrowableData> GetAllConfigs()
    {
        return new List<ThrowableData>(database.Values);
    }
}
