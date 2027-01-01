---
title: "SoDrawStyle(3)"
name: "sodrawstyle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodrawstyle/"
description: "SoDrawStyle – node that defines the style to use when rendering"
---

<p>SoDrawStyle – node that defines the style to use when rendering</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoDrawStyle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoDrawStyle.h&gt;</code></pre><p>enum Style { SoDrawStyle::FILLED Draw filled regions SoDrawStyle::LINES Draw only outlines (wire frame) SoDrawStyle::POINTS Draw points at vertices SoDrawStyle::INVISIBLE Do not draw anything at all }</p><p>Fields from class SoDrawStyle:</p><p>SoSFEnum style SoSFFloat pointSize SoSFFloat lineWidth SoSFUShort linePattern</p><p>Methods from class SoDrawStyle:</p><pre><code>SoDrawStyle()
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
<p>This node defines the current drawing style for all subsequent shape nodes in a scene graph. <b>SoDrawStyle</b> specifies how primitives should be rendered. The drawing style has no effect on picking or callback primitive generation.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>style</b> <br/> <br/> Drawing style.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>pointSize</b> <br/> <br/> Radius of points (for <b>POINTS</b> style).</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>lineWidth</b> <br/> <br/> Width of lines (for <b>LINES</b> style).</p>
<p> <br/> <br/> <b>SoSFUShort	</b><b></b><b>linePattern</b> <br/> <br/> Stipple pattern for lines (for <b>LINES</b> style). Values can range from 0 (invisible) to 0xffff (solid). This specifies how dashed or dotted lines will be drawn.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDrawStyle</b><b>()</b> <br/> <br/> Creates a drawing style node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current drawing style.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DrawStyle {</b>
style	FILLED
pointSize	0
lineWidth	0
linePattern	0xffff
}</pre> <h2>SEE ALSO</h2>
<p><b>SoLightModel, SoPickStyle, SoShapeHints</b></p>
