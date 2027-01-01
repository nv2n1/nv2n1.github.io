---
title: "SoComplexity(3)"
name: "socomplexity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socomplexity/"
description: "SoComplexity – shape complexity node"
---

<p>SoComplexity – shape complexity node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoComplexity</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoComplexity.h&gt;</code></pre><p>enum Type { SoComplexity::SCREEN_SPACE Set complexity based on screen size SoComplexity::OBJECT_SPACE Set complexity independent of screen size SoComplexity::BOUNDING_BOX Draw all shapes as bounding boxes }</p><p>Fields from class SoComplexity:</p><p>SoSFEnum type SoSFFloat value SoSFFloat textureQuality</p><p>Methods from class SoComplexity:</p><pre><code>SoComplexity()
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
<p>This node sets the current shape complexity value. This is a heuristic value which provides a hint at what geometric complexity to render shape nodes. Values range from 0 to 1, where 0 means minimum complexity and 1 means maximum complexity. Each shape node interprets complexity in its own way.</p>
<p>Shape complexity always affects rendering and primitive generation for the <b>SoCallbackAction</b>. For some shapes, it also affects picking.</p>
<p>There are three ways to interpret shape complexity, depending on the <b>type</b> field. <b>BOUNDING_BOX</b> complexity ignores the <b>value</b> field and renders all shapes as bounding boxes, using the current material, drawing style, etc. The other two types use the <b>value</b> field to determine the tessellation of shapes into polygons. <b>OBJECT_SPACE</b> complexity uses <b>value</b> directly to determine the tessellation. <b>SCREEN_SPACE</b> complexity depends on <b>value</b> and the projected size of the shape on the screen; a <b>value</b> of 0 produces the minimum tessellation for a shape, and a <b>value</b> of 1 produces a tessellation that is fine enough that each edge of a polygon is about 1 or two pixels in length. Since the projected size depends on the camera position, objects may be tessellated differently every frame if the camera is moving; note that this may have adverse effects on render caching in <b>SoSeparator</b> nodes.</p>
<p>The <b>SoComplexity</b> node also sets a hint for the quality of textures applied to shapes, based on the value of the <b>textureQuality</b> field. The texture quality will take effect at the next Texture2 node; Texture2 nodes previously traversed will not be affected.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>type</b> <br/> <br/> How shape complexity is interpreted.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>value</b> <br/> <br/> Complexity value.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>textureQuality</b> <br/> <br/> Hint about texture quality. A value of 0 indicates that the fastest texturing should be used, while a value of 1 indicates that the best quality texturing should be used.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoComplexity</b><b>()</b> <br/> <br/> Creates a complexity node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Sets the current complexity in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Complexity {</b>
type	OBJECT_SPACE
value	0.5
textureQuality	0.5
}</pre> <h2>SEE ALSO</h2>
<p><b>SoShape, SoShapeHints, SoTexture2</b></p>
