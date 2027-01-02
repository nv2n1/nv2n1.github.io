---
title: "SoTransform(3)"
name: "sotransform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransform/"
description: "SoTransform – general 3D geometric transformation node"
---

<p>SoTransform – general 3D geometric transformation node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoTransform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTransform.h&gt;</code></pre><p>Fields from class SoTransform:</p><p>SoSFVec3f translation SoSFRotation rotation SoSFVec3f scaleFactor SoSFRotation scaleOrientation SoSFVec3f center</p><p>Methods from class SoTransform:</p><pre><code>SoTransform()
void pointAt(const SbVec3f &amp;fromPoint, const SbVec3f &amp;toPoint)
void getScaleSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void getRotationSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void getTranslationSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void multLeft(const SbMatrix &amp;mat)
void multRight(const SbMatrix &amp;mat)
void combineLeft(SoTransformation *nodeOnRight)
void combineRight(SoTransformation *nodeOnLeft)
void setMatrix(const SbMatrix &amp;mat)
void recenter(const SbVec3f &amp;newCenter)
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
<p>This node defines a geometric 3D transformation consisting of (in order) a (possibly) non-uniform scale about an arbitrary point, a rotation about an arbitrary point and axis, and a translation. (While the transformations can be thought of as being applied in that order, matrices are actually premultiplied in the opposite order. Therefore, the operations are listed in the reverse order throughout this reference page.)</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Translation vector.</p>
<p> <br/> <br/> <b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Rotation specification.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale factors.</p>
<p> <br/> <br/> <b>SoSFRotation	</b><b></b><b>scaleOrientation</b> <br/> <br/> Rotational orientation for scale.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>center</b> <br/> <br/> Origin for scale and rotation.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransform</b><b>()</b> <br/> <br/> Creates a transformation node with default settings.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>pointAt</b><b>(const SbVec3f &amp;fromPoint, const SbVec3f &amp;toPoint)</b> <br/> <br/> Sets the node to translate the origin to the <b>fromPoint</b> and rotate the negative z-axis (0,0,-1) to lie on the vector from <b>fromPoint</b> to <b>toPoint</b>. This always tries to keep the &quot;up&quot; direction the positive y-axis, unless that is impossible. All current field values in the node are replaced.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>getScaleSpaceMatrix</b><b>(SbMatrix &amp;mat, SbMatrix &amp;inv) const</b> <br/> <br/> <b>void	</b><b></b><b>getRotationSpaceMatrix</b><b>(SbMatrix &amp;mat, SbMatrix &amp;inv) const</b> <br/> <br/> <b>void	</b><b></b><b>getTranslationSpaceMatrix</b><b>(SbMatrix &amp;mat, SbMatrix &amp;inv) const</b> <br/> <br/> These return composite matrices that transform from object space to each of the spaces after the scale, rotation, or translation.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>multLeft</b><b>(const SbMatrix &amp;mat)</b> <br/> <br/> <b>void	</b><b></b><b>multRight</b><b>(const SbMatrix &amp;mat)</b> <br/> <br/> These are convenience functions that combine the effects of a matrix transformation into the current transformation stored in this node. The first method premultiplies the transformation and the second postmultiplies it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>combineLeft</b><b>(SoTransformation *nodeOnRight)</b> <br/> <br/> <b>void	</b><b></b><b>combineRight</b><b>(SoTransformation *nodeOnLeft)</b> <br/> <br/> These are convenience functions that combine the effects of another transformation node into the current transformation stored in this node. The first method premultiplies the transformation and the second postmultiplies it.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setMatrix</b><b>(const SbMatrix &amp;mat)</b> <br/> <br/> Sets the fields in the node to implement the transformation represented by the given matrix. Note that invalid matrices (such as singular ones) have undefined results.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>recenter</b><b>(const SbVec3f &amp;newCenter)</b> <br/> <br/> Changes the center of the transformation to the given point without affecting the overall effect of the transformation.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates transformation into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the total transformation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Transform {</b>
translation	0 0 0
rotation	0 0 1  0
scaleFactor	1 1 1
scaleOrientation	0 0 1  0
center	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoMatrixTransform, SoResetTransform, SoRotation, SoRotationXYZ, SoScale, SoTransformManip, SoTransformSeparator, SoTranslation</b></p>
