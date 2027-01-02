---
title: "gleSpiral(3)"
name: "glespiral"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glespiral/"
description: "gleSpiral – Sweep an arbitrary contour along a helical path."
---

<p>gleSpiral – Sweep an arbitrary contour along a helical path.</p> <h2>SYNTAX</h2>
<pre>void gleSpiral (int ncp,
                gleDouble contour[][2],
                gleDouble cont_normal[][2],
                gleDouble up[3],
                gleDouble startRadius,     /* spiral starts in x-y plane */
                gleDouble drdTheta,        /* change in radius per revolution */
                gleDouble startZ,          /* starting z value */
                gleDouble dzdTheta,        /* change in Z per revolution */
                gleDouble startXform[2][3], /* starting contour affine xform */
                gleDouble dXformdTheta[2][3], /* tangent change xform per revoln */
                gleDouble startTheta,      /* start angle in x-y plane */
                gleDouble sweepTheta);     /* degrees to spiral around */</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ncp</i></dt> 
<dd>number of contour points</dd> 
<dt><i>contour</i></dt> 
<dd>2D contour</dd> 
<dt><i>cont_normal</i></dt> 
<dd>2D contour normals</dd> 
<dt><i>up</i></dt> 
<dd>up vector for contour</dd> 
<dt><i>startRadius</i></dt> 
<dd>spiral starts in x-y plane</dd> 
<dt><i>drdTheta</i></dt> 
<dd>change in radius per revolution</dd> 
<dt><i>startZ</i></dt> 
<dd>starting z value</dd> 
<dt><i>dzdTheta</i></dt> 
<dd>change in Z per revolution</dd> 
<dt><i>startXform</i></dt> 
<dd>starting contour affine transformation</dd> 
<dt><i>dXformdTheta</i></dt> 
<dd>tangent change xform per revolution</dd> 
<dt><i>startTheta</i></dt> 
<dd>start angle in x-y plane</dd> 
<dt><i>sweepTheta</i></dt> 
<dd>degrees to spiral around</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sweep an arbitrary contour along a helical path.</p>
<p>The axis of the helix lies along the modeling coordinate z-axis.</p>
<p>An affine transform can be applied as the contour is swept. For most ordinary usage, the affines should be given as NULL.</p>
<p>The &quot;startXform[][]&quot; is an affine matrix applied to the contour to deform the contour. Thus, &quot;startXform&quot; of the form</p>
<p> <br/> | cos sin 0 | <br/> | -sin cos 0 |</p>
<p>will rotate the contour (in the plane of the contour), while</p>
<p> <br/> | 1 0 tx | <br/> | 0 1 ty |</p>
<p>will translate the contour, and</p>
<p> <br/> | sx 0 0 | <br/> | 0 sy 0 |</p>
<p>scales along the two axes of the contour. In particular, note that</p>
<p> <br/> | 1 0 0 | <br/> | 0 1 0 |</p>
<p>is the identity matrix.</p>
<p>The &quot;dXformdTheta[][]&quot; is a differential affine matrix that is integrated while the contour is extruded. Note that this affine matrix lives in the tangent space, and so it should have the form of a generator. Thus, dx/dt's of the form</p>
<p> <br/> | 0 r 0 | <br/> | -r 0 0 |</p>
<p>rotate the the contour as it is extruded (r == 0 implies no rotation, r == 2*PI implies that the contour is rotated once, etc.), while</p>
<p> <br/> | 0 0 tx | <br/> | 0 0 ty |</p>
<p>translates the contour, and</p>
<p> <br/> | sx 0 0 | <br/> | 0 sy 0 |</p>
<p>scales it. In particular, note that</p>
<p> <br/> | 0 0 0 | <br/> | 0 0 0 |</p>
<p>is the identity matrix -- i.e. the derivatives are zero, and therefore the integral is a constant.</p>
 <h2>SEE ALSO</h2>
<p>gleLathe</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
