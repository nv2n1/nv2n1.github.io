---
title: "SbVec2f(3)"
name: "sbvec2f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbvec2f/"
description: "SbVec2f – 2D vector class"
---

<p>SbVec2f – 2D vector class</p> <h2>INHERITS FROM</h2>
<p>SbVec2f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbVec2f:</p><pre><code>SbVec2f()
SbVec2f(const float v[2])
SbVec2f(float x, float y)
float dot(const SbVec2f &amp;v) const
SbBool equals(const SbVec2f v, float tolerance) const
const float * getValue() const
void getValue(float &amp;x, float &amp;y) const
float length() const
void negate()
float normalize()
SbVec2f &amp; setValue(const float v[2])
SbVec2f &amp; setValue(float x, float y)
float &amp; operator [](int i)
const float &amp; operator [](int i)
SbVec2f &amp; operator *=(float d)
SbVec2f &amp; operator /=(float d)
SbVec2f &amp; operator +=(const SbVec2f &amp;u)
SbVec2f &amp; operator -=(const SbVec2f &amp;u)
SbVec2f operator -() const
SbVec2f operator *(const SbVec2f &amp;v, float d)
SbVec2f operator *(float d, const SbVec2f &amp;v)
SbVec2f operator /(const SbVec2f &amp;v, float d)
SbVec2f operator +(const SbVec2f &amp;v1, const SbVec2f &amp;v2)
SbVec2f operator -(const SbVec2f &amp;v1, const SbVec2f &amp;v2)
int operator ==(const SbVec2f &amp;v1, const SbVec2f &amp;v2)
int operator !=(const SbVec2f &amp;v1, const SbVec2f &amp;v2)</code></pre><h2>DESCRIPTION</h2>
<p>2D vector class used to store 2D vectors and points. This class is used throughout Inventor for arguments and return values.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbVec2f</b><b>()</b> <br/> <br/> Default constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SbVec2f</b><b>(const float v[2])</b> <br/> <br/> <b>	</b><b></b><b>SbVec2f</b><b>(float x, float y)</b> <br/> <br/> Constructor given vector components.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>dot</b><b>(const SbVec2f &amp;v) const</b> <br/> <br/> Returns dot (inner) product of vector and another vector.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>equals</b><b>(const SbVec2f v, float tolerance) const</b> <br/> <br/> Equality comparison within given tolerance — the square of the length of the maximum distance between the two vectors.</p>
<p> <br/> <br/> <b>const float *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(float &amp;x, float &amp;y) const</b> <br/> <br/> Returns vector components.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>length</b><b>() const</b> <br/> <br/> Returns geometric length of vector.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>negate</b><b>()</b> <br/> <br/> Negates each component of vector in place.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>normalize</b><b>()</b> <br/> <br/> Changes vector to be unit length.</p>
<p> <br/> <br/> <b>SbVec2f &amp;	</b><b></b><b>setValue</b><b>(const float v[2])</b> <br/> <br/> <b>SbVec2f &amp;	</b><b></b><b>setValue</b><b>(float x, float y)</b> <br/> <br/> Sets the vector components.</p>
<p> <br/> <br/> <b>float &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> <b>const float &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> Accesses indexed component of vector.</p>
<p> <br/> <br/> <b>SbVec2f &amp;	</b><b></b><b>operator *=</b><b>(float d)</b> <br/> <br/> <b>SbVec2f &amp;	</b><b></b><b>operator /=</b><b>(float d)</b> <br/> <br/> Component-wise scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec2f &amp;	</b><b></b><b>operator +=</b><b>(const SbVec2f &amp;u)</b> <br/> <br/> <b>SbVec2f &amp;	</b><b></b><b>operator -=</b><b>(const SbVec2f &amp;u)</b> <br/> <br/> Component-wise vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>SbVec2f	</b><b></b><b>operator -</b><b>() const</b> <br/> <br/> Nondestructive unary negation — returns a new vector.</p>
<p> <br/> <br/> <b>SbVec2f	</b><b></b><b>operator *</b><b>(const SbVec2f &amp;v, float d)</b> <br/> <br/> <b>SbVec2f	</b><b></b><b>operator *</b><b>(float d, const SbVec2f &amp;v)</b> <br/> <br/> <b>SbVec2f	</b><b></b><b>operator /</b><b>(const SbVec2f &amp;v, float d)</b> <br/> <br/> Component-wise binary scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec2f	</b><b></b><b>operator +</b><b>(const SbVec2f &amp;v1, const SbVec2f &amp;v2)</b> <br/> <br/> <b>SbVec2f	</b><b></b><b>operator -</b><b>(const SbVec2f &amp;v1, const SbVec2f &amp;v2)</b> <br/> <br/> Component-wise binary vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbVec2f &amp;v1, const SbVec2f &amp;v2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbVec2f &amp;v1, const SbVec2f &amp;v2)</b> <br/> <br/> Equality comparison operators.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbVec4f, SbVec2s, SbRotation</b></p>
