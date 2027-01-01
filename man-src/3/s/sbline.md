---
title: "SbLine(3)"
name: "sbline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbline/"
description: "SbLine – directed line in 3D"
---

<p>SbLine – directed line in 3D</p> <h2>INHERITS FROM</h2>
<p>SbLine</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbLine:</p><p>SbLine() SbLine(const SbVec3f &amp;p0, const SbVec3f &amp;p1) void setValue(const SbVec3f &amp;p0, const SbVec3f &amp;p1) SbBool getClosestPoints(const SbLine &amp;line2, SbVec3f &amp;ptOnThis, SbVec3f &amp;ptOnLine2 ) const SbVec3f getClosestPoint(const SbVec3f &amp;point) const const SbVec3f &amp; getPosition() const const SbVec3f &amp; getDirection() const</p><h2>DESCRIPTION</h2>
<p>Represents a directed line in 3D. This is a basic Inventor datatype that is used for representing a 3D line. It is used as input and output by a variety of Inventor classes.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbLine</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbLine</b><b>(const SbVec3f &amp;p0, const SbVec3f &amp;p1)</b> <br/> <br/> Constructors. To construct a line from a position and direction, use: <b>SbLine(p0, p0 + dir)</b>. The line is directed from <b>p0</b> to <b>p1</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;p0, const SbVec3f &amp;p1)</b> <br/> <br/> Sets line to pass through points <b>p0</b> and <b>p1</b>.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getClosestPoints</b><b>(const SbLine &amp;line2, SbVec3f &amp;ptOnThis, SbVec3f &amp;ptOnLine2 ) const</b> <br/> <br/> Finds the two closest points between this line and <b>line2</b>, and loads them into <b>ptOnThis</b> and <b>ptOnLine2</b>. Returns <b>FALSE</b> if the lines are parallel (results undefined), and returns <b>TRUE</b> otherwise.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>getClosestPoint</b><b>(const SbVec3f &amp;point) const</b> <br/> <br/> Returns the closest point on the line to the given point.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getPosition</b><b>() const</b> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getDirection</b><b>() const</b> <br/> <br/> Returns position of line origin point and direction vector of line.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbPlane</b></p>
