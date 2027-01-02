---
title: "SoSFColor(3)"
name: "sosfcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfcolor/"
description: "SoSFColor – field containing an RGB color"
---

<p>SoSFColor – field containing an RGB color</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFColor</p> <h2>SYNOPSIS</h2>
<p>Methods from class SoSFColor:</p><p>void setValue(const SbVec3f &amp;vec) void setValue(float red, float green, float blue) void setValue(const float rgb[3]) void setHSVValue(float hue, float saturation, float value) void setHSVValue(const float hsv[3]) static SoType getClassTypeId() virtual void getTypeId() const const SbColor &amp; getValue() const const SbColor &amp; operator =(const SbColor &amp; newValue) void setValue(const SbColor &amp; newValue) int operator ==(const SoSFColor &amp;f) const int operator !=(const SoSFColor &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A single-value field containing an <b>SbColor</b>. Values may be set in either RGB (red, green, blue) or HSV (hue, saturation, value) color spaces.</p>
<p><b>SoSFColors</b> are written to file as an RGB triple of floating point numbers in standard scientific notation, in the range 0.0 to 1.0.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;vec)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(float red, float green, float blue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const float rgb[3])</b> <br/> <br/> <b>void	</b><b></b><b>setHSVValue</b><b>(float hue, float saturation, float value)</b> <br/> <br/> <b>void	</b><b></b><b>setHSVValue</b><b>(const float hsv[3])</b> <br/> <br/> Convenience methods for setting the value.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbColor &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbColor &amp;	</b><b></b><b>operator =</b><b>(const SbColor &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbColor &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFColor &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFColor &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFColor, SbColor</b></p>
