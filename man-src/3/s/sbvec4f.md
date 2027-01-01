---
title: "SbVec4f(3)"
name: "sbvec4f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbvec4f/"
description: "SbVec4f – 4D vector class"
---

<p>SbVec4f – 4D vector class</p> <h2>INHERITS FROM</h2>
<p>SbVec4f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbVec4f:</p><pre><code>SbVec4f()
SbVec4f(const float v[4])
SbVec4f(float x, float y, float z, float w)
float dot(const SbVec4f &amp;v) const
SbBool equals(const SbVec4f v, float tolerance) const
void getReal(SbVec3f &amp;v) const
const float * getValue() const
void getValue(float &amp;x, float &amp;y, float &amp;z, float &amp;w) const
float length() const
void negate()
normalize()
SbVec4f &amp; setValue(const float v[4])
SbVec4f &amp; setValue(float x, float y, float z, float w)
float &amp; operator [](int i)
const float &amp; operator [](int i)
SbVec4f &amp; operator *=(float d)
SbVec4f &amp; operator /=(float d)
SbVec4f &amp; operator +=(const SbVec4f &amp;u)
SbVec4f &amp; operator -=(const SbVec4f &amp;u)
SbVec4f operator -() const
SbVec4f operator *(const SbVec4f &amp;v, float d)
SbVec4f operator *(float d, const SbVec4f &amp;v)
SbVec4f operator /(const SbVec4f &amp;v, float d)
SbVec4f operator +(const SbVec4f &amp;v1, const SbVec4f &amp;v2)
SbVec4f operator -(const SbVec4f &amp;v1, const SbVec4f &amp;v2)
int operator ==(const SbVec4f &amp;v1, const SbVec4f &amp;v2)
int operator !=(const SbVec4f &amp;v1, const SbVec4f &amp;v2)</code></pre><h2>DESCRIPTION</h2>
<p>4D vector class used to store homogeneous coordinates. This class is used in Inventor for arguments and return values.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbVec4f</b><b>()</b> <br/> <br/> Default constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SbVec4f</b><b>(const float v[4])</b> <br/> <br/> <b>	</b><b></b><b>SbVec4f</b><b>(float x, float y, float z, float w)</b> <br/> <br/> Constructor given vector components.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>dot</b><b>(const SbVec4f &amp;v) const</b> <br/> <br/> Returns dot (inner) product of vector and another vector.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>equals</b><b>(const SbVec4f v, float tolerance) const</b> <br/> <br/> Equality comparison within given tolerance — the square of the length of the maximum distance between the two vectors.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getReal</b><b>(SbVec3f &amp;v) const</b> <br/> <br/> Returns the real portion of the vector by dividing by the fourth value.</p>
<p> <br/> <br/> <b>const float *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(float &amp;x, float &amp;y, float &amp;z, float &amp;w) const</b> <br/> <br/> Returns vector components.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>length</b><b>() const</b> <br/> <br/> Returns geometric length of vector.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>negate</b><b>()</b> <br/> <br/> Negates each component of vector in place.</p>
<p> <br/> <br/> <b>	</b><b></b><b>normalize</b><b>()</b> <br/> <br/> Changes vector to be unit length.</p>
<p> <br/> <br/> <b>SbVec4f &amp;	</b><b></b><b>setValue</b><b>(const float v[4])</b> <br/> <br/> <b>SbVec4f &amp;	</b><b></b><b>setValue</b><b>(float x, float y, float z, float w)</b> <br/> <br/> Sets the vector components.</p>
<p> <br/> <br/> <b>float &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> <b>const float &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> Accesses indexed component of vector.</p>
<p> <br/> <br/> <b>SbVec4f &amp;	</b><b></b><b>operator *=</b><b>(float d)</b> <br/> <br/> <b>SbVec4f &amp;	</b><b></b><b>operator /=</b><b>(float d)</b> <br/> <br/> Component-wise scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec4f &amp;	</b><b></b><b>operator +=</b><b>(const SbVec4f &amp;u)</b> <br/> <br/> <b>SbVec4f &amp;	</b><b></b><b>operator -=</b><b>(const SbVec4f &amp;u)</b> <br/> <br/> Component-wise vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>SbVec4f	</b><b></b><b>operator -</b><b>() const</b> <br/> <br/> Nondestructive unary negation — returns a new vector.</p>
<p> <br/> <br/> <b>SbVec4f	</b><b></b><b>operator *</b><b>(const SbVec4f &amp;v, float d)</b> <br/> <br/> <b>SbVec4f	</b><b></b><b>operator *</b><b>(float d, const SbVec4f &amp;v)</b> <br/> <br/> <b>SbVec4f	</b><b></b><b>operator /</b><b>(const SbVec4f &amp;v, float d)</b> <br/> <br/> Component-wise binary scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec4f	</b><b></b><b>operator +</b><b>(const SbVec4f &amp;v1, const SbVec4f &amp;v2)</b> <br/> <br/> <b>SbVec4f	</b><b></b><b>operator -</b><b>(const SbVec4f &amp;v1, const SbVec4f &amp;v2)</b> <br/> <br/> Component-wise binary vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbVec4f &amp;v1, const SbVec4f &amp;v2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbVec4f &amp;v1, const SbVec4f &amp;v2)</b> <br/> <br/> Equality comparison operators.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec2f, SbVec3f, SbVec2s, SbRotation</b></p>
