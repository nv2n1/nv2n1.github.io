---
title: "SoTexture2(3)"
name: "sotexture2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotexture2/"
description: "SoTexture2 – texture mapping node"
---

<p>SoTexture2 – texture mapping node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTexture2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTexture2.h&gt;</code></pre><p>enum Model { SoTexture2::MODULATE The texture color is multiplied by the surface color SoTexture2::DECAL The texture color replaces the surface color SoTexture2::BLEND Blends between the surface color and a specified blend color }</p><p>enum Wrap { SoTexture2::REPEAT Repeats texture outside 0-1 texture coordinate range SoTexture2::CLAMP Clamps texture coordinates to lie within 0-1 range }</p><p>Fields from class SoTexture2:</p><p>SoSFString filename SoSFImage image SoSFEnum wrapS SoSFEnum wrapT SoSFEnum model SoSFColor blendColor</p><p>Methods from class SoTexture2:</p><pre><code>SoTexture2()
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
<p>This property node defines a texture map and parameters for that map. This map is used to apply texture to subsequent shapes as they are rendered.</p>
<p>The texture can be read from the file specified by the <b>filename</b> field. Once the texture has been read, the <b>image</b> field contains the texture data. However, this field is marked so the image is not written out when the texture node is written to a file. To turn off texturing, set the <b>filename</b> field to an empty string (&quot;&quot;).</p>
<p>Textures can also be specified in memory by setting the <b>image</b> field to contain the texture data. Doing so resets the <b>filename</b> to the empty string.</p>
<p>If the texture image's width or height is not a power of 2, or the image's width or height is greater than the maximum supported by OpenGL, then the image will be automatically scaled up or down to the next power of 2 or the maximum texture size. For maximum speed, point-sampling is used to do the scale; if you want more accurate resampling, pre-filter images to a power of 2 smaller than the maximum texture size (use the OpenGL glGetIntegerv(GL_MAX_TEXTURE_SIZE...) call to determine maximum texture for a specific OpenGL implementation).</p>
<p>The quality of the texturing is affected by the <b>textureQuality</b> field of the <b>SoComplexity</b> node. The <b>textureQuality</b> field affects what kind of filtering is done to the texture when it must be minified or magnified. The mapping of a particular texture quality value to a particular OpenGL filtering technique is implementation dependent, and varies based on the texturing performance. If mipmap filtering is required, mipmaps are automatically created using the simple box filter.</p> <h2>FIELDS</h2><p><b>SoSFString	</b><b></b><b>filename</b> <br/> <br/> Names file from which to read texture image. Currently only SGI .rgb files are supported. If the filename is not an absolute path name, the list of directories maintained by <b>SoInput</b> is searched. If the texture is not found in any of those directories, then the file is searched for relative to the directory from which the <b>SoTexture2</b> node was read. For example, if an <b>SoTexture2</b> node with a filename of <b>&quot;../tofu.rgb&quot;</b> is read from <b>/usr/people/bob/models/food.iv</b>, then <b>/usr/people/bob/tofu.rgb</b> will be read (assuming <b>tofu.rgb</b> isn't found in the directories maintained by <b>SoInput</b>).</p>
<p> <br/> <br/> <b>SoSFImage	</b><b></b><b>image</b> <br/> <br/> Contains an in-memory representation of the texture map. It is either the contents of the file read from <b>filename</b>, an image read directly from an Inventor file, or an image set programmatically using the methods provided by <b>SoSFImage</b>.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>wrapS</b> <br/> <br/> <b>SoSFEnum	</b><b></b><b>wrapT</b> <br/> <br/> Indicates what to do when texture coordinates in the S (horizontal) or T (vertical) direction lie outside the range 0-1.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>model</b> <br/> <br/> Specifies how to map texture onto surface.</p>
<p> <br/> <br/> <b>SoSFColor	</b><b></b><b>blendColor</b> <br/> <br/> Color used for <b>BLEND</b> model.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTexture2</b><b>()</b> <br/> <br/> Creates a texture node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets current texture in state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Texture2 {</b>
filename	&quot;&quot;
image	0 0 0
wrapS	REPEAT
wrapT	REPEAT
model	MODULATE
blendColor	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoComplexity, SoMaterial, SoTexture2Transform, SoTextureCoordinate2, SoTextureCoordinateBinding, SoTextureCoordinateFunction</b></p>
