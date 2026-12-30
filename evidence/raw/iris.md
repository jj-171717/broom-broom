Build one Unity 6 URP Forward scene with a garage and a closed dock sprint. The first action is Race. From fixed chase (5 m behind the rear axle, 1.65 m high, 52° vertical FOV), keep the freight bend’s chevrons and exit visible at least 95 m before turn-in at 30 m/s. Use that approach with spray as the worst-case view.

**Sable Kestrel.** Make a 4.38 × 1.86 × 1.27 m coupe with a 2.64 m wheelbase, 1.58 m track and .33 m loaded tyre radius. Shape a low blade nose, scalloped shoulders and a bevelled Kamm tail with paired upright lamp slots. Author metre-scale shell, separate wheels and LODs in Sculta. Retain editable source and strict scene GLB from Sculta 0.6.0. Import with glTFast, verify Unity +Z nose and +Y roof, and record asset origins and rights. Use petrol-blue dielectric URP Lit paint (.84 smoothness), satin graphite trim and rough rubber. Sweep a broad overhead strip across the front three-quarter garage view. Light the track with cool fill, warm rear-quarter sun and baked probes.

**Motion.** Reverse slowly over a diagonal bump so wheels compress in sequence, then steer right while reversing. Wire the following component per wheel to the supplied WheelVisual. Feed each displayed pose’s interpolated hub displacement, steered forward axis, rack angle and local travel from one clock. Reset displacement history on cuts. Rear steer is zero.

```csharp
using UnityEngine;
using RacingArt;

public sealed class SprintWheel : MonoBehaviour
{
    [SerializeField] WheelVisual visual;

    public void RenderPose(Vector3 hubDeltaM, Vector3 steeredForward,
        float steerDeg, float travelM)
    {
        float signedMetres = Vector3.Dot(hubDeltaM, steeredForward);
        visual.Apply(signedMetres, steerDeg, travelM);
    }
}
```

**Handoff.** In landscape uGUI, normalize Screen.safeArea into child anchors, zero offsets and refresh on changes. Use citron Race with 48 dp/44 pt targets. The first tap synchronously owns the transition, disables garage input and raises a full-screen raycast blocker. Discard stale loads by token. Failure restores Race. Crossfade in unscaled time, settle immediately with reduced motion, and release held pointers on focus loss. A pause-aware race clock drives 3–2–1–GO. Enable driving only at GO for fresh touches.

**Acceptance.** Compare clay and dusk captures at phone size. Reverse a quarter circumference for −90° and inspect bump/lock clearance. On both notch sides, tap Race ten times and background mid-fade. Expect one load and no leaked throttle. Trial 30 fps on 60 Hz with .85 render scale and baked reflections. Repeat a 15-minute loop and log hot p95/p99. If over 1% exceed 50 ms, try .70 and recheck exit visibility. Checks remain unrun.
