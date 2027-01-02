---
title: "gleHelicoid(3)"
name: "glehelicoid"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glehelicoid/"
description: "gleHelicoid – Generalized torus, spiral with circle contour."
---

<p>gleHelicoid – Generalized torus, spiral with circle contour.</p> <h2>SYNTAX</h2>
<pre>void gleHelicoid (gleDouble rToroid,
                  gleDouble up[3],
                  gleDouble startRadius,
                  gleDouble drdTheta,
                  gleDouble startZ,
                  gleDouble dzdTheta,
                  gleDouble startXform[2][3],
                  gleDouble dXformdTheta[2][3],
                  gleDouble startTheta,
                  gleDouble sweepTheta);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>rToroid</i></dt> 
<dd>circle contour (torus) radius</dd> 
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
<p>Generalized Torus. Similar to gleSpiral, except contour is a circle. Uses gleSpiral to draw.</p>
 <h2>SEE ALSO</h2>
<p>gleSpiral, gleToroid</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
