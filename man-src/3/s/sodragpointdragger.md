---
title: "SoDragPointDragger(3)"
name: "sodragpointdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodragpointdragger/"
description: "SoDragPointDragger – object you can translate in 3D by dragging with the mouse"
---

<p>SoDragPointDragger – object you can translate in 3D by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoDragPointDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoDragPointDragger.h&gt;</code></pre><p>Fields from class SoDragPointDragger:</p><p>SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoDragPointDragger:</p><pre><code>SoDragPointDragger()
void setJumpLimit(float limit)
float getJumpLimit() const
void showNextDraggerSet()
static const SoNodekitCatalog * getClassNodekitCatalog() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDragger:</p><pre><code>void addStartCallback(SoDraggerCB *f, void *userData = NULL)
void removeStartCallback(SoDraggerCB *f, void *userData = NULL)
void addMotionCallback(SoDraggerCB *f, void *userData = NULL)
void removeMotionCallback(SoDraggerCB *f, void *userData = NULL)
void addFinishCallback(SoDraggerCB *f, void *userData = NULL)
void removeFinishCallback(SoDraggerCB *f, void *userData = NULL)
void addValueChangedCallback(SoDraggerCB *f, void *userData = NULL)
void removeValueChangedCallback(SoDraggerCB *f, void *userData = NULL)
SbBool enableValueChangedCallbacks()
void setMinGesture(int pixels)
int getMinGesture() const
static void setMinScale(float newMinScale)
static float getMinScale()</code></pre><p>Methods from class SoInteractionKit:</p><pre><code>virtual SbBool setPartAsPath(const SbName &amp;partName, SoPath *surrogatePath )</code></pre><p>Methods from class SoBaseKit:</p><pre><code>virtual const SoNodekitCatalog * getNodekitCatalog() const
virtual SoNode * getPart(const SbName &amp;partName, SbBool makeIfNeeded)
SbString getPartString(const SoBase *part)
virtual SoNodeKitPath * createPathToPart(const SbName &amp;partName, SbBool makeIfNeeded, const SoPath *pathToExtend = NULL)
virtual SbBool setPart(const SbName &amp;partName, SoNode *newPart)
SbBool set(char *partName, char *parameters)
SbBool set(char *nameValuePairs)
static SbBool isSearchingChildren()
static void setSearchingChildren(SbBool newVal)</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><p>Macros from class SoBaseKit:</p><pre><code>SO_GET_PART(kit, partName, partClass)
SO_CHECK_PART(kit, partName, partClass)</code></pre><h2>DESCRIPTION</h2>
<p><b>SoDragPointDragger</b> is a compound dragger that translates in all three dimensions when dragged with the mouse.</p>
<p>It is made up of six smaller draggers, which it displays two at a time. Each pair has one <i>plane</i> dragger and one <i>line</i> dragger. The line dragger is oriented perpendicular to the plane, so together the <i>plane/line pair</i> lets you move through all of 3-space.</p>
<p>DragPoint has a total of three such pairs, oriented along the x, y, and z axes of its local space. You can cycle through the three pairs by hitting the <b>&lt;Control&gt;</b> key with the cursor over the dragger. (You need not press the mouse button.)</p>
<p>The line draggers are <b>SoTranslate1Draggers</b> and the plane draggers are <b>SoTranslate2Draggers</b>. So you can use the <b>&lt;Shift&gt;</b> key to constrain the motion of a plane dragger along one of the two axes within the plane, as described in the <b>SoTranslate2Draggers</b> man page.</p>
<p>DragPoint adds extra feedback parts to provide a more intuitive idea of where you are placed in three-space. There are three <i>feedback planes</i> and three <i>feedback axes</i>; each corresponds to one of the plane or line draggers, but spans a much greater distance. When you drag along a line, that line's larger feedback axis is displayed, and remains anchored in space while the dragger slides along it. This helps establish the motion of the dragger relative to the rest of the scene. Similarly, when you drag within a plane, the larger (but transparent) feedback plane establishes a ground plane for you to move upon. The location of the dragger within the plane is pinpointed by two intersecting axes that always cross below the cursor and extend to the edges of the plane. When you move dragPoint to the edge of the feedback plane (or line), the feedback will jump to a new location in that direction, so that the dragger never leaves the feedback behind.</p>
<p>The primary directions of motion are given by the local space of the dragger. Transforms earlier in the scene will affect the dragger, its children, and the orientation of its directions of motion.</p>
<p>This node has a <b>translation</b> field which always reflects its position in local space. Setting the field moves the dragger to that point. You can also connect fields of other nodes or engines from this one to make them follow the dragger's motion.</p>
<p>Although the child draggers each have their own resources defining default part geometries, the dragPoint dragger overrides these with a new set of resources. It also defines resources for the feedback parts that it adds. These are detailed in the Dragger Resources section of the online reference page for this class. You can change the parts in any instance of this dragger using <b>setPart()</b>.</p>
<p>You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/dragPointDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDragPointDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setJumpLimit</b><b>(float limit)</b> <br/> <br/> <b>float	</b><b></b><b>getJumpLimit</b><b>() const</b> <br/> <br/> Set and get the point at which the feedback axes will jump to a new position. For example, if set to .1 (the default), the feedback axes will jump when the dragger gets within 10% of the end of the axis.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>showNextDraggerSet</b><b>()</b> <br/> <br/> The dragPoint dragger contains three pairs of draggers, each containing a plane dragger and a line dragger (see the Description above). The dragger starts with the (y-line/xz-plane) pair displayed. Calling this method will cycle next through the (z-line/xy-plane), then the (x-line/yz-plane).</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xTranslator</td> <td>Translate1Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xyTranslator</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xzTranslator</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>zTranslator</td> <td>Translate1Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yzTranslator</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yTranslator</td> <td>Translate1Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>zFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yzFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xzFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xyFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>dragPointXTranslatorTranslator</b> <br/> .in 0n+.5i Part:	xTranslator.translator <br/> <br/> Appearance:	white cylinder with axis aligned in X direction <br/> <br/> Description:	picking this initiates linear motion in X direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointXTranslatorTranslatorActive</b> <br/> .in 0n+.5i Part:	xTranslator.translatorActive <br/> <br/> Appearance:	yellow cylinder with axis aligned in X direction <br/> <br/> Description:	shown when moving in X direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointYTranslatorTranslator</b> <br/> .in 0n+.5i Part:	yTranslator.translator <br/> <br/> Appearance:	white cylinder with axis aligned in Y direction <br/> <br/> Description:	picking this initiates linear motion in Y direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointYTranslatorTranslatorActive</b> <br/> .in 0n+.5i Part:	yTranslator.translatorActive <br/> <br/> Appearance:	yellow cylinder with axis aligned in Y direction <br/> <br/> Description:	shown when moving in Y direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointZTranslatorTranslator</b> <br/> .in 0n+.5i Part:	zTranslator.translator <br/> <br/> Appearance:	white cylinder with axis aligned in Z direction <br/> <br/> Description:	picking this initiates linear motion in Z direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointZTranslatorTranslatorActive</b> <br/> .in 0n+.5i Part:	zTranslator.translatorActive <br/> <br/> Appearance:	yellow cylinder with axis aligned in Z direction <br/> <br/> Description:	shown when moving in Z direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointYZTranslatorTranslator</b> <br/> .in 0n+.5i Part:	yzTranslator.translator <br/> <br/> Appearance:	white flattened cube within the yz plane of motion <br/> <br/> Description:	picking this initiates planar motion in yz plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointYZTranslatorTranslatorActive</b> <br/> .in 0n+.5i Part:	yzTranslator.translatorActive <br/> <br/> Appearance:	yellow flattened cube within the yz plane of motion <br/> <br/> Description:	shown when moving in yz plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXZTranslatorTranslator</b> <br/> .in 0n+.5i Part:	xzTranslator.translator <br/> <br/> Appearance:	white flattened cube within the xz plane of motion <br/> <br/> Description:	picking this initiates planar motion in xz plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXZTranslatorTranslatorActive</b> <br/> .in 0n+.5i Part:	xzTranslator.translatorActive <br/> <br/> Appearance:	yellow flattened cube within the xz plane of motion <br/> <br/> Description:	shown when moving in xz plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXYTranslatorTranslator</b> <br/> .in 0n+.5i Part:	xyTranslator.translator <br/> <br/> Appearance:	white flattened cube within the xy plane of motion <br/> <br/> Description:	picking this initiates planar motion in xy plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXYTranslatorTranslatorActive</b> <br/> .in 0n+.5i Part:	xyTranslator.translatorActive <br/> <br/> Appearance:	yellow flattened cube within the xy plane of motion <br/> <br/> Description:	shown when moving in xy plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXFeedback</b> <br/> .in 0n+.5i Part:	xFeedback <br/> <br/> Appearance:	douple-headed purple arrow <br/> <br/> Description:	feedback for motion in x direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointYFeedback</b> <br/> .in 0n+.5i Part:	yFeedback <br/> <br/> Appearance:	douple-headed purple arrow <br/> <br/> Description:	feedback for motion in y direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointZFeedback</b> <br/> .in 0n+.5i Part:	zFeedback <br/> <br/> Appearance:	douple-headed purple arrow <br/> <br/> Description:	feedback for motion in z direction</p>
<p>.in 0n+.5i Resource:	<b>dragPointYZFeedback</b> <br/> .in 0n+.5i Part:	yzFeedback <br/> <br/> Appearance:	semi-transparent green square in yz plane <br/> <br/> Description:	feedback for motion in yz plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXZFeedback</b> <br/> .in 0n+.5i Part:	xzFeedback <br/> <br/> Appearance:	semi-transparent green square in yz plane <br/> <br/> Description:	feedback for motion in xz plane</p>
<p>.in 0n+.5i Resource:	<b>dragPointXYFeedback</b> <br/> .in 0n+.5i Part:	xyFeedback <br/> <br/> Appearance:	semi-transparent green square in yz plane <br/> <br/> Description:	feedback for motion in xy plane</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DragPointDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
callbackList	NULL
xTranslator	Translate1Dragger {
}
xyTranslator	Translate2Dragger {
}
xzTranslator	Translate2Dragger {
}
zTranslator	Translate1Dragger {
}
yzTranslator	Translate2Dragger {
}
yTranslator	Translate1Dragger {
}
xFeedback	&lt;dragPointXFeedback resource&gt;
yFeedback	&lt;dragPointYFeedback resource&gt;
zFeedback	&lt;dragPointZFeedback resource&gt;
yzFeedback	&lt;dragPointYZFeedback resource&gt;
xzFeedback	&lt;dragPointXZFeedback resource&gt;
xyFeedback	&lt;dragPointXYFeedback resource&gt;
xTranslator.translator	&lt;dragPointXTranslatorTranslator resource&gt;
xTranslator.translatorActive	&lt;dragPointXTranslatorTranslatorActive resource&gt;
yTranslator.translator	&lt;dragPointYTranslatorTranslator resource&gt;
yTranslator.translatorActive	&lt;dragPointYTranslatorTranslatorActive resource&gt;
zTranslator.translator	&lt;dragPointZTranslatorTranslator resource&gt;
zTranslator.translatorActive	&lt;dragPointZTranslatorTranslatorActive resource&gt;
yzTranslator.translator	&lt;dragPointYZTranslatorTranslator resource&gt;
yzTranslator.translatorActive	&lt;dragPointYZTranslatorTranslatorActive resource&gt;
xzTranslator.translator	&lt;dragPointXZTranslatorTranslator resource&gt;
xzTranslator.translatorActive	&lt;dragPointXZTranslatorTranslatorActive resource&gt;
xyTranslator.translator	&lt;dragPointXYTranslatorTranslator resource&gt;
xyTranslator.translatorActive	&lt;dragPointXYTranslatorTranslatorActive resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger, SoScale1Dragger,</b> <b>SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger, SoTranslate1Dragger,</b> <b>SoTranslate2Dragger</b></p>
