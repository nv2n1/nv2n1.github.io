---
title: "ALLEGRO_HAPTIC_CONSTANTS(3)"
name: "allegro_haptic_constants"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_haptic_constants/"
description: "ALLEGRO_HAPTIC_CONSTANTS – Allegro 5 API"
---

<p>ALLEGRO_HAPTIC_CONSTANTS – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
enum ALLEGRO_HAPTIC_CONSTANTS
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This enum contains flags that are used to define haptic effects and capabilities. If the flag is set in the return value of al_get_haptic_capabilities(3alleg5), it means the device supports the given effect. The value of these flags should be set into a ALLEGRO_HAPTIC_EFFECT(3alleg5) struct to determine what kind of haptic effect should be played.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_RUMBLE - simple vibration effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_PERIODIC - periodic, wave-form effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_CONSTANT - constant effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_SPRING - spring effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_FRICTION - friction effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_DAMPER - damper effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_INERTIA - inertia effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_RAMP - ramp effects</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_SQUARE - square wave periodic effect</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_TRIANGLE - triangle wave periodic effect</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_SINE - sine wave periodic effect</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_SAW_UP - upwards saw wave periodic effect</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_SAW_DOWN - downwards saw wave periodic effect</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_CUSTOM - custom wave periodic effect</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_GAIN - the haptic device supports gain setting</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_ANGLE - the haptic device supports angle coordinates</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_RADIUS - the haptic device supports radius coordinates</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_AZIMUTH - the haptic device supports azimuth coordinates</dd> 
<dt>•</dt> 
<dd>ALLEGRO_HAPTIC_AUTOCENTER</dd>
</dl> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p> <h2>SEE ALSO</h2>
<p>al_get_haptic_capabilities(3alleg5), ALLEGRO_HAPTIC_EFFECT(3alleg5)</p>
