---
title: "SoFont(3)"
name: "sofont"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofont/"
description: "SoFont – node that defines font type and size for text"
---

<p>SoFont – node that defines font type and size for text</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoFont</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoFont.h&gt;</code></pre><p>Fields from class SoFont:</p><p>SoSFName name SoSFFloat size</p><p>Methods from class SoFont:</p><pre><code>SoFont()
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
<p>This node defines the current font type and point size for all subsequent text shapes in the scene graph. Fonts are specified with PostScript names, except for the default font. The default font is called <b>&quot;defaultFont&quot;</b> and is the standard SGI graphics font for 2D text. <b>&quot;Utopia&quot;</b> is the standard Inventor font for 3D text.</p> <h2>FIELDS</h2><p><b>SoSFName	</b><b></b><b>name</b> <br/> <br/> This field defines the font name as a PostScript name. For example, Times Roman would be specified as <b>Times-Roman</b>. Multiple fonts can be specified by separating the font names with semicolons. When multiple fonts are specified, the first font in the list that contains a given character is used to render that character.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>size</b> <br/> <br/> This field defines the font size. The value is in points for 2D text and is in the current units for 3D text.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoFont</b><b>()</b> <br/> <br/> Creates a font node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Sets the font name and size in the current traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Font {</b>
name	&quot;defaultFont&quot;
size	10
}</pre> <h2>SEE ALSO</h2>
<p><b>SoText2, SoText3</b></p>
