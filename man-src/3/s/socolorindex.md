---
title: "SoColorIndex(3)"
name: "socolorindex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socolorindex/"
description: "SoColorIndex – surface color index node"
---

<p>SoColorIndex – surface color index node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoColorIndex</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoColorIndex.h&gt;</code></pre><p>Fields from class SoColorIndex:</p><p>SoMFInt32 index</p><p>Methods from class SoColorIndex:</p><pre><code>SoColorIndex()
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
<p>This node specifies the color to use for subsequent shapes as an index into the current color table. This is used only for <b>BASE_COLOR</b> lighting (see <b>SoLightModel</b>) in color index mode. Color index mode may be enabled by the window in which rendering occurs.</p>
<p>Since color indices make sense only in the context of OpenGL rendering, this node implements only a method for the <b>SoGLRenderAction</b>.</p> <h2>FIELDS</h2><p><b>SoMFInt32	</b><b></b><b>index</b> <br/> <br/> Color index.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoColorIndex</b><b>()</b> <br/> <br/> Creates a color index node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Sets the color index for subsequent shapes rendered with <b>BASE_COLOR</b> lighting.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ColorIndex {</b>
index	1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoBaseColor, SoLightModel</b></p>
