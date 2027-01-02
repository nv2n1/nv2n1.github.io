---
title: "SoTransformBoxManip(3)"
name: "sotransformboxmanip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransformboxmanip/"
description: "SoTransformBoxManip – transform node with 3D interface for changing scaling, rotation, and translation"
---

<p>SoTransformBoxManip – transform node with 3D interface for changing scaling, rotation, and translation</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoTransform &gt; SoTransformManip &gt; SoTransformBoxManip</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/manips/SoTransformBoxManip.h&gt;</code></pre><p>Fields from class SoTransform:</p><p>SoSFVec3f translation SoSFRotation rotation SoSFVec3f scaleFactor SoSFRotation scaleOrientation SoSFVec3f center</p><p>Methods from class SoTransformBoxManip:</p><pre><code>SoTransformBoxManip()
static SoType getClassTypeId()</code></pre><p>Methods from class SoTransformManip:</p><p>SoDragger * getDragger() SbBool replaceNode(SoPath *p ) SbBool replaceManip(SoPath *p, SoTransform *newOne ) const</p><p>Methods from class SoTransform:</p><pre><code>void pointAt(const SbVec3f &amp;fromPoint, const SbVec3f &amp;toPoint)
void getScaleSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void getRotationSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void getTranslationSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void multLeft(const SbMatrix &amp;mat)
void multRight(const SbMatrix &amp;mat)
void combineLeft(SoTransformation *nodeOnRight)
void combineRight(SoTransformation *nodeOnLeft)
void setMatrix(const SbMatrix &amp;mat)
void recenter(const SbVec3f &amp;newCenter)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p><b>SoTransformBoxManip</b> is derived from <b>SoTransform</b> (by way of <b>SoTransformManip</b>). When its fields change, nodes following it in the scene graph rotate, scale, and/or translate.</p>
<p>As a subclass of <b>SoTransformManip</b>, this manipulator also has a 3D interface to edit some of its fields. In this case, the interface edits the <b>scaleFactor</b>, <b>rotation</b> and <b>translation</b> fields.</p>
<p>A manipulator differs from a dragger. When you move a dragger, no other nodes are affected. When you move an <b>SoTransformManip</b>, other nodes move along with it. (See the reference page for <b>SoTransformManip</b>).</p>
<p>The interface for an <b>SoTransformBoxManip</b> is exactly the same as that of the <b>SoTransformBoxDragger</b>. To find out more about the interface, see the reference page for <b>SoTransformBoxDragger</b>. To find out how the manipulator uses a dragger to provide its interface, see the reference page for <b>SoTransformManip</b>.</p>
<p>On screen, this manipulator will surround the objects influenced by its motion. This is because it turns on the <i>surroundScale</i> part of the dragger (See the reference page for <b>SoSurroundScale</b>)</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransformBoxManip</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TransformBoxManip {</b>
translation	0 0 0
rotation	0 0 1  0
scaleFactor	1 1 1
scaleOrientation	0 0 1  0
center	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCenterballManip, SoHandleBoxManip, SoJackManip, SoTabBoxManip, SoTrackballManip, SoTransform, SoTransformBoxDragger, SoTransformerManip, SoTransformManip</b></p>
