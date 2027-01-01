---
title: "SbSphere(3)"
name: "sbsphere"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbsphere/"
description: "SbSphere – class for representing a sphere"
---

<p>SbSphere – class for representing a sphere</p> <h2>INHERITS FROM</h2>
<p>SbSphere</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbSphere:</p><p>SbSphere() SbSphere(const SbVec3f &amp;center, float radius) void setValue(const SbVec3f &amp;center, float radius) void setCenter(const SbVec3f &amp;center) void setRadius(float radius) const SbVec3f &amp; getCenter() const float getRadius() const void circumscribe(const SbBox3f &amp;box) SbBool intersect(const SbLine &amp;l, SbVec3f &amp;intersection) const SbBool intersect(const SbLine &amp;l, SbVec3f &amp;enter, SbVec3f &amp;exit) const</p><h2>DESCRIPTION</h2>
<p>Represents a sphere in 3D. This is a lightweight datatype that is used for arguments or return values in the Inventor toolkit. See <b>SoSphere</b> for a database sphere (used for rendering, picking, etc.).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbSphere</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbSphere</b><b>(const SbVec3f &amp;center, float radius)</b> <br/> <br/> Constructors.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;center, float radius)</b> <br/> <br/> Change the center and radius.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setCenter</b><b>(const SbVec3f &amp;center)</b> <br/> <br/> <b>void	</b><b></b><b>setRadius</b><b>(float radius)</b> <br/> <br/> Set just the center or radius.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getCenter</b><b>() const</b> <br/> <br/> <b>float	</b><b></b><b>getRadius</b><b>() const</b> <br/> <br/> Return the center and radius.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>circumscribe</b><b>(const SbBox3f &amp;box)</b> <br/> <br/> Return a sphere containing a given box.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbLine &amp;l, SbVec3f &amp;intersection) const</b> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbLine &amp;l, SbVec3f &amp;enter, SbVec3f &amp;exit) const</b> <br/> <br/> Intersect line and sphere, returning TRUE if there is an intersection. The line is treated as a ray.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbLine, SoSphere</b></p>
