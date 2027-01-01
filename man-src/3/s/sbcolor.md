---
title: "SbColor(3)"
name: "sbcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbcolor/"
description: "SbColor – color vector class"
---

<p>SbColor – color vector class</p> <h2>INHERITS FROM</h2>
<p>SbVec3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbColor.h&gt;</code></pre><p>Methods from class SbColor:</p><p>SbColor(const SbVec3f vec3f) SbColor(const float rgb[3]) SbColor(float r, float g, float b) SbColor &amp; setHSVValue(float h, float s, float v) SbColor &amp; setHSVValue(const float hsv[3]) void getHSVValue(float &amp;h, float &amp;s, float &amp;v) const void getHSVValue(float hsv[3]) const SbColor &amp; setPackedValue(uint32_t rgba, float&amp; transparency) uint32_t getPackedValue(float transparency = 0.0) const</p><p>Methods from class SbVec3f:</p><pre><code>SbVec3f cross(const SbVec3f &amp;v) const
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
<p>This class is used to represent an RGB color. Each component of the vector is a floating-point number between 0.0 and 1.0. There are routines to convert back and forth between RGB and HSV.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbColor</b><b>(const SbVec3f vec3f)</b> <br/> <br/> <b>	</b><b></b><b>SbColor</b><b>(const float rgb[3])</b> <br/> <br/> <b>	</b><b></b><b>SbColor</b><b>(float r, float g, float b)</b> <br/> <br/> Constructors for color vector.</p>
<p> <br/> <br/> <b>SbColor &amp;	</b><b></b><b>setHSVValue</b><b>(float h, float s, float v)</b> <br/> <br/> Sets value of color vector from 3 HSV (Hue, Saturation, and Value) components. Value is the same as brightness of the color.</p>
<p> <br/> <br/> <b>SbColor &amp;	</b><b></b><b>setHSVValue</b><b>(const float hsv[3])</b> <br/> <br/> Sets value of color vector from array of 3 HSV components</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getHSVValue</b><b>(float &amp;h, float &amp;s, float &amp;v) const</b> <br/> <br/> Returns 3 individual HSV components</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getHSVValue</b><b>(float hsv[3]) const</b> <br/> <br/> Returns an array of 3 HSV components</p>
<p> <br/> <br/> <b>SbColor &amp;	</b><b></b><b>setPackedValue</b><b>(uint32_t rgba, float&amp; transparency)</b> <br/> <br/> Sets value of color vector from an RGBA packed color value. The packed color format expressed in hexadecimal is 0xrrggbbaa, where</p>
<pre>	rr is the red value
	gg is the green value
	bb is the blue value
	aa is the alpha value
</pre><p><br/>
RGBA component values range from 0 to 0xFF (255). The returned transparency value is a floating point value between 0.0 (opaque) and 1.0 (completely transparent). It is derived from the alpha component of the RGBA color.</p><p> <br/> <br/> <b>uint32_t	</b><b></b><b>getPackedValue</b><b>(float transparency = 0.0) const</b> <br/> <br/> Returns an RGBA packed color value, derived from the color vector and the passed transparency value. The alpha component is set to (1.0 - transparency) * 255, resulting in a hex value between 0 and 0xFF. If transparency not specified, alpha is set to 0xFF (opaque).</p>
