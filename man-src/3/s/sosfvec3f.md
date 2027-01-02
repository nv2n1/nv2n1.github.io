---
title: "SoSFVec3f(3)"
name: "sosfvec3f"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfvec3f/"
description: "SoSFVec3f – field containing a three-dimensional vector"
---

<p>SoSFVec3f – field containing a three-dimensional vector</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFVec3f</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFVec3f.h&gt;</code></pre><p>Methods from class SoSFVec3f:</p><p>void setValue(float x, float y, float z) void setValue(const float xyz[3]) static SoType getClassTypeId() virtual void getTypeId() const const SbVec3f &amp; getValue() const const SbVec3f &amp; operator =(const SbVec3f &amp; newValue) void setValue(const SbVec3f &amp; newValue) int operator ==(const SoSFVec3f &amp;f) const int operator !=(const SoSFVec3f &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>Field containing a three-dimensional vector.</p>
<p><b>SoSFVec3fs</b> are written to file as three floating point values separated by whitespace.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValue</b><b>(float x, float y, float z)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const float xyz[3])</b> <br/> <br/> Sets the field to the given value.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>operator =</b><b>(const SbVec3f &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbVec3f &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFVec3f &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFVec3f &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFVec3f</b></p>
