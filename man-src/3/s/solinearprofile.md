---
title: "SoLinearProfile(3)"
name: "solinearprofile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solinearprofile/"
description: "SoLinearProfile – Piecewise-linear profile curve"
---

<p>SoLinearProfile – Piecewise-linear profile curve</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoProfile &gt; SoLinearProfile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLinearProfile.h&gt;</code></pre><p>Fields from class SoProfile:</p><p>SoMFInt32 index SoSFEnum linkage</p><p>Methods from class SoLinearProfile:</p><pre><code>SoLinearProfile()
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
<p>This node specifies a piecewise-linear curve that is used as a profile for either a trimming patch of a Nurbs surface or for the bevel of <b>SoText3</b>. The <b>index</b> field indexes into the current profile coordinates (specified in an <b>SoProfileCoordinate2</b> or <b>SoProfileCoordinate3</b> node). If the last value of the <b>index</b> field is <b>SO_LINEAR_PROFILE_USE_REST_OF_VERTICES</b> (-1), all remaining coordinates in the current coordinates will be used, starting with the coordinate after the previous index (all coordinates will be used if <b>SO_LINEAR_PROFILE_USE_REST_OF_VERTICES</b> is the only value in the <b>index</b> field). For example, if <b>index</b> contains the values <b>[2,0,-1]</b> and there are 4 profile coordinates (0-3), it is as if the <b>index</b> field contains <b>[2,0,1,2,3]</b>.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoLinearProfile</b><b>()</b> <br/> <br/> Creates a linear profile node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoRayPickAction, SoCallbackAction</b> <br/> <br/> Adds a profile to the current state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LinearProfile {</b>
index	0
linkage	START_FIRST
}</pre> <h2>SEE ALSO</h2>
<p><b>SoNurbsProfile, SoProfileCoordinate2, SoProfileCoordinate3</b></p>
