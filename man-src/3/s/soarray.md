---
title: "SoArray(3)"
name: "soarray"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soarray/"
description: "SoArray – group node that creates a regular IxJxK array of copies of its children"
---

<p>SoArray – group node that creates a regular IxJxK array of copies of its children</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoArray</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoArray.h&gt;</code></pre><p>enum Origin { SoArray::FIRST First copy is rendered at the current local origin; all other copies are distributed relative to it SoArray::CENTER Copies are distributed relative to the center of the array SoArray::LAST Last copy is rendered at the current local origin; all other copies are distributed relative to it }</p><p>Fields from class SoArray:</p><p>SoSFShort numElements1 SoSFShort numElements2 SoSFShort numElements3 SoSFVec3f separation1 SoSFVec3f separation2 SoSFVec3f separation3 SoSFEnum origin</p><p>Methods from class SoArray:</p><pre><code>SoArray()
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
<p>This group node traverses its children, in order, several times, creating a regular 3D array of copies of them. The number of copies in each of the three directions is specified by fields, as are the vectors used to separate the copies in each of the three dimensions.</p>
<p>For example, an <b>SoArray</b> node can be used to create a 2x3x4 array of copies of its children, where the separation vectors between adjacent copies in the three array dimensions are (1,2,3), (-4,-5,-6), and (7,8,9), respectively. The base point of the array can be set to one of several values, as described in the <b>origin</b> field.</p>
<p>Copies are traversed so that the first dimension cycles most quickly, followed by the second, and then the third. This order is important because <b>SoArray</b> sets the current switch value to N before traversing the children for the Nth time (for use with inherited switch values - see <b>SoSwitch</b>).</p> <h2>FIELDS</h2><p><b>SoSFShort	</b><b></b><b>numElements1</b> <br/> <br/> <b>SoSFShort	</b><b></b><b>numElements2</b> <br/> <br/> <b>SoSFShort	</b><b></b><b>numElements3</b> <br/> <br/> Number of elements in each of the three array dimensions.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>separation1</b> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>separation2</b> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>separation3</b> <br/> <br/> Separation vector in each of the three array dimensions.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>origin</b> <br/> <br/> Defines the base point from which copies are distributed.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoArray</b><b>()</b> <br/> <br/> Creates an array node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoRayPickAction</b> <br/> <br/> Traverses all children for each array element, saving and restoring state before and after each traversal.</p>
<p> <br/> <b>SoSearchAction</b> <br/> <br/> Traverses all children once, setting the inherited switch value to <b>SO_SWITCH_ALL</b> first.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Array {</b>
numElements1	1
numElements2	1
numElements3	1
separation1	1 0 0
separation2	0 1 0
separation3	0 0 1
origin	FIRST
}</pre> <h2>SEE ALSO</h2>
<p><b>SoMultipleCopy, SoSwitch</b></p>
