---
title: "SoSFInt32(3)"
name: "sosfint32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfint32/"
description: "SoSFInt32 – field containing a int32_t integer"
---

<p>SoSFInt32 – field containing a int32_t integer</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFInt32</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFInt32.h&gt;</code></pre><p>Methods from class SoSFInt32:</p><p>static SoType getClassTypeId() virtual void getTypeId() const int32_t getValue() const int32_t operator =(int32_t newValue) void setValue(int32_t newValue) int operator ==(const SoSFInt32 &amp;f) const int operator !=(const SoSFInt32 &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing a single long (32-bit) integer.</p>
<p><b>SoSFInt32s</b> are written to file as an integer in decimal, hexadecimal (beginning with '0x') or octal (beginning with '0') format.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>operator =</b><b>(int32_t newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(int32_t newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFInt32 &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFInt32 &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFInt32, SoSFUInt32</b></p>
