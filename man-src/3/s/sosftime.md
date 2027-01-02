---
title: "SoSFTime(3)"
name: "sosftime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosftime/"
description: "SoSFTime – field containing an SbTime"
---

<p>SoSFTime – field containing an SbTime</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFTime</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFTime.h&gt;</code></pre><p>Methods from class SoSFTime:</p><p>static SoType getClassTypeId() virtual void getTypeId() const const SbTime &amp; getValue() const const SbTime &amp; operator =(const SbTime &amp; newValue) void setValue(const SbTime &amp; newValue) int operator ==(const SoSFTime &amp;f) const int operator !=(const SoSFTime &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A multiple-value field that contains any number of time values.</p>
<p><b>SoSFTimes</b> are written to file as a double-precision floating point value representing the length of time in seconds. Absolute times are measured relative to 00:00:00 GMT, January 1, 1970.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbTime &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbTime &amp;	</b><b></b><b>operator =</b><b>(const SbTime &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbTime &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFTime &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFTime &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SbTime, SoField, SoSField, SoMFTime</b></p>
