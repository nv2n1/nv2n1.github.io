---
title: "SoLOD(3)"
name: "solod"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solod/"
description: "SoLOD – distance-based level-of-detail switching group node"
---

<p>SoLOD – distance-based level-of-detail switching group node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoLOD</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLOD.h&gt;</code></pre><p>Fields from class SoLOD:</p><p>SoMFFloat range SoSFVec3f center</p><p>Methods from class SoLOD:</p><pre><code>SoLOD()
static SoType getClassTypeId()</code></pre><p>Methods from class SoGroup:</p><pre><code>void addChild(SoNode *child)
void insertChild(SoNode *child, int newChildIndex)
SoNode * getChild(int index) const
int findChild(const SoNode *child) const
int getNumChildren() const
void removeChild(int index)
void removeChild(SoNode *child)
void removeAllChildren()
void replaceChild(int index, SoNode *newChild)
void replaceChild(SoNode *oldChild, SoNode *newChild)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>This group node is used to allow applications to switch between various representations of objects automatically. The children of this node typically represent the same object or objects at varying levels of detail, from highest detail to lowest. The distance from the world-space eye point to the transformed center of the LOD is computed, and one child is drawn, based on the values in the ranges field.</p>
<p>More precisely, if the distance from the world-space eyepoint to the transformed center is D and the ranges array contains LAST_RANGE+1 values (numbered 0...LAST_RANGE), then:</p>

<pre>
    if D &lt; ranges[0]                    : Child 0 is drawn
    else if ranges[i-1] &lt; D &lt; ranges[i] : Child i is drawn
    else if D &gt; ranges[LAST_RANGE]      : Child LAST_RANGE+1 is drawn
</pre>
<p>Thus, N ranges and N+1 children should be specified. If you specify too few children, the last child will be used for the extra ranges. If you specify too few ranges, the extra children will never be used.</p>
<p>It is often useful to define the lowest detail child to be an SoInfo node. This causes the object to completely disappear if it is far enough away from the eyepoint. Defining the highest detail child to be an SoInfo node can also be useful if you want the object to disappear if it gets too close to the eyepoint.</p> <h2>FIELDS</h2><p><b>SoMFFloat	</b><b></b><b>range</b> <br/> <br/> World-space distances to use as switching criteria.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>center</b> <br/> <br/> Object-space center of the model.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLOD</b><b>()</b> <br/> <br/> Creates a distance-based level-of-detail node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoRayPickAction, SoCallbackAction</b> <br/> <br/> Only the child with the appropriate level of detail is traversed.</p>
<p> <br/> <b>others</b> <br/> <br/> All implemented as for <b>SoGroup</b>.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LOD {</b>
center	0 0 0
range	[  ]
}</pre> <h2>SEE ALSO</h2>
<p><b>SoSwitch, SoGroup</b></p>
