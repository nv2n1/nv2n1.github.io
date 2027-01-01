---
title: "SbCylinder(3)"
name: "sbcylinder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbcylinder/"
description: "SbCylinder – class for representing a cylinder"
---

<p>SbCylinder – class for representing a cylinder</p> <h2>INHERITS FROM</h2>
<p>SbCylinder</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbCylinder:</p><p>SbCylinder() SbCylinder(const SbLine &amp;a, float r) void setValue(const SbLine &amp;a, float r) void setAxis(const SbLine &amp;a) void setRadius(float r) const SbLine &amp; getAxis() const float getRadius() const SbBool intersect(const SbLine &amp;l, SbVec3f &amp;intersection) const SbBool intersect(const SbLine &amp;l, SbVec3f &amp;enter, SbVec3f &amp;exit) const</p><h2>DESCRIPTION</h2>
<p>This class defines a simple cylinder datatype. It is used by the Inventor toolkit for arguments or return values.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbCylinder</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbCylinder</b><b>(const SbLine &amp;a, float r)</b> <br/> <br/> Constructors. One takes an axis and radius.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbLine &amp;a, float r)</b> <br/> <br/> Change the axis and radius.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setAxis</b><b>(const SbLine &amp;a)</b> <br/> <br/> <b>void	</b><b></b><b>setRadius</b><b>(float r)</b> <br/> <br/> Set just the axis or radius.</p>
<p> <br/> <br/> <b>const SbLine &amp;	</b><b></b><b>getAxis</b><b>() const</b> <br/> <br/> <b>float	</b><b></b><b>getRadius</b><b>() const</b> <br/> <br/> Return the axis and radius.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbLine &amp;l, SbVec3f &amp;intersection) const</b> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbLine &amp;l, SbVec3f &amp;enter, SbVec3f &amp;exit) const</b> <br/> <br/> Intersect line and cylinder, returning <b>TRUE</b> if there is an intersection.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbLine, SbPlane, SbSphere, SoCylinder</b></p>
