---
title: "SoProfile(3)"
name: "soprofile"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soprofile/"
description: "SoProfile – abstract base class for all profile nodes"
---

<p>SoProfile – abstract base class for all profile nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoProfile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoProfile.h&gt;</code></pre><p>enum Profile { SoProfile::START_FIRST Start a new profile and remove any existing profiles from the current list SoProfile::START_NEW Start a new profile and add it to the current list SoProfile::ADD_TO_CURRENT Add to end of the last profile in the current list }</p><p>Fields from class SoProfile:</p><p>SoMFInt32 index SoSFEnum linkage</p><p>Methods from class SoProfile:</p><pre><code>static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This node is the abstract base class for all profile nodes, which define 2D curves. A profile is not itself geometry, but is used to change or delimit the geometry of something else. For an <b>SoText3</b> node, the profile determines the cross-section of the side of each text character. For an <b>SoNurbsSurface</b> node, the profile is used to specify trim curves for the surface.</p>
<p>The current profile state can consist of one or more profiles, each of which can be made up of one or more instances of <b>SoProfile</b> subclass nodes. Each profile node specifies (in the <b>index</b> field) a set of indices that refer to the current set of profile coordinates, specified using either an <b>SoProfileCoordinate2</b> or an <b>SoProfileCoordinate3</b> node. No profile curve should intersect itself or another profile curve.</p>
<p>Profiles are part of the state, just like all other properties. The state contains a current list of profiles. Depending on the <b>linkage</b> field, a profile can clear the list and begin a new profile, begin a new profile at the end of those already in the list, or append to the last profile in the current list. Note that when appending profile B to the end of profile A, B must begin at the same 2D point at which A ends.</p> <h2>FIELDS</h2><p><b>SoMFInt32	</b><b></b><b>index</b> <br/> <br/> Indices into profile coordinates.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>linkage</b> <br/> <br/> Specifies connectivity of profile curve with respect to profiles in current list in state.</p>
 <h2>METHODS</h2><p><b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Adds profile to current traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoLinearProfile, SoNurbsProfile, SoNurbsSurface, SoProfileCoordinate2, SoProfileCoordinate3, SoText3</b></p>
