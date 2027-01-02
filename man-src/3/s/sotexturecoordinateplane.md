---
title: "SoTextureCoordinatePlane(3)"
name: "sotexturecoordinateplane"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotexturecoordinateplane/"
description: "SoTextureCoordinatePlane – node that specifies texture coordinates by projection from a plane"
---

<p>SoTextureCoordinatePlane – node that specifies texture coordinates by projection from a plane</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTextureCoordinateFunction &gt; SoTextureCoordinatePlane</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTextureCoordinatePlane.h&gt;</code></pre><p>Fields from class SoTextureCoordinatePlane:</p><p>SoSFVec3f directionS SoSFVec3f directionT</p><p>Methods from class SoTextureCoordinatePlane:</p><pre><code>SoTextureCoordinatePlane()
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
<p>This node creates texture coordinates for points on an object's surface by projecting them onto a plane. The <b>directionS</b> and <b>directionT</b> fields define the plane. The S coordinate is computed as the distance from the object-space origin along the vector specified in the <b>directionS</b> field. The T coordinate is computed similarly, using the <b>directionT</b> field.</p>
<p>The length of the direction vector is also taken into account. For example, assume <b>directionS</b> is (0.5, 0, 0) and <b>directionT</b> is (0, 1, 0). The square defined by the (x, y, z) vertices:</p>
<pre>(-1, -1, 0) (1, -1, 0) (1, 1, 0) (-1, 1, 0) 
</pre><p><br/>
will be assigned the (s, t) texture coordinates:</p><pre>(-2, -1) (2, -1) (2, 1) (-2, 1)
</pre> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>directionS</b> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>directionT</b> <br/> <br/> Directions of projection for S and T coordinates.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTextureCoordinatePlane</b><b>()</b> <br/> <br/> Creates a texture function node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> Sets the current texture function in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TextureCoordinatePlane {</b>
directionS	1 0 0
directionT	0 1 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTexture2, SoTexture2Transform, SoTextureCoordinateDefault, SoTextureCoordinateEnvironment</b></p>
