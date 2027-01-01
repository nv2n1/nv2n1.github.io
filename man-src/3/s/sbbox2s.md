---
title: "SbBox2s(3)"
name: "sbbox2s"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbbox2s/"
description: "SbBox2s – 2D box class"
---

<p>SbBox2s – 2D box class</p> <h2>INHERITS FROM</h2>
<p>SbBox2s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbBox.h&gt;</code></pre><p>Methods from class SbBox2s:</p><pre><code>SbBox2s()
SbBox2s(short xmin, short ymin, short xmax, short ymax)
SbBox2s(const SbVec2s &amp;_min, const SbVec2s &amp;_max)
void ~SbBox2s()
const SbVec2s &amp; getMin() const
const SbVec2s &amp; getMax() const
void extendBy(const SbVec2s &amp;point)
void extendBy(const SbBox2s &amp;box)
SbBool intersect(const SbVec2s &amp;point) const
SbBool intersect(const SbBox2s &amp;box) const
void setBounds(short xmin, short ymin, short xmax, short ymax)
void setBounds(const SbVec2s &amp;_min, const SbVec2s &amp;_max)
void getBounds(short &amp;xmin, short &amp;ymin, short &amp;xmax, short &amp;ymax) const
void getBounds(SbVec2s &amp;_min, SbVec2s &amp;_max) const
void getOrigin(short &amp;originX, short &amp;originY) const
void getSize(short &amp;sizeX, short &amp;sizeY) const
float getAspectRatio() const
void makeEmpty()
int operator ==(const SbBox2s &amp;b1, const SbBox2s &amp;b2)
int operator !=(const SbBox2s &amp;b1, const SbBox2s &amp;b2)</code></pre><h2>DESCRIPTION</h2>
<p>2D box which has planes parallel to the major axes and is specified by two points (specified with short integers) on a diagonal. This class is part of the standard Inventor datatype classes and is used as input and output to geometry operations.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbBox2s</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbBox2s</b><b>(short xmin, short ymin, short xmax, short ymax)</b> <br/> <br/> <b>	</b><b></b><b>SbBox2s</b><b>(const SbVec2s &amp;_min, const SbVec2s &amp;_max)</b> <br/> <br/> <b>void	</b><b></b><b>~SbBox2s</b><b>()</b> <br/> <br/> Constructors and destructor for a 2D integer box. <b>xmin</b>, <b>ymin</b>, <b>xmax</b>, and <b>ymax</b> are the bounds of the box. <b>min</b> and <b>max</b> are the corners of the diagonal that define the box.</p>
<p> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getMin</b><b>() const</b> <br/> <br/> <b>const SbVec2s &amp;	</b><b></b><b>getMax</b><b>() const</b> <br/> <br/> Returns the minimum and maximum points of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbVec2s &amp;point)</b> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbBox2s &amp;box)</b> <br/> <br/> Extends this box (if necessary) to contain the specified <b>point</b> or other <b>box</b>.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbVec2s &amp;point) const</b> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbBox2s &amp;box) const</b> <br/> <br/> Returns TRUE if the specified <b>point</b> or <b>box</b> intersects this box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(short xmin, short ymin, short xmax, short ymax)</b> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(const SbVec2s &amp;_min, const SbVec2s &amp;_max)</b> <br/> <br/> Sets the corners of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(short &amp;xmin, short &amp;ymin, short &amp;xmax, short &amp;ymax) const</b> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(SbVec2s &amp;_min, SbVec2s &amp;_max) const</b> <br/> <br/> Gets the corners of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getOrigin</b><b>(short &amp;originX, short &amp;originY) const</b> <br/> <br/> Returns origin (minimum point) of box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getSize</b><b>(short &amp;sizeX, short &amp;sizeY) const</b> <br/> <br/> Returns box size.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getAspectRatio</b><b>() const</b> <br/> <br/> Returns aspect ratio (ratio of width to height) of box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>makeEmpty</b><b>()</b> <br/> <br/> Makes an empty box.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbBox2s &amp;b1, const SbBox2s &amp;b2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbBox2s &amp;b1, const SbBox2s &amp;b2)</b> <br/> <br/> Equality comparisons.</p>
 <h2>SEE ALSO</h2>
<p><b>SbBox3f, SbXfBox3f, SbBox2f, SbVec3f, SbVec2f, SbVec2s, SbMatrix</b></p>
