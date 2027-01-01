---
title: "al_invert_transform(3)"
name: "al_invert_transform"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_invert_transform/"
description: "al_invert_transform – Allegro 5 API"
---

<p>al_invert_transform – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_invert_transform(ALLEGRO_TRANSFORM *trans)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Inverts the passed transformation. If the transformation is nearly singular (close to not having an inverse) then the returned transformation may be invalid. Use al_check_inverse(3alleg5) to ascertain if the transformation has an inverse before inverting it if you are in doubt.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to invert</dd>
</dl> <p><i>Note</i>: Allegro’s transformation inversion functions work correctly only with 2D transformations.</p> <h2>SEE ALSO</h2>
<p>al_check_inverse(3alleg5)</p>
