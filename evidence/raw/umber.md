Build an original 4.05 m open roadster with a 2.45 m wheelbase, 1.56 m track, low cowl, tapered tail and paired vertical brake slits. In Sculta, loft matched metre-scale Z-up sections, cut transverse arches and add returns. Author separate wheels, glass, cabin and lamps plus a simplified LOD. Retain editable source and export a strict complete GLB scene with Sculta 0.6.0. In Unity verify scale against a metre cube and align +Z forward, +Y up. Rig suspension → steer → spin, with calipers under steer. Sweep bump and lock.

The player first brakes at a high-contrast lane marker before the exit glare. Greybox the sightline with rain and HUD active. Use baked strip lighting and probes, opaque wet asphalt and camera-local pooled spray. Hold a stable chase horizon. Record fixed-tick chassis, suspension, steering, unwrapped wheel phase and brake demand through the finish. Latch timing once per race, clear held inputs, then replay on a visual rig. Show nose dip and brighter lamps under braking. Slow the last segment and hold its exact final pose with spray paused. Reveal place and time over the still.

Wire this controller to the replay sampler and a results CanvasGroup. Keep a full-screen shield behind Results above gameplay. The reduced-motion setting disables shake, blur and forced camera moves immediately and settles the active reveal.

```csharp
using UnityEngine;

public sealed class FinishReveal : MonoBehaviour
{
    [SerializeField] CanvasGroup results;
    bool reduced;

    public void Begin()
    {
        results.interactable = false;
        results.blocksRaycasts = false;
        results.alpha = reduced ? 1f : 0f;
        Update();
    }

    public void SetReducedMotion(bool enabled)
    {
        reduced = enabled;
        if (enabled)
            Update();
    }

    void Update()
    {
        results.alpha = reduced ? 1f :
            Mathf.MoveTowards(results.alpha, 1f, Time.unscaledDeltaTime / .25f);
        results.interactable = results.blocksRaycasts = results.alpha >= 1f;
    }
}
```

Activate only at freeze, then call Begin and focus Retry when settled. For severe OS thermal alerts immediately trim spray and bloom. After sustained overload step down shadows and render scale, then switch to a supported lower cadence at Results. Require sustained cooling before restoring quality.

Check forward and reverse wheel phase, frozen pose and lamp stability. Toggle reduced motion midfade at time scale zero, tap through the fade and retry repeatedly. Expect immediate Results ownership, zero driving input and one saved result. Run a seeded 15-minute loop on minimum Android and iPhone. Compare early and hot p50/p95/p99 and thermal state. Target ≤1% presented intervals above 1.5× cadence while lane and lamps stay readable.
