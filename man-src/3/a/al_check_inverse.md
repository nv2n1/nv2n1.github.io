---
title: "al_check_inverse(3)"
name: "al_check_inverse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_check_inverse/"
description: "al_check_inverse – Allegro 5 API"
---

<p>al_check_inverse – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_check_inverse(const ALLEGRO_TRANSFORM *trans, float tol)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Checks if the transformation has an inverse using the supplied tolerance. Tolerance should be a small value between 0 and 1, with 1e-7 being sufficient for most applications.</p>
<p>In this function tolerance specifies how close the determinant can be to 0 (if the determinant is 0, the transformation has no inverse). Thus the smaller the tolerance you specify, the “worse” transformations will pass this test. Using a tolerance of 1e-7 will catch errors greater than 1/1000’s of a pixel, but let smaller errors pass. That means that if you transformed a point by a transformation and then transformed it again by the inverse transformation that passed this check, the resultant point should less than 1/1000’s of a pixel away from the original point.</p>
<p>Note that this check is superfluous most of the time if you never touched the transformation matrix values yourself. The only thing that would cause the transformation to not have an inverse is if you applied a 0 (or very small) scale to the transformation or you have a really large translation. As long as the scale is comfortably above 0, the transformation will be invertible.</p>
<p><i>Parameters:</i></p>
<dl> 
<dt>•</dt> 
<dd>trans - Transformation to check</dd> 
<dt>•</dt> 
<dd>tol - Tolerance</dd>
</dl>
<p><i>Returns:</i> 1 if the transformation is invertible, 0 otherwise</p> <p><i>Note</i>: Allegro’s transformation inversion functions work correctly only with 2D transformations.</p> <h2>SEE ALSO</h2>
<p>al_invert_transform(3alleg5)</p>
