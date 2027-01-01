---
title: "SoNormalBinding(3)"
name: "sonormalbinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonormalbinding/"
description: "SoNormalBinding – node that specifies how multiple surface normals are bound to shapes"
---

<p>SoNormalBinding – node that specifies how multiple surface normals are bound to shapes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoNormalBinding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNormalBinding.h&gt;</code></pre><p>enum Binding { SoNormalBinding::OVERALL Whole object has same normal SoNormalBinding::PER_PART One normal for each part of object SoNormalBinding::PER_PART_INDEXED One normal for each part, indexed SoNormalBinding::PER_FACE One normal for each face of object SoNormalBinding::PER_FACE_INDEXED One normal for each face, indexed SoNormalBinding::PER_VERTEX One normal for each vertex of object SoNormalBinding::PER_VERTEX_INDEXED One normal for each vertex, indexed }</p><p>Fields from class SoNormalBinding:</p><p>SoSFEnum value</p><p>Methods from class SoNormalBinding:</p><pre><code>SoNormalBinding()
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
<p>This node specifies how the current normals are bound to shapes that follow in the scene graph. Each shape node may interpret bindings differently.</p>
<p>The bindings for faces and vertices are meaningful only for shapes that are made from faces and vertices. Similarly, the indexed bindings are only used by the shapes that allow indexing. For bindings that require multiple normals, be sure to have at least as many normals defined as are necessary; otherwise, errors will occur.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>value</b> <br/> <br/> Specifies how to bind normals to shapes.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoNormalBinding</b><b>()</b> <br/> <br/> Creates a normal binding node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> Sets the current normal binding type.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>NormalBinding {</b>
value	PER_VERTEX_INDEXED
}</pre> <h2>SEE ALSO</h2>
<p><b>SoMaterialBinding, SoNormal, SoTextureCoordinateBinding, SoVertexShape</b></p>
