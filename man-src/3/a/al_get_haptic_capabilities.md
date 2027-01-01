---
title: "al_get_haptic_capabilities(3)"
name: "al_get_haptic_capabilities"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_haptic_capabilities/"
description: "al_get_haptic_capabilities – Allegro 5 API"
---

<p>al_get_haptic_capabilities – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_get_haptic_capabilities(ALLEGRO_HAPTIC *hap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns an integer with or’ed values from ALLEGRO_HAPTIC_CONSTANTS(3alleg5), which, if set, indicate that the haptic device supports the given feature.</p> <h2>SINCE</h2>
<p>5.1.8</p> <p><i>[Unstable API]:</i> Perhaps could be simplified due to limited support for all the exposed features across all of the platforms. Awaiting feedback from users.</p>
