---
title: "SoTranslation(3)"
name: "sotranslation"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotranslation/"
description: "SoTranslation – node representing a 3D translation"
---

<p>SoTranslation – node representing a 3D translation</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoTranslation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoTranslation.h&gt;</code></pre><p>Fields from class SoTranslation:</p><p>SoSFVec3f translation</p><p>Methods from class SoTranslation:</p><pre><code>SoTranslation()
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
<p>This node defines a translation by a 3D vector.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Translation vector.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTranslation</b><b>()</b> <br/> <br/> Creates a translation node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Accumulates translation into the current transformation.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns the matrix corresponding to the translation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Translation {</b>
translation	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoTransform</b></p>
