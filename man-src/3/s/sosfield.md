---
title: "SoSField(3)"
name: "sosfield"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosfield/"
description: "SoSField – abstract base class for all single-value fields"
---

<p>SoSField – abstract base class for all single-value fields</p> <h2>INHERITS FROM</h2>
<p>SoField &gt; SoSField</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/fields/SoField.h&gt;</code></pre><p>Methods from class SoSField:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoField:</p><p>void setIgnored(SbBool ignore) SbBool isIgnored() const SbBool isDefault() const virtual SoType getTypeId() const virtual SbBool isOfType(SoType type) const SbBool set(const char *valueString) void get(SbString &amp;valueString) int operator ==(const SoField &amp;f) const int operator !=(const SoField &amp;f) const void touch() SbBool connectFrom(SoField *fromField) SbBool connectFrom(SoEngineOutput *fromEngine) void disconnect() SbBool isConnected() const SbBool isConnectedFromField() const SbBool getConnectedField(SoField *&amp;writingField) const SbBool isConnectedFromEngine() const SbBool getConnectedEngine(SoEngineOutput *&amp;engineOutput) const void enableConnection(SbBool flag) SbBool isConnectionEnabled() const int getForwardConnections(SoFieldList &amp;list) const SoFieldContainer * getContainer() const</p><h2>DESCRIPTION</h2>
<p>Each class derived from <b>SoSField</b> begins with an <b>SoSF</b> prefix and contains one value of a particular type. Each has <b>setValue()</b> and <b>getValue()</b> methods that are used to change or access this value. In addition, some field classes have extra convenience routines that allow values to be set or retrieved in other related formats (see below).</p>
<p>In addition to <b>setValue()</b>, all single-value fields overload the &quot;=&quot; assignment operator to set the field value from the correct datatype or from another field instance of the same type.</p>
<p>The value of a single-value field is written to file in a format dependent on the field type; see the subclass man pages for details.</p>
<p>A field that is ignored has a tilde (~) either in place of the value (if the actual value is the default) or after it (otherwise).</p> <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type identifier for this field class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField, SoMField</b></p>
