---
title: "SoSFString(3)"
name: "sosfstring"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfstring/"
description: "SoSFString – field containing a string"
---

<p>SoSFString – field containing a string</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFString</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFString.h&gt;</code></pre><p>Methods from class SoSFString:</p><p>setValue(const char *string) static SoType getClassTypeId() virtual void getTypeId() const const SbString &amp; getValue() const const SbString &amp; operator =(const SbString &amp; newValue) void setValue(const SbString &amp; newValue) int operator ==(const SoSFString &amp;f) const int operator !=(const SoSFString &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing an ASCII string (sequence of characters). Inventor does not support non-ASCII strings.</p>
<p><b>SoSFStrings</b> are written to file as a sequence of ASCII characters in double quotes (optional if the string doesn't contain any whitespace). Any characters (including newlines) may appear within the quotes. To include a double quote character within the string, precede it with a backslash. For example:</p>
<pre>Testing
&quot;One, Two, Three&quot;
&quot;He said, \&quot;Immel did it!\&quot;&quot;
</pre><p><br/>
are all valid strings.</p><h2>METHODS</h2><p><b>	</b><b></b><b>setValue</b><b>(const char *string)</b> <br/> <br/> Convenience method to set the field's value given a character array.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbString &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbString &amp;	</b><b></b><b>operator =</b><b>(const SbString &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbString &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFString &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFString &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SbString, SoField, SoSField, SoMFString</b></p>
