---
title: "SoSelection(3)"
name: "soselection"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soselection/"
description: "SoSelection – manages a list of selected objects"
---

<p>SoSelection – manages a list of selected objects</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoGroup &gt; SoSeparator &gt; SoSelection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoSelection.h&gt;
typedef void SoSelectionPathCB(void *userData, SoPath *path)
typedef void SoSelectionClassCB(void *userData, SoSelection *sel)
typedef SoPath * SoSelectionPickCB(void *userData, const SoPickedPoint *pick)</code></pre><p>enum Policy { SoSelection::SINGLE Left mouse pick on object clears selection, then selects object. Left mouse pick on nothing clears selection. Only one object may be selected at a time. SoSelection::TOGGLE Left mouse pick on object toggles its selection status. Left mouse pick on nothing does nothing. Multiple objects may be selected. SoSelection::SHIFT When shift key is down, selection policy is TOGGLE. When shift key is up, selection policy is SINGLE. Multiple objects may be selected. }</p><p>Fields from class SoSelection:</p><p>SoSFEnum policy</p><p>Fields from class SoSeparator:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Methods from class SoSelection:</p><p>SoSelection() SoSelection(int nChildren) static SoType getClassTypeId() void select(const SoPath *path) void select(SoNode *node) void deselect(const SoPath *path) void deselect(int which) void deselect(SoNode *node) void toggle(const SoPath *path) void toggle(SoNode *node) SbBool isSelected(const SoPath *path) const SbBool isSelected(SoNode *node) const void deselectAll() int getNumSelected() const const SoPathList * getList() const SoPath * getPath(int index) const SoPath * operator [](int i) const void addSelectionCallback(SoSelectionPathCB *f, void *userData = NULL) void removeSelectionCallback(SoSelectionPathCB *f, void *userData = NULL) void addDeselectionCallback(SoSelectionPathCB *f, void *userData = NULL) void removeDeselectionCallback(SoSelectionPathCB *f, void *userData = NULL) void addStartCallback(SoSelectionClassCB *f, void *userData = NULL) void removeStartCallback(SoSelectionClassCB *f, void *userData = NULL) void addFinishCallback(SoSelectionClassCB *f, void *userData = NULL) void removeFinishCallback(SoSelectionClassCB *f, void *userData = NULL) void setPickFilterCallback(SoSelectionPickCB *f, void *userData = NULL, SbBool callOnlyIfSelectable = TRUE) void setPickMatching(SbBool pickTwice) SbBool getPickMatching() const</p><p>Methods from class SoSeparator:</p><pre><code>static void setNumRenderCaches(int howMany)
static int getNumRenderCaches()</code></pre><p>Methods from class SoGroup:</p><pre><code>void addChild(SoNode *child)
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
<p><b>SoSelection</b> defines a node which can be inserted into a scene graph and will generate and manage a selection list from picks on any node in the subgraph below it. Nodes are selected based on a current selection policy. Callback functions report back to the application when a path has been selected or deselected. The selection list can also be managed programmatically.</p>
<p>When handling events, <b>SoSelection</b> makes sure that the mouse release event was over the same object as the mouse press event before changing the list of selected objects. This allows users to mouse down on an object, change their mind and move the cursor off the object, then release the mouse button without altering the selection.</p>
<p>The selection can be highlighted automatically through the <b>SoXtRenderArea</b>, or the application can provide custom highlights. Please see the chapter &quot;Creating a Selection Highlight Style&quot; in the <i>Inventor Toolmaker</i>.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>policy</b> <br/> <br/> Selection policy that is followed in response to user interaction. This can be set to <b>SoSelection::SINGLE</b>, <b>SoSelection::TOGGLE</b>, or <b>SoSelection::SHIFT</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSelection</b><b>()</b> <br/> <br/> Creates a selection node with the default settings.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoSelection</b><b>(int nChildren)</b> <br/> <br/> Constructor that specifies the approximate number of children.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Return the type id for the <b>SoSelection</b> class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>select</b><b>(const SoPath *path)</b> <br/> <br/> Select the passed path by adding it to the selection list. The selection node must lie in the path. The path is copied and truncated such that the selection node is the head of the path. If the selection node does not lie in the path, the selection list remains unchanged. This method ignores the current selection policy.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>select</b><b>(SoNode *node)</b> <br/> <br/> Select the passed node by creating a path to it, and adding the path to the selection list by calling <b>select(path)</b>. If there is more than one instance of <b>node</b> beneath the selection node, the created path will be the first instance found.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>deselect</b><b>(const SoPath *path)</b> <br/> <br/> Deselect the passed path by removing it from the selection list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>deselect</b><b>(int which)</b> <br/> <br/> Deselect a path by removing it from the selection list. The argument <b>which</b> specifies which path in the list to be removed.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>deselect</b><b>(SoNode *node)</b> <br/> <br/> Deselect the passed node by creating a path to it, and removing the node from the selection list by calling <b>deselect(path)</b>. If there is more than one instance of <b>node</b> beneath the selection node, the created path will be the first instance found.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>toggle</b><b>(const SoPath *path)</b> <br/> <br/> Toggle the selection status of the passed path — if the path is in the selection list, it is removed; if not in the list, it is added.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>toggle</b><b>(SoNode *node)</b> <br/> <br/> Toggle the selection status of the passed node by creating a path to it, then calling <b>toggle(path)</b>. If there is more than one instance of <b>node</b> beneath the selection node, the created path will be the first instance found.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isSelected</b><b>(const SoPath *path) const</b> <br/> <br/> Returns <i>TRUE</i> if the passed path is selected, that is, if it is in the selection list.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isSelected</b><b>(SoNode *node) const</b> <br/> <br/> Returns <i>TRUE</i> if the passed node is selected by creating a path to it, then calling <b>isSelected()</b>. If there is more than one instance of <b>node</b> beneath the selection node, the created path will be the first instance found.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>deselectAll</b><b>()</b> <br/> <br/> Deselect all paths in the selection list, that is, clear the list.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getNumSelected</b><b>() const</b> <br/> <br/> Return the number of paths in the selection list.</p>
<p> <br/> <br/> <b>const SoPathList *	</b><b></b><b>getList</b><b>() const</b> <br/> <br/> Return the list of selected paths.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>getPath</b><b>(int index) const</b> <br/> <br/> <b>SoPath *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Return the <b>i</b>th path in the selection list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addSelectionCallback</b><b>(SoSelectionPathCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeSelectionCallback</b><b>(SoSelectionPathCB *f, void *userData = NULL)</b> <br/> <br/> The selection callbacks are invoked every time an object is selected, whether it be from user interaction or from method call. The callbacks are invoked after the object has been added to the selection list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addDeselectionCallback</b><b>(SoSelectionPathCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeDeselectionCallback</b><b>(SoSelectionPathCB *f, void *userData = NULL)</b> <br/> <br/> The deselection callbacks are invoked every time an object is deselected, whether it be from user interaction or from method call. This is invoked after the object has been removed from the selection list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addStartCallback</b><b>(SoSelectionClassCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeStartCallback</b><b>(SoSelectionClassCB *f, void *userData = NULL)</b> <br/> <br/> The start callbacks are invoked when the user has initiated an interactive change to the selection list (by picking objects). This will be followed by invocations of the select and/or deselect callbacks, finally followed by each finish callback. A start callback can be used, for instance, to save the current selection for later restoration (e.g. undo/redo). The start callbacks are not called when the selection list is changed programmatically.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addFinishCallback</b><b>(SoSelectionClassCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeFinishCallback</b><b>(SoSelectionClassCB *f, void *userData = NULL)</b> <br/> <br/> The finish callbacks are invoked when the user has finished interactively changing the selection list (by picking objects). This was preceded by an invocation of each start callback, and invocations of the select and/or deselect callbacks. The finish callbacks are not called when the selection list is changed programmatically.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPickFilterCallback</b><b>(SoSelectionPickCB *f, void *userData = NULL, SbBool callOnlyIfSelectable = TRUE)</b> <br/> <br/> The pick filter callback is invoked when a pick has occurred and the selection node is about to change the selection list. The callback function returns the path that the selection node should use when selecting and deselecting. If no pick callback is registered (the default), the selection node will use the path returned by <b>SoPickedPoint::getPath()</b> on the picked point associated with the event being processed. The returned path should not be ref'd - selection will <b>ref()</b> and <b>unref()</b> it. (See <b>SoPath::unrefNoDelete()</b>.)</p>
<p>Note that a picked object may or may not be a child of the selection node. A selection node will only select paths that pass through it. Possible return values from the callback:</p>
<p>[a] NULL — selection behaves as if nothing was picked (i.e. for SINGLE and SHIFT policies, this clears the selection list). Handle event action traversal halts.</p>
<p>[b] Path — this path will be selected/deselected according to the selection policy (it must lie under the selection node). Handle event action traversal halts.</p>
<p>[c] Path containing <i>only</i> the selection node — apply the selection policy as if nothing was picked. Handle event action traversal continues.</p>
<p>[d] Path not passing through the selection node — selection ignores this pick event and no change is made to the selection list. Handle event action traversal continues.</p>
<p>A simple way to tell selection to ignore the pick is to return an <b>SoPath</b> with no nodes in it. (i.e. <b>return new SoPath;</b>) Selection will always ref the path returned by the callback, make a copy of the path, then unref the path.</p>
<p>The <b>callOnlyIfSelectable</b> argument, when set to TRUE, means the pick callback function will only be invoked on picks which pass through the selection node. When FALSE, all picks will be passed to the callback whether they pass through the selection or not.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPickMatching</b><b>(SbBool pickTwice)</b> <br/> <br/> <b>SbBool	</b><b></b><b>getPickMatching</b><b>() const</b> <br/> <br/> <b>SoSelection</b> will pick once on mouse down and once on mouse up, and make sure the picks match before changing the selection list. This allows the user to pick down on an object, change their mind and drag off the object, release the mouse button and not affect the selection. Pass TRUE to enable this behavior. Pass FALSE to disable this, meaning whatever is picked on a mouse release is added to/removed from the selection list. Default is pick-matching on.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Selection {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
policy	SHIFT
}</pre> <h2>SEE ALSO</h2>
<p><b>SoEventCallback, SoXtRenderArea, SoBoxHighlightRenderAction, SoLineHighlightRenderAction</b></p>
