---
title: "SoShuttle(3)"
name: "soshuttle"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soshuttle/"
description: "SoShuttle – animated oscillating translation node"
---

<p>SoShuttle – animated oscillating translation node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoTranslation &gt; SoShuttle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoShuttle.h&gt;</code></pre><p>Fields from class SoShuttle:</p><p>SoSFVec3f translation0 SoSFVec3f translation1 SoSFFloat speed SoSFBool on</p><p>Fields from class SoTranslation:</p><p>SoSFVec3f translation</p><p>Methods from class SoShuttle:</p><pre><code>SoShuttle()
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
<p>The <b>SoShuttle</b> class is derived from <b>SoTranslation</b>, so it applies a translation to the current transformation. Using engines connected to the <b>realTime</b> global field, the translation value is animated over time between two fixed translations, achieving a shuttling effect. The period of the motion can be adjusted by changing the <b>speed</b> field. The current translation at any time is available in the <b>translation</b> field, inherited from <b>SoTranslation</b></p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>translation0</b> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation1</b> <br/> <br/> These define the two fixed translations that are interpolated to create the shuttling motion.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>speed</b> <br/> <br/> Defines the speed of the shuttle, in cycles per second.</p>
<p> <br/> <br/> <b>SoSFBool	</b><b></b><b>on</b> <br/> <br/> Allows applications to enable or disable the motion easily.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoShuttle</b><b>()</b> <br/> <br/> Creates a shuttle node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Concatenates interpolated translation value with the current transformation matrix.</p>
<p> <br/> <b>SoGetMatrixAction</b> <br/> <br/> Returns transformation matrix specified by the interpolated translation.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Shuttle {</b>
translation	0 0 0
translation0	0 0 0
translation1	0 0 0
speed	1
on	TRUE
}</pre> <h2>SEE ALSO</h2>
<p><b>SoPendulum, SoRotor</b></p>
