---
title: "SoSeparator(3)"
name: "soseparator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soseparator/"
description: "SoSeparator – group node that saves and restores traversal state"
---

<p>SoSeparator – group node that saves and restores traversal state</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoSeparator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoSeparator.h&gt;</code></pre><p>enum CacheEnabled { SoSeparator::OFF Never build a cache SoSeparator::ON Always try to build a cache SoSeparator::AUTO Decide whether to cache based on some heuristic }</p><p>Fields from class SoSeparator:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Methods from class SoSeparator:</p><pre><code>SoSeparator()
SoSeparator(int nChildren)
static void setNumRenderCaches(int howMany)
static int getNumRenderCaches()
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
<p>This group node performs a push (save) of the traversal state before traversing its children and a pop (restore) after traversing them. This isolates the separator's children from the rest of the scene graph. A separator can include lights, cameras, coordinates, normals, bindings, and all other properties. Separators are relatively inexpensive, so they can be used freely within scenes.</p>
<p>The <b>SoSeparator</b> node provides caching of state during rendering and bounding box computation. This feature can be enabled by setting the <b>renderCaching</b> and <b>boundingBoxCaching</b> fields. By default, these are set to <b>AUTO</b>, which means that Inventor decides whether to build a cache based on internal heuristics.</p>
<p>Separators can also perform culling during rendering and picking. Culling skips over traversal of the separator's children if they are not going to be rendered or picked, based on the comparison of the separator's bounding box with the current view volume. Culling is controlled by the <b>renderCulling</b> and <b>pickCulling</b> fields. These are also set to <b>AUTO</b> by default; however, render culling can be expensive (and can interfere with render caching), so the <b>AUTO</b> heuristics leave it disabled unless specified otherwise.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>renderCaching</b> <br/> <br/> Whether to cache during rendering traversal.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>boundingBoxCaching</b> <br/> <br/> Whether to cache during bounding box traversal.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>renderCulling</b> <br/> <br/> Whether to cull during rendering traversal.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>pickCulling</b> <br/> <br/> Whether to cull during picking traversal.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSeparator</b><b>()</b> <br/> <br/> Creates a separator node with default settings.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoSeparator</b><b>(int nChildren)</b> <br/> <br/> Constructor that takes approximate number of children.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setNumRenderCaches</b><b>(int howMany)</b> <br/> <br/> By default, each separator node maintains 2 render caches. (This is to allow two different representations, such as filled and wire-frame, to both be cached.) The <b>setNumRenderCaches()</b> method sets the number of render caches each separator will have. Each render cache uses memory, so increasing this number may increase the memory requirements of the application. This method affects only separators that are created after it is called, not separators that were created before. Setting the number of caches to 0 turns off render caching globally from then on.</p>
<p> <br/> <br/> <b>static int	</b><b></b><b>getNumRenderCaches</b><b>()</b> <br/> <br/> Returns the current number of render caches.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction, SoRayPickAction, SoSearchAction</b> <br/> <br/> Saves the current traversal state, traverses all children, and restores the previous traversal state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Separator {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
}</pre> <h2>SEE ALSO</h2>
<p><b>SoSelection, SoTransformSeparator</b></p>
