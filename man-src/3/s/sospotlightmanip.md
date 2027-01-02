---
title: "SoSpotLightManip(3)"
name: "sospotlightmanip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sospotlightmanip/"
description: "SoSpotLightManip – spotlight node with 3D interface for editing location, direction, and beam width"
---

<p>SoSpotLightManip – spotlight node with 3D interface for editing location, direction, and beam width</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoLight &gt; SoSpotLight &gt; SoSpotLightManip</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/manips/SoSpotLightManip.h&gt;</code></pre><p>Fields from class SoSpotLight:</p><p>SoSFVec3f location SoSFVec3f direction SoSFFloat dropOffRate SoSFFloat cutOffAngle</p><p>Fields from class SoLight:</p><p>SoSFBool on SoSFFloat intensity SoSFColor color</p><p>Methods from class SoSpotLightManip:</p><pre><code>SoSpotLightManip()
SoDragger * getDragger()
SbBool replaceNode(SoPath *p )
SbBool replaceManip(SoPath *p, SoSpotLight *newOne ) const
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
<p><b>SoSpotLightManip</b> is the base class for all <b>SoSpotLight</b> nodes that have a built-in 3D user interface (this is the only such class provided with the Inventor toolkit). Since it is derived from <b>SoSpotLight</b>, any changes to its fields result in a change of lighting for nodes that follow it in the scene graph. In this case, the interface edits the <b>location</b>, <b>direction</b>, and <b>cutOffAngle</b> fields. Also, the color of the manipulator's geometry will reflect the color of the light (but you can not edit the color using this manipulator).</p>
<p>Typically, you will want to replace a regular <b>SoSpotLight</b> with an <b>SoSpotLightManip</b> (as when the user selects a light to be edited), or vice versa (as when the user is done moving the light and the interface should go away). Use the <b>replaceNode()</b> method to insert a manipulator into a scene graph, and the <b>replaceManip()</b> method to remove it when done.</p>
<p>The <b>SoSpotLightManip</b> utilizes an <b>SoSpotLightDragger</b> to provide a 3D interface. However, the manipulator differs from the dragger; it lights other objects in the scene because, as an <b>SoSpotLight</b>, it alters the state. The fields values and movement of the dragger, on the other hand, affect only the dragger itself. To find out more about how the interface works and what each part will do, see the reference page for <b>SoSpotLightDragger</b>. The interfaces of the dragger and the manipulator are identical.</p>
<p>The <b>SoSpotLightManip</b> utilizes its dragger by adding it as a hidden child. When an action is applied to the manipulator, such as rendering or handling events, the manipulator first traverses the dragger, and then the manipulator adds its lighting parameters to the state. When you click-drag-release over the manipulator, it passes these events down to the dragger, which moves as a result (&quot;I can't <i>help</i> it, I'm a dragger!&quot;).</p>
<p>The manipulator maintains consistency between the fields of the dragger and its own fields. Let's say you use the mouse to widen the cone of the <i>dragger</i>. Callbacks insure that the <b>cutOffAngle</b> field of the <i>manipulator</i> will change by the same amount, thus changing the lighting of nodes which follow in the scene graph. Similarly, if you set the <b>cutOffAngle</b> field of the <b>SoSpotLightManip</b>, the manipulator will widen the beam of the dragger accordingly.</p>
<p>Because the dragger is a <i>hidden</i> child, you can see the dragger on screen and interact with it, but the dragger does not show up when you write the manipulator to file. Also, any <b>SoPath</b> will end at the manipulator. (See the Actions section of this reference page for a complete description of when the dragger is traversed).</p>
<p>If you want to get a pointer to the dragger you can get it from the manipulator using the <b>getDragger()</b> method. You will need to do this if you want to change the geometry of a manipulator, since the geometry actually belongs to the dragger.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoSpotLightManip</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>SoDragger *	</b><b></b><b>getDragger</b><b>()</b> <br/> <br/> Returns a pointer to the dragger being used by this manipulator. Given this pointer, you can customize the dragger just like you would any other dragger. You can change geometry using the <b>setPart()</b> method, or add callbacks using the methods found in the <b>SoDragger</b> reference page.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>replaceNode</b><b>(SoPath *p )</b> <br/> <br/> Replaces the tail of the path with this manipulator. The tail of the path must be an <b>SoSpotLight</b> node (or subclass thereof). If the path has a nodekit, this will try to use <b>setPart()</b> to insert the manipulator. Otherwise, the manipulator requires that the next to last node in the path chain be a group.</p>
<p>The field values from the spotlight node will be copied to this manipulator, and the light node will be replaced.</p>
<p>The manipulator will not call <b>ref()</b> on the node it is replacing. The old node will disappear if it has no references other than from the input path <b>p</b> and its parent, since this manipulator will be replacing it in both of those places. Nor will the manipulator make any changes to field connections of the old node. The calling process is thus responsible for keeping track of its own nodes and field connections.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>replaceManip</b><b>(SoPath *p, SoSpotLight *newOne ) const</b> <br/> <br/> Replaces the tail of the path, which must be this manipulator, with the given <b>SoSpotLight</b> node. If the path has a nodekit, this will try to use <b>setPart()</b> to insert the new node. Otherwise, the manipulator requires that the next to last node in the path chain be a group.</p>
<p>The field values from the manipulator will be copied to the spotlight node, and the manipulator will be replaced.</p>
<p>The manipulator will not call <b>ref()</b> or <b>unref()</b> on the node which is replacing it, nor will it make any changes to field connections. The calling process is thus responsible for keeping track of its own nodes and field connections.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction, SoRayPickAction</b> <br/> <br/> First, traverses the dragger the way an <b>SoGroup</b> would. All draggers place themselves in space, but leave the current transformation unchanged when finished. Then the <b>SoSpotLightManip</b> adds a spotlight to the state, just like its base class, <b>SoSpotLight</b>.</p>
<p> <br/> <b>SoSearchAction</b> <br/> <br/> Searches just like an <b>SoSpotLight</b>. Does not search the dragger, which is a hidden child.</p>
<p> <br/> <b>SoWriteAction</b> <br/> <br/> Writes out just like an <b>SoSpotLight</b>. Does not write the dragger, which is a hidden child. If you really need to write valuable information about the dragger, such as customized geometry, you can retrieve the dragger with the <b>getDragger()</b> method and then write it out separately.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SpotLightManip {</b>
on	TRUE
intensity	1
color	1 1 1
location	0 0 1
direction	0 0 -1
dropOffRate	0
cutOffAngle	0.785398
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDragger, SoSpotLight, SoSpotLightDragger, SoDirectionalLightManip, SoPointLightManip</b></p>
