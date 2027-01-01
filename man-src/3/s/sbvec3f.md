---
title: "SbVec3f(3)"
name: "sbvec3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbvec3f/"
description: "SbVec3f – 3D vector class"
---

<p>SbVec3f – 3D vector class</p> <h2>INHERITS FROM</h2>
<p>SbVec3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbVec3f:</p><pre><code>SbVec3f()
SbVec3f(const float v[3])
SbVec3f(float x, float y, float z)
SbVec3f(SbPlane &amp;p0, SbPlane &amp;p1, SbPlane &amp;p2)
SbVec3f cross(const SbVec3f &amp;v) const
float dot(const SbVec3f &amp;v) const
SbBool equals(const SbVec3f v, float tolerance) const
SbVec3f getClosestAxis() const
const float * getValue() const
void getValue(float &amp;x, float &amp;y, float &amp;z) const
float length() const
void negate()
float normalize()
SbVec3f &amp; setValue(const float v[3])
SbVec3f &amp; setValue(float x, float y, float z)
SbVec3f &amp; setValue(const SbVec3f &amp;barycentic, const SbVec3f &amp;v0, const SbVec3f &amp;v1, const SbVec3f &amp;v2)
float &amp; operator [](int i)
const float &amp; operator [](int i)
SbVec3f &amp; operator *=(float d)
SbVec3f &amp; operator /=(float d)
SbVec3f &amp; operator +=(const SbVec3f &amp;u)
SbVec3f &amp; operator -=(const SbVec3f &amp;u)
SbVec3f operator -() const
SbVec3f operator *(const SbVec3f &amp;v, float d)
SbVec3f operator *(float d, const SbVec3f &amp;v)
SbVec3f operator /(const SbVec3f &amp;v, float d)
SbVec3f operator +(const SbVec3f &amp;v1, const SbVec3f &amp;v2)
SbVec3f operator -(const SbVec3f &amp;v1, const SbVec3f &amp;v2)
int operator ==(const SbVec3f &amp;v1, const SbVec3f &amp;v2)
int operator !=(const SbVec3f &amp;v1, const SbVec3f &amp;v2)</code></pre><h2>DESCRIPTION</h2>
<p>3D vector class used to store 3D vectors and points. This class is used throughout Inventor for arguments and return values.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbVec3f</b><b>()</b> <br/> <br/> Default constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SbVec3f</b><b>(const float v[3])</b> <br/> <br/> <b>	</b><b></b><b>SbVec3f</b><b>(float x, float y, float z)</b> <br/> <br/> Constructor given vector components.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SbVec3f</b><b>(SbPlane &amp;p0, SbPlane &amp;p1, SbPlane &amp;p2)</b> <br/> <br/> Constructor given 3 planes.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>cross</b><b>(const SbVec3f &amp;v) const</b> <br/> <br/> Returns right-handed cross product of vector and another vector.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>dot</b><b>(const SbVec3f &amp;v) const</b> <br/> <br/> Returns dot (inner) product of vector and another vector.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>equals</b><b>(const SbVec3f v, float tolerance) const</b> <br/> <br/> Equality comparison within given tolerance — the square of the length of the maximum distance between the two vectors.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>getClosestAxis</b><b>() const</b> <br/> <br/> Returns principal axis that is closest (based on maximum dot product) to this vector.</p>
<p> <br/> <br/> <b>const float *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(float &amp;x, float &amp;y, float &amp;z) const</b> <br/> <br/> Returns vector components.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>length</b><b>() const</b> <br/> <br/> Returns geometric length of vector.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>negate</b><b>()</b> <br/> <br/> Negates each component of vector in place.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>normalize</b><b>()</b> <br/> <br/> Changes vector to be unit length, returning the length before normalization.</p>
<p> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>setValue</b><b>(const float v[3])</b> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>setValue</b><b>(float x, float y, float z)</b> <br/> <br/> Sets the vector components.</p>
<p> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;barycentic, const SbVec3f &amp;v0, const SbVec3f &amp;v1, const SbVec3f &amp;v2)</b> <br/> <br/> Sets value of vector as the weighted average of 3 other vectors.</p>
<p> <br/> <br/> <b>float &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> <b>const float &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> Accesses indexed component of vector.</p>
<p> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>operator *=</b><b>(float d)</b> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>operator /=</b><b>(float d)</b> <br/> <br/> Component-wise scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>operator +=</b><b>(const SbVec3f &amp;u)</b> <br/> <br/> <b>SbVec3f &amp;	</b><b></b><b>operator -=</b><b>(const SbVec3f &amp;u)</b> <br/> <br/> Component-wise vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>operator -</b><b>() const</b> <br/> <br/> Nondestructive unary negation — returns a new vector.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>operator *</b><b>(const SbVec3f &amp;v, float d)</b> <br/> <br/> <b>SbVec3f	</b><b></b><b>operator *</b><b>(float d, const SbVec3f &amp;v)</b> <br/> <br/> <b>SbVec3f	</b><b></b><b>operator /</b><b>(const SbVec3f &amp;v, float d)</b> <br/> <br/> Component-wise binary scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec3f	</b><b></b><b>operator +</b><b>(const SbVec3f &amp;v1, const SbVec3f &amp;v2)</b> <br/> <br/> <b>SbVec3f	</b><b></b><b>operator -</b><b>(const SbVec3f &amp;v1, const SbVec3f &amp;v2)</b> <br/> <br/> Component-wise binary vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbVec3f &amp;v1, const SbVec3f &amp;v2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbVec3f &amp;v1, const SbVec3f &amp;v2)</b> <br/> <br/> Equality comparison operators.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec2f, SbVec4f, SbVec2s, SbRotation</b></p>
