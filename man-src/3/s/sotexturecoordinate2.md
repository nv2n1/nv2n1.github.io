---
title: "SoTextureCoordinate2(3)"
name: "sotexturecoordinate2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotexturecoordinate2/"
description: "SoTextureCoordinate2 – 2D texture coordinate node"
---

<p>SoTextureCoordinate2 – 2D texture coordinate node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTextureCoordinate2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTextureCoordinate2.h&gt;</code></pre><p>Fields from class SoTextureCoordinate2:</p><p>SoMFVec2f point</p><p>Methods from class SoTextureCoordinate2:</p><pre><code>SoTextureCoordinate2()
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
<p>This node defines a set of 2D coordinates to be used to map textures to subsequent vertex-based shapes (those derived from <b>SoVertexShape</b>). It replaces the current texture coordinates in the rendering state for the shapes to use.</p>
<p>The current texture coordinate binding (see <b>SoTextureCoordinateBinding</b>) determines how texture coordinates are mapped to vertices of shapes. An alternative to using explicit texture coordinates is to generate them using a function; see <b>SoTextureCoordinateFunction</b>.</p>
<p>Texture coordinates range from 0 to 1 across the texture. The horizontal coordinate, called <b>S</b>, is specified first, followed by the vertical coordinate, <b>T</b>.</p> <h2>FIELDS</h2><p><b>SoMFVec2f	</b><b></b><b>point</b> <br/> <br/> Texture coordinate points.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTextureCoordinate2</b><b>()</b> <br/> <br/> Creates a texture coordinate node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current texture coordinates in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TextureCoordinate2 {</b>
point	[  ]
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTexture2, SoTextureCoordinateBinding, SoTextureCoordinateFunction, SoVertexShape</b></p>
