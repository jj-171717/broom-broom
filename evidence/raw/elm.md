**Slice.** Unity 6 URP Forward, landscape. Tap Race beside the selected paint to enter a 600 m closed dock sprint. Use a fixed low garage three-quarter view and a chase view 5 m behind the rear axle, 1.65 m high. Review the wet underpass exit with five rivals ahead. Place chevrons and continuous edge paint 100 m before the first bend. That allows roughly 86 m to react and slow from 30 to 15 m/s at 6 m/s². Unreadable turn direction at that cue fails.

**Coupe.** Model the original Silt GT in metres with +Z forward, +Y up, 4.32 × 1.86 × 1.24 m, 2.58 m wheelbase, 1.58 m track and .33 m loaded radius. Give it a low crescent roof, square rear shoulders and paired offset vertical taillights. Use smoked copper dielectric paint, URP Lit smoothness .82, satin graphite trim and dark rubber. Show the shoulder under a broad garage strip and warm rear-left dusk rim with cool sky fill. Use baked probes and distinct running/brake emitters. Log asset sources and rights.

**Motion.** Back over a left-front bump while steering right. Start with .07 m bump and .05 m droop. Feed interpolated physics snapshots to a unit-scale travel → steer → spin hierarchy each display update. Use actual inside/outside steering, signed per-wheel distance along steered forward and simulation spin during slip. Keep calipers under steer, rotors under spin. Clear history on reset.

```csharp
using UnityEngine;
public sealed class WheelView : MonoBehaviour
{
    [SerializeField] Transform travel, steer, spin;
    Vector3 rest;
    float phase;
    void Awake() => rest = travel.localPosition;
    public void Apply(float metres, float yaw, float lift)
    {
        travel.localPosition = rest + Vector3.up * Mathf.Clamp(lift, -.05f, .07f);
        steer.localRotation = Quaternion.Euler(0, yaw, 0);
        phase = (phase + metres / .33f * Mathf.Rad2Deg) % 360f;
        spin.localRotation = Quaternion.Euler(phase, 0, 0);
    }
}
```

**Handoff.** Normalize Screen.safeArea into refreshed uGUI anchors. Keep scenery full bleed and Race citron. A single controller synchronously locks Garage, snapshots setup and starts one asynchronous load. Block taps through the unscaled fade. Ignore stale completions, restore Race on failure, settle instantly with reduced motion. Show 3–2–1 from a pausable race clock and grant driving at GO. Clear held pointers on focus loss.

**Acceptance.** Self-review this untested specification. Reverse a quarter circumference for −90°, return to zero, sweep both locks at bump/droop. Ten taps, background/resume and both notch sides must yield one load and no stuck input. Trial baked reflections at .85 scale and 30 fps. After 15 minutes on minimum Android/iPhone, log presentation p95/p99 and thermal state. Require ≤1% above 50 ms and clear grayscale cues.
