---
title: "gleLathe(3)"
name: "glelathe"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glelathe/"
description: "gleLathe – Sweep using a Z-axis shear to create an arbitrary contour along a helical path."
---

<p>gleLathe – Sweep using a Z-axis shear to create an arbitrary contour along a helical path.</p> <h2>SYNTAX</h2>
<pre>void gleLathe (int ncp,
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
<p>Sweep an arbitrary contour along a helical path. The sweep will be performed as a shear along the z-axis, so that the orientation of the contour is displaced, rather than translated, as the contour is swept.</p>
<p>The axis of the helix lies along the modeling coordinate z-axis.</p>
<p>An affine transform can be applied as the contour is swept. For most ordinary usage, the affines should be given as NULL.</p>
 <h2>SEE ALSO</h2>
<p>gleSpiral</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
