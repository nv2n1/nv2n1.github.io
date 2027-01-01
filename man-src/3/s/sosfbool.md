---
title: "SoSFBool(3)"
name: "sosfbool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfbool/"
description: "SoSFBool – field containing a single boolean value"
---

<p>SoSFBool – field containing a single boolean value</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFBool</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFBool.h&gt;</code></pre><p>Methods from class SoSFBool:</p><p>static SoType getClassTypeId() virtual void getTypeId() const SbBool getValue() const SbBool operator =(SbBool newValue) void setValue(SbBool newValue) int operator ==(const SoSFBool &amp;f) const int operator !=(const SoSFBool &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing a single boolean (true or false) value.</p>
<p><b>SoSFBools</b> may be written to file as &quot;0&quot; (representing FALSE), &quot;1&quot;, &quot;TRUE&quot;, or &quot;FALSE&quot;.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>operator =</b><b>(SbBool newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(SbBool newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFBool &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFBool &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFBool</b></p>
