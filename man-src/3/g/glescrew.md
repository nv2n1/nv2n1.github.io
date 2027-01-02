---
title: "gleScrew(3)"
name: "glescrew"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glescrew/"
description: "gleScrew – Draws screw-type shapes."
---

<p>gleScrew – Draws screw-type shapes.</p> <h2>SYNTAX</h2>
<pre>void gleScrew (int ncp,
               gleDouble contour[][2],
               gleDouble cont_normal[][2],
               gleDouble up[3],
	       gleDouble startz,
	       gleDouble endz,
	       gleDouble twist);</pre> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>ncp</i></dt> 
<dd>number of contour points</dd> 
<dt><i>contour</i></dt> 
<dd>2D contour</dd> 
<dt><i>cont_normal</i></dt> 
<dd>2D contour normals</dd> 
<dt><i>up</i></dt> 
<dd>up vector for contour</dd> 
<dt><i>startx</i></dt> 
<dd>start of segment</dd> 
<dt><i>endz</i></dt> 
<dd>end of segment</dd> 
<dt><i>twist</i></dt> 
<dd>number of rotations</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Draws screw-type shapes. Takes a contour, and extrudes it along the z-axis, from a start z value of startz to an end z-value of endz. During the extrusion, it will spin the contour along the contour origin by twist degrees.</p>
 <h2>SEE ALSO</h2>
<p>gleExtrusion</p> <h2>AUTHOR</h2>
<p>Linas Vepstas (linas@linas.org)</p>
