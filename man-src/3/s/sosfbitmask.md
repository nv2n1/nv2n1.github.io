---
title: "SoSFBitMask(3)"
name: "sosfbitmask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfbitmask/"
description: "SoSFBitMask – single-value field containing a set of bit flags"
---

<p>SoSFBitMask – single-value field containing a set of bit flags</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFEnum &gt; SoSFBitMask</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFBitMask.h&gt;</code></pre><p>Methods from class SoSFBitMask:</p><p>static SoType getClassTypeId() virtual void getTypeId() const int getValue() const void setValue(int newValue) int operator =(int newValue) int operator ==(const SoSFBitMask &amp;f) const int operator !=(const SoSFBitMask &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A single-value field that contains a mask of bit flags, stored as an integer. Nodes that use this field class define mnemonic names for the bit flags. These names should be used when setting or testing the values of the field, even though the values are treated as integers in the methods.</p>
<p>The bit-wise &quot;&amp;&quot; and &quot;|&quot; operators should be used when testing and setting flags in a mask. For example, to turn on the sides of a 3D text node and turn off the back you would write:</p>
<pre>text3-&gt;parts = text3-&gt;parts.getValue() | SoText3::SIDES;
text3-&gt;parts = text3-&gt;parts.getValue() &amp; ~SoText3::BACK;
</pre><p><br/>
<br/> <b>SoSFBitMasks</b> are written to file as one or more mnemonic enumerated type names, in this format:</p><pre>( flag1 | flag2 | ... )
</pre><p>If only one flag is used in a mask, the parentheses are optional. These names differ among uses of this field in various node or engine classes. See their man pages for the names.</p>
<p>The field values may also be represented as integers, but this is not guaranteed to be portable.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(int newValue)</b> <br/> <br/> <b>int	</b><b></b><b>operator =</b><b>(int newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFBitMask &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFBitMask &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFBitMask</b></p>
