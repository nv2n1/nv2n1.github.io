---
title: "SoPackedColor(3)"
name: "sopackedcolor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopackedcolor/"
description: "SoPackedColor – node that defines base colors using packed representation"
---

<p>SoPackedColor – node that defines base colors using packed representation</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoPackedColor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoPackedColor.h&gt;</code></pre><p>Fields from class SoPackedColor:</p><p>SoMFUInt32 orderedRGBA</p><p>Methods from class SoPackedColor:</p><pre><code>SoPackedColor()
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
<p><b>SoPackedColor</b> is similar to <b>SoBaseColor</b> in that it sets the diffuse color component of the current material. However, it also changes the transparency component. The color and transparency information is packed into unsigned 32-bit integers: <b>0xrrggbbaa</b>, where <b>aa</b> represents the alpha (<b>0x00</b> = fully transparent, <b>0xff</b> = opaque), and <b>rr</b>, <b>gg</b>, and <b>bb</b> represent the red, blue, and green components of the color, respectively. Note that the order (r,g,b,a) of these components is reversed from the ordering in releases of Inventor prior to 2.1.</p>
<p>If the transparency type is <b>SoGLRenderAction::SCREEN_DOOR</b>, only the first transparency value will be used. With other transparency types, multiple transparencies will be used.</p>
<p><b>SoPackedColor</b> uses less memory than <b>SoBaseColor</b> or <b>SoMaterial</b> to store multiple color and transparency values. It can be used in cases where space is critical.</p> <h2>FIELDS</h2><p><b>SoMFUInt32	</b><b></b><b>orderedRGBA</b> <br/> <br/> Defines the packed colors.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPackedColor</b><b>()</b> <br/> <br/> Creates a packed color node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction</b> <br/> <br/> Sets the current base (diffuse) color(s) in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>PackedColor {</b>
orderedRGBA	0xccccccff
}</pre> <h2>SEE ALSO</h2>
<p><b>SoBaseColor, SoMaterial</b></p>
