Build an original two-seat roadster from a low chassis, tapered nose, open cockpit, and rounded fenders. Keep four wheel pivots separate for steering and spin. Share one URP Lit material atlas across the body and trim. Give the tunnel a baked light rhythm, a wet asphalt material with broad reflection highlights, and pooled rain streaks. Use an emissive strip for brake lights and a short pooled spray burst.

Record the final approach as timestamped chassis and wheel poses. Replay a visual-only clone, ease through the last braking frames, and hold the final pose. Start the results reveal on the held frame. Keep the results canvas active while the race clock is stopped. Use unscaled time so accessibility changes work during the reveal.

Attach this to the replay UI. Call Begin after braking playback parks the clone. Route the accessibility toggle to SetReducedMotion and your supported thermal provider to SetHot on the main thread. Assign the results panel, its rest position, and optional replay effects in the Inspector.

```csharp
using UnityEngine;

public sealed class FinishReveal : MonoBehaviour
{
    [SerializeField] RectTransform panel;
    [SerializeField] Vector2 rest;
    [SerializeField] GameObject optionalEffects;
    bool reduced, hot;
    float elapsed = 1f;

    public void Begin()
    {
        elapsed = 0f;
        panel.gameObject.SetActive(true);
        Apply();
    }

    public void SetReducedMotion(bool value)
    {
        reduced = value;
        if (value) elapsed = 1f;
        Apply();
    }

    public void SetHot(bool value)
    {
        hot = value;
        Apply();
    }

    void Update()
    {
        if (elapsed >= 1f) return;
        elapsed += Time.unscaledDeltaTime / 0.3f;
        Apply();
    }

    void Apply()
    {
        float t = Mathf.SmoothStep(0f, 1f, Mathf.Clamp01(elapsed));
        panel.anchoredPosition = rest + Vector2.down * (24f * (1f - t));
        optionalEffects.SetActive(!reduced && !hot);
    }
}
```

When hot, also select the mobile URP quality tier with lower render scale and reduced shadows. Use hysteresis before restoring quality. Keep brake lights and results feedback visible in both tiers.

- Verify the clone finishes on the exact recorded pose with no wheel drift and results continue while gameplay is paused.
- Toggle reduced motion midway through the slide. The panel should settle that frame, effects should stop, and toggling back should leave the panel settled.
- Inject hot and recovery signals on a device and confirm stable quality transitions. Profile repeated finishes on a warmed target phone against a 33 ms frame budget at 30 fps.
