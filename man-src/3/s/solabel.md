---
title: "SoLabel(3)"
name: "solabel"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solabel/"
description: "SoLabel – node containing label text string"
---

<p>SoLabel – node containing label text string</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoLabel</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLabel.h&gt;</code></pre><p>Fields from class SoLabel:</p><p>SoSFName label</p><p>Methods from class SoLabel:</p><pre><code>SoLabel()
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
<p>This class defines a label node in the scene graph. This node has no effect during traversal. It is used to store text labels in the scene graph, typically for application-specific identification of subgraphs when node naming is not appropriate.</p> <h2>FIELDS</h2><p><b>SoSFName	</b><b></b><b>label</b> <br/> <br/> Defines the label string value as an <b>SbName</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLabel</b><b>()</b> <br/> <br/> Creates a label node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Label {</b>
label	&quot;&lt;Undefined label&gt;&quot;
}</pre> <h2>SEE ALSO</h2>
<p><b>SbName, SoInfo</b></p>
