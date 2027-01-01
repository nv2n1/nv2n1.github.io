---
title: "SbPlane(3)"
name: "sbplane"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbplane/"
description: "SbPlane – oriented plane in 3D"
---

<p>SbPlane – oriented plane in 3D</p> <h2>INHERITS FROM</h2>
<p>SbPlane</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbPlane:</p><pre><code>SbPlane()
SbPlane(const SbVec3f &amp;p0, const SbVec3f &amp;p1, const SbVec3f &amp;p2)
SbPlane(const SbVec3f &amp;normal, float distance)
SbPlane(const SbVec3f &amp;normal, const SbVec3f &amp;point)
void offset(float d)
SbBool intersect(const SbLine &amp;l, SbVec3f &amp;intersection) const
void transform(const SbMatrix &amp;matrix)
SbBool isInHalfSpace(const SbVec3f &amp;point) const
const SbVec3f &amp; getNormal() const
float getDistanceFromOrigin() const
int operator ==(const SbPlane &amp;p1, const SbPlane &amp;p2)
int operator !=(const SbPlane &amp;p1, const SbPlane &amp;p2)</code></pre><h2>DESCRIPTION</h2>
<p>Represents an oriented plane in 3D. This is a lightweight class/datatype that is used for arguments to some Inventor objects.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbPlane</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbPlane</b><b>(const SbVec3f &amp;p0, const SbVec3f &amp;p1, const SbVec3f &amp;p2)</b> <br/> <br/> <b>	</b><b></b><b>SbPlane</b><b>(const SbVec3f &amp;normal, float distance)</b> <br/> <br/> <b>	</b><b></b><b>SbPlane</b><b>(const SbVec3f &amp;normal, const SbVec3f &amp;point)</b> <br/> <br/> Constructors. <b>p0</b>, <b>p1</b>, and <b>p2</b> represent three points in the plane. <b>normal</b> is a normal vector, <b>distance</b> is distance from origin to plane along normal vector, and <b>point</b> is a point in 3-space for the plane to pass through.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>offset</b><b>(float d)</b> <br/> <br/> Offset a plane by a given distance.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbLine &amp;l, SbVec3f &amp;intersection) const</b> <br/> <br/> Intersect line and plane, returning TRUE if there is an intersection, FALSE if line is parallel to plane.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>transform</b><b>(const SbMatrix &amp;matrix)</b> <br/> <br/> Transforms the plane by the given matrix.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isInHalfSpace</b><b>(const SbVec3f &amp;point) const</b> <br/> <br/> Returns TRUE if the given point is within the half-space defined by the plane.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getNormal</b><b>() const</b> <br/> <br/> Returns normal vector to plane.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getDistanceFromOrigin</b><b>() const</b> <br/> <br/> Returns distance from origin to plane.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbPlane &amp;p1, const SbPlane &amp;p2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbPlane &amp;p1, const SbPlane &amp;p2)</b> <br/> <br/> Equality/inequality comparison operators.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbLine</b></p>
