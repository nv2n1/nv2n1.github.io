---
title: "SoSFFloat(3)"
name: "sosffloat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosffloat/"
description: "SoSFFloat – field containing a floating-point value"
---

<p>SoSFFloat – field containing a floating-point value</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFFloat</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFFloat.h&gt;</code></pre><p>Methods from class SoSFFloat:</p><p>static SoType getClassTypeId() virtual void getTypeId() const float getValue() const float operator =(float newValue) void setValue(float newValue) int operator ==(const SoSFFloat &amp;f) const int operator !=(const SoSFFloat &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field that contains one single-precision floating point number.</p>
<p><b>SoSFFloats</b> are written to file in standard scientific notation.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>float	</b><b></b><b>operator =</b><b>(float newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(float newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFFloat &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFFloat &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFFloat</b></p>
