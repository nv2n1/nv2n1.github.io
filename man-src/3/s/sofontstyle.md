---
title: "SoFontStyle(3)"
name: "sofontstyle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofontstyle/"
description: "SoFontStyle – simple 3D text shape node"
---

<p>SoFontStyle – simple 3D text shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoFont &gt; SoFontStyle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoFontStyle.h&gt;</code></pre><p>enum Family { SoFontStyle::SERIF Use Serif style (such as Times-Roman) SoFontStyle::SANS Use Sans Serif style (such as Helvetica) SoFontStyle::TYPEWRITER Use fixed pitch style (such as Courier) }</p><p>enum Style { SoFontStyle::NONE No modification to Family SoFontStyle::BOLD Embolden Family SoFontStyle::ITALIC Italicize or Slant Family }</p><p>Fields from class SoFontStyle:</p><p>SoSFEnum family SoSFBitMask style</p><p>Fields from class SoFont:</p><p>SoSFName name SoSFFloat size</p><p>Methods from class SoFontStyle:</p><pre><code>SoFontStyle()
static SoType getClassTypeId()
SbString getFontName()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node defines the current font family and style for all subsequent text shapes in the scene graph.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>family</b> <br/> <br/> Defines the family of font to use.</p>
<p> <br/> <br/> <b>SoSFBitMask	</b><b></b><b>style</b> <br/> <br/> Defines style modifications to the chosen font, either bold or italic or no change.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoFontStyle</b><b>()</b> <br/> <br/> Creates a font style node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>SbString	</b><b></b><b>getFontName</b><b>()</b> <br/> <br/> Returns the font name used by this node based on the settings of family and style.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Sets the font family and style in the current traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>FontStyle {</b>
name	&quot;defaultFont&quot;
size	10
family	SERIF
style	NONE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAsciiText, SoFont, SoText2, SoText3</b></p>
