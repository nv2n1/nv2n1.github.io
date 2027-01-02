---
title: "SoText3(3)"
name: "sotext3"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotext3/"
description: "SoText3 – 3D text shape node"
---

<p>SoText3 – 3D text shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoText3</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoText3.h&gt;</code></pre><p>enum Justification { SoText3::LEFT Left edges of all strings are aligned SoText3::RIGHT Right edges of all strings are aligned SoText3::CENTER Centers of all strings are aligned }</p><p>enum Part { SoText3::FRONT Front faces of characters SoText3::SIDES Extruded sides of characters SoText3::BACK Back faces of characters SoText3::ALL All parts }</p><p>Fields from class SoText3:</p><p>SoMFString string SoSFFloat spacing SoSFBitMask parts SoSFEnum justification</p><p>Methods from class SoText3:</p><pre><code>SoText3()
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
<p>This node defines one or more strings of 3D text. In contrast with <b>SoText2</b>, 3D text can be rotated, scaled, lighted, and textured, just like all other 3D shapes. Each character in a 3D text string is created by extruding an outlined version of the character (in the current typeface) along the current profile, as defined by nodes derived from <b>SoProfile</b>. The default text profile, if none is specified, is a straight line segment one unit long.</p>
<p>The text origin is at (0,0,0) after applying the current transformation. The scale of the text is affected by the <b>size</b> field of the current <b>SoFont</b> as well as the current transformation.</p>
<p><b>SoText3</b> uses the current set of materials when rendering. If the material binding is <b>OVERALL</b>, then the whole text is drawn with the first material. If it is <b>PER_PART</b> or <b>PER_PART_INDEXED</b>, the front part of the text is drawn with the first material, the sides with the second, and the back with the third.</p>
<p>Textures are applied to 3D text as follows. On the front and back faces of the text, the texture origin is at the base point of the first string; the base point is at the lower left for justification <b>LEFT</b>, at the lower right for <b>RIGHT</b>, and at the lower center for <b>CENTER</b>. The texture is scaled equally in both S and T dimensions, with the font height representing 1 unit. S increases to the right on the front faces and to the left on the back faces. On the sides, the texture is scaled the same as on the front and back. S is equal to 0 at the rear edge of the side faces. The T origin can occur anywhere along each character, depending on how that character's outline is defined.</p> <h2>FIELDS</h2><p><b>SoMFString	</b><b></b><b>string</b> <br/> <br/> The text string(s) to display. Each string will appear on its own line. The string(s) can be ascii or UTF-8.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>spacing</b> <br/> <br/> Defines the distance (in the negative y direction) between the base points of successive strings, measured with respect to the current font height. A value of 1 indicates single spacing, a value of 2 indicates double spacing, and so on.</p>
<p> <br/> <br/> <b>SoSFBitMask	</b><b></b><b>parts</b> <br/> <br/> Which parts of text are visible. Note that, for speed, the default for this field is <b>FRONT</b> only.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>justification</b> <br/> <br/> Indicates placement and alignment of strings. With <b>LEFT</b> justification, the left edge of the first line is at the (transformed) origin, and all left edges are aligned. <b>RIGHT</b> justification is similar. <b>CENTER</b> justification places the center of the first string at the (transformed) origin, with the centers of all remaining strings aligned under it.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoText3</b><b>()</b> <br/> <br/> Creates a 3D text node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws text based on the current font, profiles, transformation, drawing style, material, texture, complexity, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Performs a pick on the text. The string index and character position are available from the <b>SoTextDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses the text.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle used to approximate the text geometry.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Text3 {</b>
string	&quot;&quot;
spacing	1
justification	LEFT
parts	FRONT
}</pre> <h2>SEE ALSO</h2>
<p><b>SoFont, SoProfile, SoText2, SoTextDetail</b></p>
