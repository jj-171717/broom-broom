Build an original two-seat roadster, 4.18 × 1.84 × 1.20 m, with a 2.50 m wheelbase, 1.56 m track and 0.33 m loaded tyre radius. Loft a mirrored Blender cage around swept tyre volumes. Shape a low cowl, paired cockpit fairings and clipped tail with two vertical brake lamps. Export FBX at unit scale, +Z forward and +Y up in Unity. Rig travel → steer → spin, with calipers under steer. Author and log asset rights. Check the garage three-quarter view, chase view and brightest tunnel exit. Use smooth dielectric ochre paint, rough rubber, baked overhead strips and probes, and masked wet asphalt.

Player presses Brake at the exit chevrons. Keep the exit visible above the car. Capture fixed-tick root, suspension, steering, unwrapped wheel phase and brake demand through the finish. Play the final second through the braking dip and lamp flare, then hold the last sample, including lamps, rain and camera. Render from a replay rig. Latch race time and save once per race ID. Release driving holds and block pointer input until results settle. Show place and time over graphite with a citron Retry button.

Attach this to the results owner. Assign a results CanvasGroup and replay-only camera motion Behaviour. Prepare the final pose before Freeze. Wire live accessibility changes to Motion.

```csharp
using UnityEngine;

public sealed class FinishReveal : MonoBehaviour
{
    [SerializeField] CanvasGroup results;
    [SerializeField] Behaviour cameraMotion;
    bool started, reduced;

    public void Freeze()
    {
        if (started) return;
        started = true;
        cameraMotion.enabled = false;
        results.alpha = reduced ? 1f : 0f;
        Update();
    }

    public void Motion(bool value)
    {
        reduced = value;
        if (started && reduced) results.alpha = 1f;
        if (started) Update();
    }

    void Update()
    {
        if (!started) return;
        results.alpha = Mathf.MoveTowards(results.alpha, 1f,
            Time.unscaledDeltaTime / .25f);
        results.blocksRaycasts = results.alpha == 1f;
        results.interactable = results.blocksRaycasts;
    }
}
```

On severe platform thermal status cut spray, bloom and dynamic shadows immediately. At results apply a preconfigured .70-scale tier and supported 30 fps cadence on 60 Hz. Recover after 60 cool seconds at a safe boundary.

Acceptance, pending Unity and device runs. Sweep lock and bump, reverse wheel roll and check grayscale exit visibility with bloom off. Hold Brake across finish, pause time, and toggle reduced motion halfway through results. Expect an identical frozen pose, instant settlement, one save and no restarted reveal. Loop 15 minutes on baseline Android and iPhone. Log final-three-minute p95/p99 and thermal state. Target ≤1% intervals above 50 ms and verify lamps and exit remain visible.
