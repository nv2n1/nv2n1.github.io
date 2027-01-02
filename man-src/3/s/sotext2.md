---
title: "SoText2(3)"
name: "sotext2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotext2/"
description: "SoText2 – screen-aligned 2D text shape node"
---

<p>SoText2 – screen-aligned 2D text shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoText2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoText2.h&gt;</code></pre><p>enum Justification { SoText2::LEFT Left edges of all strings are aligned SoText2::RIGHT Right edges of all strings are aligned SoText2::CENTER Centers of all strings are aligned }</p><p>Fields from class SoText2:</p><p>SoMFString string SoSFFloat spacing SoSFEnum justification</p><p>Methods from class SoText2:</p><pre><code>SoText2()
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
<p>This node defines one or more strings of 2D text. The text is always aligned horizontally with the screen and does not change size with distance in a perspective projection. The text origin is at (0,0,0) after applying the current transformation. Rotations and scales have no effect on the orientation or size of 2D text, just the location.</p>
<p><b>SoText2</b> uses the current font to determine the typeface and size. The text is always drawn with the diffuse color of the current material; it is not lit, regardless of the lighting model. Furthermore, 2D text can not be textured, and it ignores the current drawing style and complexity.</p>
<p>Because 2D text is screen-aligned, it has some unusual characteristics. For example, the 3D bounding box surrounding a 2D text string depends on the current camera and the current viewport size, since changing the field of view or the mapping onto the window changes the relative size of the text with respect to the rest of the scene. This has implications for caching as well, since a render cache in an <b>SoSeparator</b> that contains an <b>SoText2</b> node depends on the current camera.</p> <h2>FIELDS</h2><p><b>SoMFString	</b><b></b><b>string</b> <br/> <br/> The text string(s) to display. Each string will appear on its own line. The string(s) can be ascii or UTF-8.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>spacing</b> <br/> <br/> Defines the distance (in the negative y direction) between the base points of successive strings, measured with respect to the current font height. A value of 1 indicates single spacing, a value of 2 indicates double spacing, and so on.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>justification</b> <br/> <br/> Indicates placement and alignment of strings. With <b>LEFT</b> justification, the left edge of the first line is at the (transformed) origin, and all left edges are aligned. <b>RIGHT</b> justification is similar. <b>CENTER</b> justification places the center of the first string at the (transformed) origin, with the centers of all remaining strings aligned under it.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoText2</b><b>()</b> <br/> <br/> Creates a 2D text node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws text based on the current font, at a location based on the current transformation.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Performs a pick on the text. Text will be picked if the picking ray intersects the bounding box of the strings. The string index and character position are available from the <b>SoTextDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses the text.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Text2 {</b>
string	&quot;&quot;
spacing	1
justification	LEFT
}</pre> <h2>SEE ALSO</h2>
<p><b>SoFont, SoText3, SoTextDetail</b></p>
