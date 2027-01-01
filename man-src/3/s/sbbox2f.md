---
title: "SbBox2f(3)"
name: "sbbox2f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbbox2f/"
description: "SbBox2f – 2D box class"
---

<p>SbBox2f – 2D box class</p> <h2>INHERITS FROM</h2>
<p>SbBox2f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbBox.h&gt;</code></pre><p>Methods from class SbBox2f:</p><pre><code>SbBox2f()
SbBox2f(float xmin, float ymin, float xmax float ymax)
SbBox2f(const SbVec2f &amp;min, const SbVec2f &amp;max)
void ~SbBox2f()
const SbVec2f &amp; getMin()
const SbVec2f &amp; getMax()
SbVec2f getCenter()
void extendBy(const SbVec2f &amp;point)
void extendBy(const SbBox2f &amp;box)
SbBool intersect(const SbVec2f &amp;point)
SbBool intersect(const SbBox2f &amp;box)
void setBounds(float xmin, float ymin, float xmax, float ymax)
void setBounds(const SbVec2f &amp;min, const SbVec2f &amp;max)
void getBounds(float &amp;xmin, float &amp;ymin, float &amp;xmax, float &amp;ymax)
void getBounds(SbVec2f &amp;min, SbVec2f &amp;max)
void getOrigin(float &amp;x0, float &amp;y0)
void getSize(float &amp;x, float &amp;y)
float getAspectRatio()
void makeEmpty()
SbBool isEmpty()
SbBool hasArea()</code></pre><h2>DESCRIPTION</h2>
<p>2D box which has planes parallel to the major axes and is specified by two points (specified as floating point) on a diagonal. This class is part of the standard Inventor datatype classes and is used as input and output to geometry operations.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbBox2f</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbBox2f</b><b>(float xmin, float ymin, float xmax float ymax)</b> <br/> <br/> <b>	</b><b></b><b>SbBox2f</b><b>(const SbVec2f &amp;min, const SbVec2f &amp;max)</b> <br/> <br/> <b>void	</b><b></b><b>~SbBox2f</b><b>()</b> <br/> <br/> Constructors and destructor for a 2D float box. <b>xmin</b>, <b>ymin</b>, <b>xmax</b>, and <b>ymax</b> are the bounds of the box. <b>min</b> and <b>max</b> are the corners of the diagonal that define the box.</p>
<p> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>getMin</b><b>()</b> <br/> <br/> <b>const SbVec2f &amp;	</b><b></b><b>getMax</b><b>()</b> <br/> <br/> Returns the minimum and maximum points of the box.</p>
<p> <br/> <br/> <b>SbVec2f	</b><b></b><b>getCenter</b><b>()</b> <br/> <br/> Returns the center of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbVec2f &amp;point)</b> <br/> <br/> <b>void	</b><b></b><b>extendBy</b><b>(const SbBox2f &amp;box)</b> <br/> <br/> Extends this box (if necessary) to contain the specified point or other box.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbVec2f &amp;point)</b> <br/> <br/> <b>SbBool	</b><b></b><b>intersect</b><b>(const SbBox2f &amp;box)</b> <br/> <br/> Returns <b>TRUE</b> if the specified <b>point</b> or <b>box</b> intersects this box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(float xmin, float ymin, float xmax, float ymax)</b> <br/> <br/> <b>void	</b><b></b><b>setBounds</b><b>(const SbVec2f &amp;min, const SbVec2f &amp;max)</b> <br/> <br/> Sets the corners of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(float &amp;xmin, float &amp;ymin, float &amp;xmax, float &amp;ymax)</b> <br/> <br/> <b>void	</b><b></b><b>getBounds</b><b>(SbVec2f &amp;min, SbVec2f &amp;max)</b> <br/> <br/> Gets the corners of the box.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getOrigin</b><b>(float &amp;x0, float &amp;y0)</b> <br/> <br/> Gets box origin.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getSize</b><b>(float &amp;x, float &amp;y)</b> <br/> <br/> Gets box size.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getAspectRatio</b><b>()</b> <br/> <br/> Gets box aspect ratio.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>makeEmpty</b><b>()</b> <br/> <br/> Makes an empty box.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isEmpty</b><b>()</b> <br/> <br/> Returns <b>TRUE</b> if the box is empty, and <b>FALSE</b> otherwise.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>hasArea</b><b>()</b> <br/> <br/> Returns <b>TRUE</b> if both dimensions of the box have positive size, and <b>FALSE</b> otherwise.</p>
 <h2>SEE ALSO</h2>
<p><b>SbBox3f, SbXfBox3f, SbBox2s, SbVec3f, SbVec2f, SbVec2s, SbMatrix</b></p>
