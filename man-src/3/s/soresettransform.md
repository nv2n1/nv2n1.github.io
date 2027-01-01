---
title: "SoResetTransform(3)"
name: "soresettransform"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soresettransform/"
description: "SoResetTransform – node that resets the current transformation to identity"
---

<p>SoResetTransform – node that resets the current transformation to identity</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoResetTransform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoResetTransform.h&gt;</code></pre><p>enum ResetType { SoResetTransform::TRANSFORM Reset the current transformation to identity SoResetTransform::BBOX Reset the bounding box to empty }</p><p>Fields from class SoResetTransform:</p><p>SoSFBitMask whatToReset</p><p>Methods from class SoResetTransform:</p><pre><code>SoResetTransform()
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
<p>This node resets the current transformation to identity. It can be used to apply an absolute world space transformation afterwards, such as translating to a specific point from within a hierarchy. An <b>SoResetTransform</b> node should probably be used under an <b>SoSeparator</b> or <b>SoTransformSeparator</b> so it won't change transformations for the rest of the scene graph. An <b>SoResetTransform</b> node can also be used to reset the current bounding box to empty during traversal of an <b>SoGetBoundingBoxAction</b>, if the <b>whatToReset</b> field has the <b>BBOX</b> bit set.</p> <h2>FIELDS</h2><p><b>SoSFBitMask	</b><b></b><b>whatToReset</b> <br/> <br/> Specifies which items to reset when the node is traversed.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoResetTransform</b><b>()</b> <br/> <br/> Creates a reset transformation node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> If specified, resets current transformation matrix to identity.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> If specified, resets current transformation matrix to identity and current computed bounding box to be empty.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns identity matrix.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ResetTransform {</b>
whatToReset	TRANSFORM
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTransform</b></p>
