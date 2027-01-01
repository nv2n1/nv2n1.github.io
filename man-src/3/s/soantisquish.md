---
title: "SoAntiSquish(3)"
name: "soantisquish"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soantisquish/"
description: "SoAntiSquish – transformation node that undoes non-uniform 3D scales"
---

<p>SoAntiSquish – transformation node that undoes non-uniform 3D scales</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoAntiSquish</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoAntiSquish.h&gt;</code></pre><p>enum Sizing { SoAntiSquish::X fits the other two axes to match the X axis, whose size is unchanged SoAntiSquish::Y fits the other two axes to match the Y axis, whose size is unchanged SoAntiSquish::Z fits the other two axes to match the Z axis, whose size is unchanged SoAntiSquish::AVERAGE_DIMENSION uses average of 3 scales in the matrix SoAntiSquish::BIGGEST_DIMENSION uses biggest of 3 scales in the matrix SoAntiSquish::SMALLEST_DIMENSION uses smallest of 3 scales in the matrix SoAntiSquish::LONGEST_DIAGONAL accounts for shearing; transforms a cube by the matrix and then uses length of longest diagonal }</p><p>Fields from class SoAntiSquish:</p><p>SoSFEnum sizing SoSFBool recalcAlways</p><p>Methods from class SoAntiSquish:</p><pre><code>SoAntiSquish()
static SoType getClassTypeId()
void recalc()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node removes nonuniform 3D scaling from the current transformation matrix when traversed by an action. It is used by draggers such as the <b>SoTrackballDragger</b> that need to stay uniformly scaled no matter where they are located in the scene graph.</p>
<p>The magnitude of the new scale is determined by the current transformation matrix and the <b>sizing</b> field. This node does not change the translation or rotation in the matrix.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>sizing</b> <br/> <br/> Determines which of the algorithms enumerated by the type <b>Sizing</b> will be used to select the new scale when the x,y, and z scales are not equal.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>recalcAlways</b> <br/> <br/> If recalcAlways is <b>TRUE</b>, this node calculates its unsquishing matrix every time it is traversed. If <b>FALSE</b>, then this only occurs during the first traversal folllowing a call to recalc().</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoAntiSquish</b><b>()</b> <br/> <br/> Creates an anti-squish node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>recalc</b><b>()</b> <br/> <br/> Sets a flag so that the next time the node is traversed, it will recalculate its unsquishing matrix.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoRayPickAction</b> <br/> <br/> Appends the current transformation with a new matrix to create an unsquished result.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>AntiSquish {</b>
sizing	AVERAGE_DIMENSION
recalcAlways	TRUE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCenterballDragger, SoJackDragger, SoTrackballDragger, SoTransformerDragger, SoTransformation, SoTransformBoxDragger</b></p>
