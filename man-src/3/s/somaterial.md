---
title: "SoMaterial(3)"
name: "somaterial"
section: "3"
letter: "s"
url: "/docs/linux/man/3-somaterial/"
description: "SoMaterial – surface material definition node"
---

<p>SoMaterial – surface material definition node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoMaterial</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoMaterial.h&gt;</code></pre><p>Fields from class SoMaterial:</p><p>SoMFColor ambientColor SoMFColor diffuseColor SoMFColor specularColor SoMFColor emissiveColor SoMFFloat shininess SoMFFloat transparency</p><p>Methods from class SoMaterial:</p><pre><code>SoMaterial()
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
<p>This node defines the current surface material properties for all subsequent shapes. <b>SoMaterial</b> sets several components of the current material during traversal.</p>
<p>Multiple values can be specified for the <b>diffuseColor</b> and <b>transparency</b>. Different shapes interpret materials with multiple values differently. To bind materials to shapes, use an <b>SoMaterialBinding</b> node.</p> <h2>FIELDS</h2><p><b>SoMFColor	</b><b></b><b>ambientColor</b> <br/> <br/> Ambient color of the surface.</p>
<p> <br/> <br/> <b>SoMFColor	</b><b></b><b>diffuseColor</b> <br/> <br/> Diffuse color(s) of the surface.</p>
<p> <br/> <br/> <b>SoMFColor	</b><b></b><b>specularColor</b> <br/> <br/> Specular color of the surface.</p>
<p> <br/> <br/> <b>SoMFColor	</b><b></b><b>emissiveColor</b> <br/> <br/> Emissive color of the surface.</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>shininess</b> <br/> <br/> Shininess coefficient of the surface. Values can range from 0.0 for no shininess (a diffuse surface) to 1.0 for maximum shininess (a highly polished surface).</p>
<p> <br/> <br/> <b>SoMFFloat	</b><b></b><b>transparency</b> <br/> <br/> Transparency value(s) of the surface. Values can range from 0.0 for opaque surfaces to 1.0 for completely transparent surfaces. If the transparency type is <b>SoGLRenderAction::SCREEN_DOOR</b> then only the first transparency value will be used. With other transparency types, multiple transparencies will be used, if the <b>SoMaterial</b> node contains as many transparencies as diffuse colors. If there are not as many transparencies as diffuse colors, only the first transparency will be used.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoMaterial</b><b>()</b> <br/> <br/> Creates a material node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the ambient color, the diffuse color, the specular color, the emissive color, the shininess, and the transparency of the current material.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Material {</b>
ambientColor	0.2 0.2 0.2
diffuseColor	0.8 0.8 0.8
specularColor	0 0 0
emissiveColor	0 0 0
shininess	0.2
transparency	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoBaseColor, SoLightModel, SoMaterialBinding, SoPackedColor</b></p>
