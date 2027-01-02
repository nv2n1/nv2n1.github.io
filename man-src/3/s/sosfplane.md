---
title: "SoSFPlane(3)"
name: "sosfplane"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfplane/"
description: "SoSFPlane – field containing a plane equation"
---

<p>SoSFPlane – field containing a plane equation</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFPlane</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFPlane.h&gt;</code></pre><p>Methods from class SoSFPlane:</p><p>static SoType getClassTypeId() virtual void getTypeId() const const SbPlane &amp; getValue() const const SbPlane &amp; operator =(const SbPlane &amp; newValue) void setValue(const SbPlane &amp; newValue) int operator ==(const SoSFPlane &amp;f) const int operator !=(const SoSFPlane &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing a plane equation (an SbPlane).</p>
<p><b>SoSFPlanes</b> are written to file as four floating point values separated by whitespace. The first three are the normal direction of the plane, the fourth is the distance of the plane from the origin (in the direction of the normal).</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbPlane &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbPlane &amp;	</b><b></b><b>operator =</b><b>(const SbPlane &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbPlane &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFPlane &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFPlane &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SbPlane, SoField, SoSField, SoMFPlane</b></p>
