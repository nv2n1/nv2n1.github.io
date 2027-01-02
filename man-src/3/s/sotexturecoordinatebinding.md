---
title: "SoTextureCoordinateBinding(3)"
name: "sotexturecoordinatebinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotexturecoordinatebinding/"
description: "SoTextureCoordinateBinding – node that specifies how texture coordinates are bound to shapes"
---

<p>SoTextureCoordinateBinding – node that specifies how texture coordinates are bound to shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTextureCoordinateBinding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTextureCoordinateBinding.h&gt;</code></pre><p>enum Binding { SoTextureCoordinateBinding::PER_VERTEX Current texture coordinates are applied sequentially to vertices of shape SoTextureCoordinateBinding::PER_VERTEX_INDEXED Current texture coordinates are indexed per vertex }</p><p>Fields from class SoTextureCoordinateBinding:</p><p>SoSFEnum value</p><p>Methods from class SoTextureCoordinateBinding:</p><pre><code>SoTextureCoordinateBinding()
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
<p>This node specifies how the current texture coordinates are bound to vertex-based shapes that follow in the scene graph. The <b>DEFAULT</b> binding causes each shape to define its own default coordinates. These default coordinates typically cause a texture to be mapped across the whole surface of a shape.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>value</b> <br/> <br/> Specifies how to bind texture coordinates to shapes.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTextureCoordinateBinding</b><b>()</b> <br/> <br/> Creates a texture coordinate binding node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current texture coordinate binding type.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TextureCoordinateBinding {</b>
value	PER_VERTEX_INDEXED
}</pre> <h2>SEE ALSO</h2>
<p><b>SoMaterialBinding, SoNormalBinding, SoTexture2, SoTexture2Transform, SoTextureCoordinate2, SoTextureCoordinateFunction, SoVertexShape</b></p>
