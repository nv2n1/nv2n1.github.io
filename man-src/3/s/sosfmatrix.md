---
title: "SoSFMatrix(3)"
name: "sosfmatrix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfmatrix/"
description: "SoSFMatrix – field containing a 4x4 matrix"
---

<p>SoSFMatrix – field containing a 4x4 matrix</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFMatrix</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFMatrix.h&gt;</code></pre><p>Methods from class SoSFMatrix:</p><p>void setValue(float a11, float a12, float a13, float a14, float a21, float a22, float a23, float a24, float a31, float a32, float a33, float a34, float a41, float a42, float a43, float a44) static SoType getClassTypeId() virtual void getTypeId() const const SbMatrix &amp; getValue() const const SbMatrix &amp; operator =(const SbMatrix &amp; newValue) void setValue(const SbMatrix &amp; newValue) int operator ==(const SoSFMatrix &amp;f) const int operator !=(const SoSFMatrix &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing a transformation matrix (an <b>SbMatrix</b>).</p>
<p><b>SoSFMatrices</b> are written to file as 16 floating point numbers separated by whitespace. For example, an identity matrix is written as:</p>
<pre>1 0 0 0  0 1 0 0  0 0 1 0  0 0 0 1
</pre> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValue</b><b>(float a11, float a12, float a13, float a14, float a21, float a22, float a23, float a24, float a31, float a32, float a33, float a34, float a41, float a42, float a43, float a44)</b> <br/> <br/> Sets this field to contain the matrix given by the 16 values. For a translation matrix, the x, y and z translations should be in the a41, a42, and a43 arguments.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbMatrix &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbMatrix &amp;	</b><b></b><b>operator =</b><b>(const SbMatrix &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbMatrix &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFMatrix &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFMatrix &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFMatrix, SbMatrix</b></p>
