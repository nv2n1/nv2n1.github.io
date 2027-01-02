---
title: "SoSFPath(3)"
name: "sosfpath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfpath/"
description: "SoSFPath – field containing a pointer to an SoPath"
---

<p>SoSFPath – field containing a pointer to an SoPath</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFPath</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFPath.h&gt;</code></pre><p>Methods from class SoSFPath:</p><p>static SoType getClassTypeId() virtual void getTypeId() const SoPath * getValue() const SoPath * operator =(SoPath * newValue) void setValue(SoPath * newValue) int operator ==(const SoSFPath &amp;f) const int operator !=(const SoSFPath &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>This field maintains a pointer to an <b>SoPath</b> instance, correctly maintaining its reference count.</p>
<p><b>SoSFPaths</b> are written to file as the path they point to. See the <b>SoPath</b> manual page for a description of the file format for a path.</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>operator =</b><b>(SoPath * newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(SoPath * newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFPath &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFPath &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFPath, SoPath</b></p>
