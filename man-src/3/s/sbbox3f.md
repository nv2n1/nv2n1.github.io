---
title: "SbBox3f(3)"
name: "sbbox3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbbox3f/"
description: "SbBox3f – 3D box class"
---

<p>SbBox3f – 3D box class</p> <h2>INHERITS FROM</h2>
<p>SbBox3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbBox.h&gt;</code></pre><p>Methods from class SbBox3f:</p><pre><code>SbBox3f()
SbBox3f(float xmin, float ymin, float zmin float xmax, float ymax, float zmax)
SbBox3f(const SbVec3f &amp;min, const SbVec3f &amp;max)
void ~SbBox3f()
const SbVec3f &amp; getMin()
const SbVec3f &amp; getMax()
SbVec3f getCenter()
void extendBy(const SbVec3f &amp;point)
void extendBy(const SbBox3f &amp;box)
SbBool intersect(const SbVec3f &amp;point)
SbBool intersect(const SbBox3f &amp;box)
void setBounds(float xmin, float ymin, float zmin, float xmax, float ymax, float zmax)
void setBounds(const SbVec3f &amp;min, const SbVec3f &amp;max)
void getBounds(float &amp;xmin, float &amp;ymin, float &amp;zmin, float &amp;xmax, float &amp;ymax, float &amp;zmax)
void getBounds(SbVec3f &amp;min, SbVec3f &amp;max)
void getOrigin(float &amp;x0, float &amp;y0, float &amp;z0)
void getSize(float &amp;x, float &amp;y, float &amp;z)
void makeEmpty()
SbBool isEmpty()
SbBool hasVolume()
void getSpan(SbVec3f &amp;dir, float &amp;dMin, float &amp;dMax)
void transform(const SbMatrix &amp;mx)
float getVolume()</code></pre><h2>DESCRIPTION</h2>
<p>3D box which has planes parallel to the major axes and is specified by two points on a diagonal. This class is part of the standard Inventor datatype classes and is used as input and output to geometry operations (see <b>SoGetBoundingBoxAction</b>).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbBox3f</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbBox3f</b><b>(float xmin, float ymin, float zmin float xmax, float ymax, float zmax)</b> <br/> <br/> <b>	</b><b></b><b>SbBox3f</b><b>(const SbVec3f &amp;min, const SbVec3f &amp;max)</b> <br/> <br/> <b>void	</b><b></b><b>~SbBox3f</b><b>()</b> <br/> <br/> Constructors and destructor for a 3D float box. <b>xmin</b>, <b>ymin</b>, <b>zmin</b>, <b>xmax</b>, <b>ymax</b> and <b>zmax</b> are the bounds of the box. <b>min</b> and <b>max</b> are the corners of the diagonal that define the box.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getMin</b><b>()</b> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getMax</b><b>()</b> <br/> <br/> Returns the minimum and maximum points of the box. The minimum point is the corner of the box with the lowest X, Y, and Z values. The maximum point is the corner of the box with the highest X, Y, and Z values.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>getCenter</b><b>()</b> <br/> <br/> Returns the center of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbVec3f &amp;point)</b> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbBox3f &amp;box)</b> <br/> <br/> Extends this box (if necessary) to contain the specified point or other box.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbVec3f &amp;point)</b> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbBox3f &amp;box)</b> <br/> <br/> Returns <b>TRUE</b> if the specified <b>point</b> or <b>box</b> intersects this box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(float xmin, float ymin, float zmin, float xmax, float ymax, float zmax)</b> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(const SbVec3f &amp;min, const SbVec3f &amp;max)</b> <br/> <br/> Sets the corners of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(float &amp;xmin, float &amp;ymin, float &amp;zmin, float &amp;xmax, float &amp;ymax, float &amp;zmax)</b> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(SbVec3f &amp;min, SbVec3f &amp;max)</b> <br/> <br/> Gets the corners of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getOrigin</b><b>(float &amp;x0, float &amp;y0, float &amp;z0)</b> <br/> <br/> Gets box origin which is the same as the minimum corner of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getSize</b><b>(float &amp;x, float &amp;y, float &amp;z)</b> <br/> <br/> Gets box size.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>makeEmpty</b><b>()</b> <br/> <br/> Makes an empty box.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isEmpty</b><b>()</b> <br/> <br/> Returns <b>TRUE</b> if the box is empty, and <b>FALSE</b> otherwise.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>hasVolume</b><b>()</b> <br/> <br/> Returns <b>TRUE</b> if all three dimensions of the box have positive size, and <b>FALSE</b> otherwise.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getSpan</b><b>(SbVec3f &amp;dir, float &amp;dMin, float &amp;dMax)</b> <br/> <br/> Finds the span of a box along a specified direction. The span is the total distance the box occupies along a given direction. The total distance is returned in the form of a minimum and maximum distance from the origin of each of the corners of the box along the given direction. The difference between these two values is the span.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>transform</b><b>(const SbMatrix &amp;mx)</b> <br/> <br/> Transforms box by matrix, enlarging box to contain result.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getVolume</b><b>()</b> <br/> <br/> Returns the volume of the box.</p>
 <h2>SEE ALSO</h2>
<p><b>SbXfBox3f, SbBox2f, SbBox2s, SbVec3f, SbVec2f, SbVec2s, SbMatrix, SoGetBoundingBoxAction</b></p>
