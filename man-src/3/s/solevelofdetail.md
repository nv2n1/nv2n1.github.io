---
title: "SoLevelOfDetail(3)"
name: "solevelofdetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solevelofdetail/"
description: "SoLevelOfDetail – level-of-detail switching group node"
---

<p>SoLevelOfDetail – level-of-detail switching group node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoLevelOfDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoLevelOfDetail.h&gt;</code></pre><p>Fields from class SoLevelOfDetail:</p><p>SoMFFloat screenArea</p><p>Methods from class SoLevelOfDetail:</p><pre><code>SoLevelOfDetail()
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
<p>The children of this node typically represent the same object or objects at varying levels of detail, from highest detail to lowest. The size of the objects when projected into the viewport is used to determine which version to use (i.e., which child to traverse).</p>
<p>The size is computed as the area of the screen rectangle enclosing the projection of the 3D bounding box that encloses all of the children. When rendering, this size is compared to the values in the <b>screenArea</b> field. If the size is greater than the first value, child 0 is traversed. If it is smaller than the first, but greater than the second, child 1 is traversed, and so on. If there are fewer children than are required by this rule, the last child is traversed. The <b>screenArea</b> field contains just 0 by default, so the first child is always traversed.</p>
<p>The size calculation takes the current complexity into account. If the complexity is 0 or is of type <b>BOUNDING_BOX</b>, the last child is always traversed. If the complexity is less than .5, the computed size is scaled down appropriately to use (possibly) a less detailed representation. If the complexity is greater than .5, the size is scaled up. At complexity 1, the first child is always used.</p>
<p>Note that the <b>SoLOD</b> node is similar to <b>SoLevelOfDetail</b>, except the switching between levels in the <b>SoLOD</b> node is based on distance from the camera, which is faster than using screen area.</p> <h2>FIELDS</h2><p><b>SoMFFloat	</b><b></b><b>screenArea</b> <br/> <br/> Areas to use for comparison</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLevelOfDetail</b><b>()</b> <br/> <br/> Creates a level-of-detail node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoRayPickAction, SoCallbackAction</b> <br/> <br/> Only the child with the appropriate level of detail is traversed.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> The box that encloses all children is computed. (This is the box that is needed to compute the projected size.)</p>
<p> <br/> <b>others</b> <br/> <br/> All implemented as for <b>SoGroup</b>.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LevelOfDetail {</b>
screenArea	0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoLOD, SoComplexity, SoSwitch, SoGroup</b></p>
