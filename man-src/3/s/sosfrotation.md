---
title: "SoSFRotation(3)"
name: "sosfrotation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfrotation/"
description: "SoSFRotation – field containing a rotation"
---

<p>SoSFRotation – field containing a rotation</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFRotation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFRotation.h&gt;</code></pre><p>Methods from class SoSFRotation:</p><p>void getValue(const SbVec3f &amp;axis, float &amp;angle) const void setValue(float q0, float q1, float q2, float q3) setValue(float q[4]) void setValue(const SbVec3f &amp;axis, float angle) static SoType getClassTypeId() virtual void getTypeId() const const SbRotation &amp; getValue() const const SbRotation &amp; operator =(const SbRotation &amp; newValue) void setValue(const SbRotation &amp; newValue) int operator ==(const SoSFRotation &amp;f) const int operator !=(const SoSFRotation &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing a single <b>SbRotation</b> (an arbitrary rotation).</p>
<p><b>SoSFRotations</b> are written to file as four floating point values separated by whitespace. The 4 values represent an axis of rotation followed by the amount of right-handed rotation about that axis, in radians. For example, a 180 degree rotation about the Y axis is:</p>
<pre>0 1 0  3.14159265
</pre> <h2>METHODS</h2><p><b>void	</b><b></b><b>getValue</b><b>(const SbVec3f &amp;axis, float &amp;angle) const</b> <br/> <br/> Gets the value of the field as an axis/angle.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(float q0, float q1, float q2, float q3)</b> <br/> <br/> <b>	</b><b></b><b>setValue</b><b>(float q[4])</b> <br/> <br/> Set the field to the given quaternion.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbVec3f &amp;axis, float angle)</b> <br/> <br/> Set the field to the rotation given by axis/angle.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbRotation &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbRotation &amp;	</b><b></b><b>operator =</b><b>(const SbRotation &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbRotation &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFRotation &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFRotation &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SbRotation, SoField, SoSField, SoMFRotation</b></p>
