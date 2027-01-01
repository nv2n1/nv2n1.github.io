---
title: "SoMaterialBinding(3)"
name: "somaterialbinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somaterialbinding/"
description: "SoMaterialBinding – node that specifies how multiple materials are bound to shapes"
---

<p>SoMaterialBinding – node that specifies how multiple materials are bound to shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoMaterialBinding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoMaterialBinding.h&gt;</code></pre><p>enum Binding { SoMaterialBinding::OVERALL Whole object has same material SoMaterialBinding::PER_PART One material for each part of object SoMaterialBinding::PER_PART_INDEXED One material for each part, indexed SoMaterialBinding::PER_FACE One material for each face of object SoMaterialBinding::PER_FACE_INDEXED One material for each face, indexed SoMaterialBinding::PER_VERTEX One material for each vertex of object SoMaterialBinding::PER_VERTEX_INDEXED One material for each vertex, indexed }</p><p>Fields from class SoMaterialBinding:</p><p>SoSFEnum value</p><p>Methods from class SoMaterialBinding:</p><pre><code>SoMaterialBinding()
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
<p>This node specifies how the current materials are bound to shapes that follow in the scene graph. Each shape node may interpret bindings differently. The current material always has a base value, which is defined by the first value of all material fields. Since material fields may have multiple values, the binding determines how these values are distributed over a shape.</p>
<p>The bindings for faces and vertices are meaningful only for shapes that are made from faces and vertices. Similarly, the indexed bindings are only used by the shapes that allow indexing.</p>
<p>The bindings apply only to diffuse colors and transparency. Other materials (emissive, specular, ambient, shininess) will have the first value applied to the entire shape, regardless of the material binding or the number provided.</p>
<p>If the number of transparencies is less than the number of diffuse colors, only the first transparency value will be used, regardless of the material binding. If the number of diffuse colors in the state is less than the number required for the given binding, a debug warning will be printed and unpredictable colors will result.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>value</b> <br/> <br/> Specifies how to bind materials to shapes.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoMaterialBinding</b><b>()</b> <br/> <br/> Creates a material binding node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current material binding type.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>MaterialBinding {</b>
value	OVERALL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoMaterial, SoNormalBinding, SoShape, SoTextureCoordinateBinding</b></p>
