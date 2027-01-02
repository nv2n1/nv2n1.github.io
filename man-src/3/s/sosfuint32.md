---
title: "SoSFUInt32(3)"
name: "sosfuint32"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfuint32/"
description: "SoSFUInt32 – field containing an unsinged int32_t integer"
---

<p>SoSFUInt32 – field containing an unsinged int32_t integer</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFUInt32</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFUInt32.h&gt;</code></pre><p>Methods from class SoSFUInt32:</p><p>static SoType getClassTypeId() virtual void getTypeId() const int32_t uint32_t getValue() const int32_t uint32_t operator =(int32_t uint32_t newValue) void setValue(int32_t uint32_t newValue) int operator ==(const SoSFUInt32 &amp;f) const int operator !=(const SoSFUInt32 &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A single-value field containg an unsigned 32-bit integer, representing a number from 0 to 4,294,967,295.</p>
<p><b>SoSFUInt32s</b> are written to file as a single uint32_t (32-bit) integer in decimal, hexadecimal or octal format.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>int32_t uint32_t	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>int32_t uint32_t	</b><b></b><b>operator =</b><b>(int32_t uint32_t newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(int32_t uint32_t newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFUInt32 &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFUInt32 &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFUInt32</b></p>
