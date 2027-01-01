---
title: "SbXfBox3f(3)"
name: "sbxfbox3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbxfbox3f/"
description: "SbXfBox3f – 3D box with an associated transformation matrix"
---

<p>SbXfBox3f – 3D box with an associated transformation matrix</p> <h2>INHERITS FROM</h2>
<p>SbBox3f &gt; SbXfBox3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbBox.h&gt;</code></pre><p>Methods from class SbXfBox3f:</p><pre><code>SbXfBox3f()
SbXfBox3f(const SbVec3f &amp;_min, const SbVec3f &amp;_max)
SbXfBox3f(const SbBox3f &amp;box)
~SbXfBox3f()
void setTransform(const SbMatrix &amp;m)
const SbMatrix &amp; getTransform() const
const SbMatrix &amp; getInverse() const
SbVec3f getCenter() const
void extendBy(const SbVec3f &amp;pt)
void extendBy(const SbBox3f &amp;bb)
void extendBy(const SbXfBox3f &amp;bb)
SbBool intersect(const SbVec3f &amp;pt) const
SbBool intersect(const SbBox3f &amp;bb) const
void setBounds(float xmin, float ymin, float zmin, float xmax, float ymax, float zmax)
void setBounds(const SbVec3f &amp;_min, const SbVec3f &amp;_max)
void getBounds(float &amp;xmin, float &amp;ymin, float &amp;zmin, float &amp;xmax, float &amp;ymax, float &amp;zmax) const
void getBounds(SbVec3f &amp;_min, SbVec3f &amp;_max) const
void getOrigin(float &amp;originX, float &amp;originY, float &amp;originZ)
void getSize(float &amp;sizeX, float &amp;sizeY, float &amp;sizeZ)
float getVolume() const
void makeEmpty()
SbBool isEmpty() const
SbBool hasVolume() const
void getSpan(const SbVec3f &amp;direction, float &amp;dMin, float &amp;dMax) const
void transform(const SbMatrix &amp;m)
SbBox3f project() const
int operator ==(const SbXfBox3f &amp;b1, const SbXfBox3f &amp;b2)
int operator !=(const SbXfBox3f &amp;b1, const SbXfBox3f &amp;b2)</code></pre><p>Methods from class SbBox3f:</p><pre><code>const SbVec3f &amp; getMin()
const SbVec3f &amp; getMax()</code></pre><h2>DESCRIPTION</h2>
<p>A 3D box with an arbitrary transformation applied. This class is useful when a box will be transformed frequently; if an <b>SbBox3f</b> is used for this purpose it will expand each time it is transformed in order to keep itself axis-aligned. Transformations can be accumulated on an <b>SbXfBox3f</b> without expanding the box, and after all transformations have been done, the box can be expanded to an axis-aligned box if necessary.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbXfBox3f</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbXfBox3f</b><b>(const SbVec3f &amp;_min, const SbVec3f &amp;_max)</b> <br/> <br/> <b>	</b><b></b><b>SbXfBox3f</b><b>(const SbBox3f &amp;box)</b> <br/> <br/> <b>	</b><b></b><b>~SbXfBox3f</b><b>()</b> <br/> <br/> Constructors and destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTransform</b><b>(const SbMatrix &amp;m)</b> <br/> <br/> Sets the transformation on the box.</p>
<p> <br/> <br/> <b>const SbMatrix &amp;	</b><b></b><b>getTransform</b><b>() const</b> <br/> <br/> <b>const SbMatrix &amp;	</b><b></b><b>getInverse</b><b>() const</b> <br/> <br/> Gets the transformation on the box, and its inverse.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>getCenter</b><b>() const</b> <br/> <br/> Returns the center of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbVec3f &amp;pt)</b> <br/> <br/> Extends the box (if necessary) to contain the given 3D point. If the box has had a non-identity transformation applied using the setTransform() method, the point is assumed to be in the transformed space. For example, the following code sequence:</p>
<pre><b></b>
<b>SbXfBox3f bbox; bbox.extendBy(SbVec3f(0,0,0));</b>
<b>SbMatrix trans; trans.setTranslate(SbVec3f(1,1,1));</b>
<b>bbox.setTransform(trans);</b>
<b>bbox.extendBy(SbVec3f(0,0,0));</b>
<b></b></pre><p><br/>
will result in a bounding box extending from (-1,-1,-1) to (0,0,0) in bbox'es local (untransformed) space.</p><p> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbBox3f &amp;bb)</b> <br/> <br/> Extends the box (if necessary) to contain the given <b>SbBox3f</b>. If the box has had a non-identity transformation applied using the setTransform() method, the given <b>SbBox3f</b> is assumed to be in the transformed space.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbXfBox3f &amp;bb)</b> <br/> <br/> Extends the box (if necessary) to contain the given <b>SbXfBox3f</b>.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbVec3f &amp;pt) const</b> <br/> <br/> Returns TRUE if intersection of given point and this box is not empty.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbBox3f &amp;bb) const</b> <br/> <br/> Returns TRUE if intersection of given box and this box is not empty.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(float xmin, float ymin, float zmin, float xmax, float ymax, float zmax)</b> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(const SbVec3f &amp;_min, const SbVec3f &amp;_max)</b> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(float &amp;xmin, float &amp;ymin, float &amp;zmin, float &amp;xmax, float &amp;ymax, float &amp;zmax) const</b> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(SbVec3f &amp;_min, SbVec3f &amp;_max) const</b> <br/> <br/> Set and get the bounds of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getOrigin</b><b>(float &amp;originX, float &amp;originY, float &amp;originZ)</b> <br/> <br/> Returns origin (minimum point) of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getSize</b><b>(float &amp;sizeX, float &amp;sizeY, float &amp;sizeZ)</b> <br/> <br/> Returns size of the box.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getVolume</b><b>() const</b> <br/> <br/> Gives the volume of the box (0 for an empty box).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>makeEmpty</b><b>()</b> <br/> <br/> Sets the box to contain nothing.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isEmpty</b><b>() const</b> <br/> <br/> Checks if the box is empty (degenerate).</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>hasVolume</b><b>() const</b> <br/> <br/> Checks if the box has volume; i.e., all three dimensions have positive size.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getSpan</b><b>(const SbVec3f &amp;direction, float &amp;dMin, float &amp;dMax) const</b> <br/> <br/> Finds the extent of the box along a particular direction.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>transform</b><b>(const SbMatrix &amp;m)</b> <br/> <br/> Transforms the box by the given matrix.</p>
<p> <br/> <br/> <b>SbBox3f	</b><b></b><b>project</b><b>() const</b> <br/> <br/> Projects an <b>SbXfBox3f</b> to an <b>SbBox3f</b></p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbXfBox3f &amp;b1, const SbXfBox3f &amp;b2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbXfBox3f &amp;b1, const SbXfBox3f &amp;b2)</b> <br/> <br/> Equality comparisons.</p>
 <h2>SEE ALSO</h2>
<p><b>SbBox3f, SbBox2f, SbBox2s, SbVec3f, SbVec2f, SbVec2s, SbMatrix, SoGetBoundingBoxAction</b></p>
