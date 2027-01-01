---
title: "SoNurbsProfile(3)"
name: "sonurbsprofile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonurbsprofile/"
description: "SoNurbsProfile – NURBS profile curve"
---

<p>SoNurbsProfile – NURBS profile curve</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoProfile &gt; SoNurbsProfile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoNurbsProfile.h&gt;</code></pre><p>Fields from class SoNurbsProfile:</p><p>SoMFFloat knotVector</p><p>Fields from class SoProfile:</p><p>SoMFInt32 index SoSFEnum linkage</p><p>Methods from class SoNurbsProfile:</p><pre><code>SoNurbsProfile()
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
<p>This node specifies a NURBS curve that is used as a profile. The curve is defined in the same way as a standard <b>SoNurbsCurve</b>, except that the control points are constructed from the current set of profile coordinates, using the <b>index</b> field.</p> <h2>FIELDS</h2><p><b>SoMFFloat	</b><b></b><b>knotVector</b> <br/> <br/> The knot vector for the NURBS curve. It must be a list of non-decreasing floating point values.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoNurbsProfile</b><b>()</b> <br/> <br/> Creates a NURBS profile curve node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoRayPickAction</b> <br/> <br/> Adds a profile to the current traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>NurbsProfile {</b>
index	0
linkage	START_FIRST
knotVector	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoLinearProfile, SoNurbsCurve, SoProfileCoordinate2, SoProfileCoordinate3</b></p>
