---
title: "SoBaseColor(3)"
name: "sobasecolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobasecolor/"
description: "SoBaseColor – node that defines an object's base color"
---

<p>SoBaseColor – node that defines an object's base color</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseColor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoBaseColor.h&gt;</code></pre><p>Fields from class SoBaseColor:</p><p>SoMFColor rgb</p><p>Methods from class SoBaseColor:</p><pre><code>SoBaseColor()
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
<p>This node defines the base color (or colors) of subsequent shape nodes in the scene graph. <b>SoBaseColor</b> sets only the diffuse color(s) of the current material and has no effect on the material's other attributes.</p> <h2>FIELDS</h2><p><b>SoMFColor	</b><b></b><b>rgb</b> <br/> <br/> RGB color(s).</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoBaseColor</b><b>()</b> <br/> <br/> Creates a base color node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current base color in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>BaseColor {</b>
rgb	0.8 0.8 0.8
}</pre> <h2>SEE ALSO</h2>
<p><b>SoMaterial, SoPackedColor</b></p>
