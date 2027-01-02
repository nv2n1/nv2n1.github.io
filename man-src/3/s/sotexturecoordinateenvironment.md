---
title: "SoTextureCoordinateEnvironment(3)"
name: "sotexturecoordinateenvironment"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotexturecoordinateenvironment/"
description: "SoTextureCoordinateEnvironment – node that specifies texture coordinates by projection from a environment"
---

<p>SoTextureCoordinateEnvironment – node that specifies texture coordinates by projection from a environment</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTextureCoordinateFunction &gt; SoTextureCoordinateEnvironment</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTextureCoordinateEnvironment.h&gt;</code></pre><p>Methods from class SoTextureCoordinateEnvironment:</p><pre><code>SoTextureCoordinateEnvironment()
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
<p>This node creates texture coordinates by projecting points on an object's surface to the interior of a surrounding sphere, along the reflection across the surface normal of the vector from the camera point to the surface. If the current texture image represents a spherical reflection map of the current surrounding environment, subsequent shapes will appear to reflect that environment.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTextureCoordinateEnvironment</b><b>()</b> <br/> <br/> Creates a texture function node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> Sets the current texture function in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TextureCoordinateEnvironment {</b>
<b>}</b></pre> <h2>SEE ALSO</h2>
<p><b>SoTexture2, SoTexture2Transform, SoTextureCoordinateDefault, SoTextureCoordinatePlane</b></p>
