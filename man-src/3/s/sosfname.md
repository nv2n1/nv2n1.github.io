---
title: "SoSFName(3)"
name: "sosfname"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfname/"
description: "SoSFName – field containg a name"
---

<p>SoSFName – field containg a name</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField &gt; SoSFName</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoSFName.h&gt;</code></pre><p>Methods from class SoSFName:</p><p>void setValue(const char *string) static SoType getClassTypeId() virtual void getTypeId() const const SbName &amp; getValue() const const SbName &amp; operator =(const SbName &amp; newValue) void setValue(const SbName &amp; newValue) int operator ==(const SoSFName &amp;f) const int operator !=(const SoSFName &amp;f) const</p><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>A field containing a name. Names are short series of characters generally used for labels or names, and are stored in a special table designed to allow fast lookup and comparison. For most purposes, an <b>SoSFString</b> field is probably more appropriate.</p>
<p><b>SoSFNames</b> are written to file as a string of characters. Names must begin with an underscore or alphabetic character, and must consist entirely of underscores, alphabetic characters, or numbers.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>setValue</b><b>(const char *string)</b> <br/> <br/> Set this field to the name equivalent to the given string.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> <b>virtual void	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type for this class or a particular object of this class.</p>
<p> <br/> <br/> <b>const SbName &amp;	</b><b></b><b>getValue</b><b>() const</b> <br/> <br/> Returns this field's value.</p>
<p> <br/> <br/> <b>const SbName &amp;	</b><b></b><b>operator =</b><b>(const SbName &amp; newValue)</b> <br/> <br/> <b>void	</b><b></b><b>setValue</b><b>(const SbName &amp; newValue)</b> <br/> <br/> Sets this field to <b>newValue</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SoSFName &amp;f) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SoSFName &amp;f) const</b> <br/> <br/> Returns TRUE if <b>f</b> is of the same type and has the same value as this field.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoSField, SoMFName</b></p>
