---
title: "SoTransformManip(3)"
name: "sotransformmanip"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransformmanip/"
description: "SoTransformManip – base class for all transform Nodes with built-in 3D user interfaces"
---

<p>SoTransformManip – base class for all transform Nodes with built-in 3D user interfaces</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoTransformation &gt; SoTransform &gt; SoTransformManip</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/manips/SoTransformManip.h&gt;</code></pre><p>Fields from class SoTransform:</p><p>SoSFVec3f translation SoSFRotation rotation SoSFVec3f scaleFactor SoSFRotation scaleOrientation SoSFVec3f center</p><p>Methods from class SoTransformManip:</p><pre><code>SoTransformManip()
SoDragger * getDragger()
SbBool replaceNode(SoPath *p )
SbBool replaceManip(SoPath *p, SoTransform *newOne ) const
static SoType getClassTypeId()</code></pre><p>Methods from class SoTransform:</p><pre><code>void pointAt(const SbVec3f &amp;fromPoint, const SbVec3f &amp;toPoint)
void getScaleSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void getRotationSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void getTranslationSpaceMatrix(SbMatrix &amp;mat, SbMatrix &amp;inv) const
void multLeft(const SbMatrix &amp;mat)
void multRight(const SbMatrix &amp;mat)
void combineLeft(SoTransformation *nodeOnRight)
void combineRight(SoTransformation *nodeOnLeft)
void setMatrix(const SbMatrix &amp;mat)
void recenter(const SbVec3f &amp;newCenter)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p><b>SoTransformManip</b> is the base class for all <b>SoTransform</b> nodes that have a built-in 3D user interface. Since it is derived from <b>SoTransform</b>, any changes to its fields result in the rotation, scaling, and/or translation of nodes that follow it in the scene graph.</p>
<p>Typically, you will want to replace a regular <b>SoTransform</b> with an <b>SoTransformManip</b> (as when the user selects an object to be moved), or vice versa (as when the object is deselected, and the motion interface should go away). Use the <b>replaceNode()</b> method to insert a manipulator into a scene graph, and the <b>replaceManip()</b> method to remove it when done.</p>
<p>Every subclass of <b>SoTransformManip</b> utilizes a dragger of some sort to provide a 3D interface. (This class does not have dragger; but all the subclasses do.) However a manipulator differs from a dragger; it influences other objects in the scene because, as an <b>SoTransform</b>, it alters the state. The fields values and movement of a dragger, on the other hand, affect only the dragger itself.</p>
<p>Each <b>SoTransformManip</b> subclass utilizes its dragger by adding it as a hidden child. When an action is applied to the manipulator, such as rendering or handling events, the manipulator first traverses the dragger, and then the manipulator adds its transformation matrix to the state. When you click-drag-release over the manipulator, it passes these events down to the dragger, which moves as a result (&quot;I can't <i>help</i> it, I'm a dragger!&quot;).</p>
<p>The manipulator maintains consistency between the fields of the dragger and its own fields. Let's say you use the mouse to rotate the <i>dragger</i>. Callbacks insure that the <b>rotation</b> field of the <i>manipulator</i> will change by the same amount, resulting in the rotation of nodes which follow in the scene graph. Similarly, if you set any of the <b>SoTransformManip</b> fields the manipulator will move the dragger accordingly. You can use this feature to impose contraints on a manipulator: If the user moves the manipulator so that a field value becomes too large, you can set the field back to your desired maximum, and the whole thing will move back to where you specified.</p>
<p>Since each <b>SoTransformManip</b> uses a dragger to provide its interface, you will generally be told to look at the dragger's reference page for details of how it moves and what the different parts are for. The interface for the dragger and the manipulator will always be exactly the same. Usually, a <b>SoTransformManip</b> will surround the objects that it influences (i.e., those that move along with it). This is because the manipulator turns on the <i>surroundScale</i> part of its dragger; so the dragger geometry expands to envelope the other objects (see the reference page for <b>SoSurroundScale</b>).</p>
<p>Because the dragger is a <i>hidden</i> child, you can see the dragger on screen and interact with it, but the dragger does not show up when you write the manipulator to file. Also, any <b>SoPath</b> will end at the manipulator. (See the Actions section of this reference page for a complete description of when the dragger is traversed).</p>
<p>If you want to get a pointer to the dragger you can get it from the manipulator using the <b>getDragger()</b> method. You will need to do this if you want to change the geometry of a manipulator, since the geometry actually belongs to the dragger.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransformManip</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>SoDragger *	</b><b></b><b>getDragger</b><b>()</b> <br/> <br/> Returns a pointer to the dragger being used by this manipulator. Given this pointer, you can customize the dragger just like you would any other dragger. You can change geometry using the <b>setPart()</b> method, or add callbacks using the methods found in the <b>SoDragger</b> reference page.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>replaceNode</b><b>(SoPath *p )</b> <br/> <br/> Replaces the tail of the path with this manipulator. The tail of the path must be an <b>SoTransform</b> node (or subclass thereof). If the path has a nodekit, this will try to use <b>setPart()</b> to insert the manipulator. Otherwise, the manipulator requires that the next to last node in the path chain be a group.</p>
<p>The field values from the transform node will be copied to this manipulator, and the transform will be replaced.</p>
<p>The manipulator will not call <b>ref()</b> on the node it is replacing. The old node will disappear if it has no references other than from the input path <b>p</b> and its parent, since this manipulator will be replacing it in both of those places. Nor will the manipulator make any changes to field connections of the old node. The calling process is thus responsible for keeping track of its own nodes and field connections.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>replaceManip</b><b>(SoPath *p, SoTransform *newOne ) const</b> <br/> <br/> Replaces the tail of the path, which must be this manipulator, with the given <b>SoTransform</b> node. If the path has a nodekit, this will try to use <b>setPart()</b> to insert the new node. Otherwise, the manipulator requires that the next to last node in the path chain be a group.</p>
<p>The field values from the manipulator will be copied to the transform node, and the manipulator will be replaced.</p>
<p>The manipulator will not call <b>ref()</b> or <b>unref()</b> on the node which is replacing it, nor will it make any changes to field connections. The calling process is thus responsible for keeping track of its own nodes and field connections.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction, SoRayPickAction</b> <br/> <br/> First, traverses the dragger the way an <b>SoGroup</b> would. All draggers place themselves in space, but leave the current transformation unchanged when finished. Then the <b>SoTransformManip</b> accumulates a transformation into the current transformation just like its base class, <b>SoTransform</b>.</p>
<p> <br/> <b>SoSearchAction</b> <br/> <br/> Searches just like an <b>SoTransform</b>. Does not search the dragger, which is a hidden child.</p>
<p> <br/> <b>SoWriteAction</b> <br/> <br/> Writes out just like an <b>SoTransform</b>. Does not write the dragger, which is a hidden child. If you really need to write valuable information about the dragger, such as customized geometry, you can retrieve the dragger with the <b>getDragger()</b> method and then write it out separately.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TransformManip {</b>
translation	0 0 0
rotation	0 0 1  0
scaleFactor	1 1 1
scaleOrientation	0 0 1  0
center	0 0 0
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDragger, SoTransform, SoCenterballManip, SoHandleBoxManip, SoJackManip, SoSurroundScale, SoTabBoxManip, SoTrackballManip, SoTransformBoxManip, SoTransformerManip</b></p>
