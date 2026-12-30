Build two Unity 6 URP scenes, Garage and DuskSprint, with Garage first in the Android/iOS build profile. Use landscape orientation and an Input System UI Input Module.

Model the original Kestrel S2 as a compact fastback with a blunt nose, inset amber lamps, flared rear quarters, and a single recessed tail strip. Use URP Lit with plum paint (metallic 0.55, smoothness 0.72), satin graphite trim, and a baked dusk reflection probe. Put the finish gate 320 m down a closed waterfront road, framed by reflective bollards and a white road stripe. End timing on the player’s first forward crossing.

Author a 2.4-second Timeline clip for the departure. Reverse straight for 0.7 seconds, easing onto a bevelled speed bump. Key the front and rear suspension separately so the rear axle rises first and the body pitches in response. Then arc backward into the lane with visibly steered front wheels, straighten, and settle. Roll wheels from signed travel. Keep the Rigidbody kinematic through the clip and release it on GO.

Anchor a full-bleed garage canvas around a safe-area panel containing Play. Apply the same panel to race controls and the countdown. Wire Play to the following persistent component on a root GameObject. Assign a TMP label in its persistent overlay. On race load, begin the clip on scene startup and keep driving input disabled until the overlay displays GO.

```csharp
using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;

public sealed class SprintStart : MonoBehaviour
{
    [SerializeField] TMP_Text label;
    bool started;
    public static bool CanDrive { get; private set; }

    public void Play()
    {
        if (started) return;
        started = true;
        CanDrive = false;
        DontDestroyOnLoad(gameObject);
        StartCoroutine(Countdown());
    }

    IEnumerator Countdown()
    {
        label.text = "Loading";
        yield return SceneManager.LoadSceneAsync("DuskSprint");
        for (int count = 3; count > 0; count--)
        {
            label.text = count.ToString();
            yield return new WaitForSecondsRealtime(1);
        }
        label.text = "GO";
        CanDrive = true;
        yield return new WaitForSecondsRealtime(0.6f);
        label.text = "";
    }
}
```

Normalize Screen.safeArea into anchor coordinates and refresh when dimensions or insets change. Sample CanDrive in the race controller and switch physics authority once. Bake dusk lighting and disable post-processing on the low tier. Target sustained 30 fps on the lowest supported phone.

Check both notch orientations, ten rapid Play taps producing one scene load and one countdown, no throttle before GO, rear-first bump travel without clipping, and one finish result per run. Profile a full sprint on-device.
