---
title: "al_is_haptic_capable(3)"
name: "al_is_haptic_capable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_is_haptic_capable/"
description: "al_is_haptic_capable – Allegro 5 API"
---

<p>al_is_haptic_capable – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_is_haptic_capable(ALLEGRO_HAPTIC * hap, int query) {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns true if the haptic device supports the feature indicated by the query parameter, false if the feature is not supported. The query parameter must be one of the values of ALLEGRO_HAPTIC_CONSTANTS(3alleg5).</p> <h2>SINCE</h2>
<p>5.1.9</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p> <h2>SEE ALSO</h2>
<p>al_get_haptic_capabilities(3alleg5)</p>
