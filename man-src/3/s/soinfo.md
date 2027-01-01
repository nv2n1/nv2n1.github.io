---
title: "SoInfo(3)"
name: "soinfo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soinfo/"
description: "SoInfo – node containing information text string"
---

<p>SoInfo – node containing information text string</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoInfo</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoInfo.h&gt;</code></pre><p>Fields from class SoInfo:</p><p>SoSFString string</p><p>Methods from class SoInfo:</p><pre><code>SoInfo()
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This class defines a information node in the scene graph. This node has no effect during traversal. It is used to store information in the scene graph, typically for application-specific purposes, copyright messages, or other strings. This node differs from the <b>SoLabel</b> node in that it stores its information in an <b>SbString</b> instead of an <b>SbName</b>; the <b>SbString</b> is more efficient for storing long strings that don't have to be accessed very often. Use an <b>SoLabel</b> node for short strings that have to be accessed more often.</p> <h2>FIELDS</h2><p><b>SoSFString	</b><b></b><b>string</b> <br/> <br/> Defines the info string value as an <b>SbString</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoInfo</b><b>()</b> <br/> <br/> Creates an info node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Info {</b>
string	&quot;&lt;Undefined info&gt;&quot;
}</pre> <h2>SEE ALSO</h2>
<p><b>SbString, SoLabel</b></p>
