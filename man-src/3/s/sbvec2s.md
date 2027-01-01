---
title: "SbVec2s(3)"
name: "sbvec2s"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbvec2s/"
description: "SbVec2s – 2D vector class"
---

<p>SbVec2s – 2D vector class</p> <h2>INHERITS FROM</h2>
<p>SbVec2s</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbLinear.h&gt;</code></pre><p>Methods from class SbVec2s:</p><pre><code>SbVec2s()
SbVec2s(const short v[2])
SbVec2s(short x, short y)
int32_t dot(const SbVec2f &amp;v) const
const short * getValue() const
void getValue(short &amp;x, short &amp;y) const
void negate()
SbVec2s &amp; setValue(const short v[2])
SbVec2s &amp; setValue(short x, short y)
short &amp; operator [](int i)
const short &amp; operator [](int i)
SbVec2s &amp; operator *=(int d)
SbVec2s &amp; operator *=(double d)
SbVec2s &amp; operator /=(int d)
SbVec2s &amp; operator /=(double d)
SbVec2s &amp; operator +=(const SbVec2s &amp;u)
SbVec2s &amp; operator -=(const SbVec2s &amp;u)
SbVec2s operator -() const
SbVec2s operator *(const SbVec2s &amp;v, int d)
SbVec2s operator *(const SbVec2s &amp;v, double d)
SbVec2s operator *(int d, const SbVec2s &amp;v)
SbVec2s operator *(double d, const SbVec2s &amp;v)
SbVec2s operator /(const SbVec2s &amp;v, int d)
SbVec2s operator /(const SbVec2s &amp;v, double d)
SbVec2s operator +(const SbVec2s &amp;v1, const SbVec2s &amp;v2)
SbVec2s operator -(const SbVec2s &amp;v1, const SbVec2s &amp;v2)
int operator ==(const SbVec2s &amp;v1, const SbVec2s &amp;v2)
int operator !=(const SbVec2s &amp;v1, const SbVec2s &amp;v2)</code></pre><h2>DESCRIPTION</h2>
<p>2D vector class used to store 2D integer vectors and points. This class is used throughout Inventor for arguments and return values.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbVec2s</b><b>()</b> <br/> <br/> Default constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SbVec2s</b><b>(const short v[2])</b> <br/> <br/> <b>	</b><b></b><b>SbVec2s</b><b>(short x, short y)</b> <br/> <br/> Constructor given 2 components.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>dot</b><b>(const SbVec2f &amp;v) const</b> <br/> <br/> Returns dot (inner) product of vector and another vector.</p>
<p> <br/> <br/> <b>const short *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> <b>void	</b><b></b><b>getValue</b><b>(short &amp;x, short &amp;y) const</b> <br/> <br/> Returns vector components.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>negate</b><b>()</b> <br/> <br/> Negates each component of vector in place.</p>
<p> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>setValue</b><b>(const short v[2])</b> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>setValue</b><b>(short x, short y)</b> <br/> <br/> Sets vector components.</p>
<p> <br/> <br/> <b>short &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> <b>const short &amp;	</b><b></b><b>operator []</b><b>(int i)</b> <br/> <br/> Accesses indexed component of vector.</p>
<p> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>operator *=</b><b>(int d)</b> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>operator *=</b><b>(double d)</b> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>operator /=</b><b>(int d)</b> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>operator /=</b><b>(double d)</b> <br/> <br/> Component-wise scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>operator +=</b><b>(const SbVec2s &amp;u)</b> <br/> <br/> <b>SbVec2s &amp;	</b><b></b><b>operator -=</b><b>(const SbVec2s &amp;u)</b> <br/> <br/> Component-wise vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator -</b><b>() const</b> <br/> <br/> Nondestructive unary negation — returns a new vector.</p>
<p> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator *</b><b>(const SbVec2s &amp;v, int d)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator *</b><b>(const SbVec2s &amp;v, double d)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator *</b><b>(int d, const SbVec2s &amp;v)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator *</b><b>(double d, const SbVec2s &amp;v)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator /</b><b>(const SbVec2s &amp;v, int d)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator /</b><b>(const SbVec2s &amp;v, double d)</b> <br/> <br/> Component-wise binary scalar multiplication and division operators.</p>
<p> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator +</b><b>(const SbVec2s &amp;v1, const SbVec2s &amp;v2)</b> <br/> <br/> <b>SbVec2s	</b><b></b><b>operator -</b><b>(const SbVec2s &amp;v1, const SbVec2s &amp;v2)</b> <br/> <br/> Component-wise binary vector addition and subtraction operators.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbVec2s &amp;v1, const SbVec2s &amp;v2)</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbVec2s &amp;v1, const SbVec2s &amp;v2)</b> <br/> <br/> Equality comparison operators.</p>
 <h2>SEE ALSO</h2>
<p><b>SbVec3f, SbVec4f, SbVec2f</b></p>
