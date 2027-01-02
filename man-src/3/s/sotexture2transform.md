---
title: "SoTexture2Transform(3)"
name: "sotexture2transform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotexture2transform/"
description: "SoTexture2Transform – 2D texture transformation node"
---

<p>SoTexture2Transform – 2D texture transformation node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTexture2Transform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTexture2Transform.h&gt;</code></pre><p>Fields from class SoTexture2Transform:</p><p>SoSFVec2f translation SoSFFloat rotation SoSFVec2f scaleFactor SoSFVec2f center</p><p>Methods from class SoTexture2Transform:</p><pre><code>SoTexture2Transform()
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
<p>This node defines a 2D transformation applied to texture coordinates. This affects the way textures are applied to the surfaces of subsequent shapes. The transformation consists of (in order) a non-uniform scale about an arbitrary center point, a rotation about that same point, and a translation. (Note: while the transformations can be thought of as being applied in that order, the GL matrices are actually premultiplied in the opposite order. Therefore, the operations are listed in the reverse order throughout this reference page.) This allows a user to change the size and position of the textures on objects.</p> <h2>FIELDS</h2><p><b>SoSFVec2f	</b><b></b><b>translation</b> <br/> <br/> Translation in S and T.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>rotation</b> <br/> <br/> Counter-clockwise rotation of the coordinate space, in radians. This results in a clockwise rotation of the texture on the object.</p>
<p> <br/> <br/> <b>SoSFVec2f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scaling factors in S and T.</p>
<p> <br/> <br/> <b>SoSFVec2f	</b><b></b><b>center</b> <br/> <br/> Center point used for scaling and rotation.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTexture2Transform</b><b>()</b> <br/> <br/> Creates a texture transformation node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Concatenates transformation with the current texture transformation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Texture2Transform {</b>
translation	0 0
rotation	0
scaleFactor	1 1
center	0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTexture2, SoTextureCoordinate2, SoTextureCoordinateFunction</b></p>
