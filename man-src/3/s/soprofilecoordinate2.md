---
title: "SoProfileCoordinate2(3)"
name: "soprofilecoordinate2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soprofilecoordinate2/"
description: "SoProfileCoordinate2 – profile coordinate node"
---

<p>SoProfileCoordinate2 – profile coordinate node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoProfileCoordinate2</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoProfileCoordinate2.h&gt;</code></pre><p>Fields from class SoProfileCoordinate2:</p><p>SoMFVec2f point</p><p>Methods from class SoProfileCoordinate2:</p><pre><code>SoProfileCoordinate2()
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
<p>This node defines a set of 2D coordinates to be used by subsequent <b>SoProfile</b> nodes. This node does not produce a visible result during rendering; it simply replaces the current profile coordinates in the traversal state for subsequent nodes to use.</p> <h2>FIELDS</h2><p><b>SoMFVec2f	</b><b></b><b>point</b> <br/> <br/> 2D profile coordinate points.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoProfileCoordinate2</b><b>()</b> <br/> <br/> Creates a profile coordinate node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Sets profile coordinates in current traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ProfileCoordinate2 {</b>
point	0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoProfile, SoProfileCoordinate3</b></p>
