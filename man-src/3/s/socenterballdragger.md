---
title: "SoCenterballDragger(3)"
name: "socenterballdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socenterballdragger/"
description: "SoCenterballDragger – striped ball you rotate and re-center by dragging with the mouse"
---

<p>SoCenterballDragger – striped ball you rotate and re-center by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoCenterballDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoCenterballDragger.h&gt;</code></pre><p>Fields from class SoCenterballDragger:</p><p>SoSFRotation rotation SoSFVec3f center</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoCenterballDragger:</p><pre><code>SoCenterballDragger()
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
<p><b>SoCenterballDragger</b> is a composite dragger. Its shape is a sphere defined by three intersecting circles. Where the circles intersect (at the ends of the x, y and z axes) there are sets of small green crosshairs. Dragging a pair of crosshairs translates the entire centerball within the plane of the crosshairs. The interface of the sphere and circles is just like <b>SoTrackballDragger</b>. Dragging a circle rotates about a constrained axis and dragging the areas between them rotates the sphere freely about the center. An invisible but pickable sphere initiates the free-rotation dragging.</p>
<p>When you drag the crosshairs, the <b>center</b> field is updated; there is no <b>translation</b> field. Dragging other parts of the centerball updates the <b>rotation</b> field. As with all draggers, if you change the fields the dragger moves in response.</p>
<p>The draggers used for the crosshair parts are <b>SoTranslate2Draggers</b>, so pressing the <b>&lt;Shift&gt;</b> key allows you to constrain motion to slide along either the local <b>x axis</b> or <b>y axis</b> of that crosshair.. The direction is determined by your initial mouse gesture after pressing the key. Releasing the key removes the constraint.</p>
<p><i>Remember:</i> This is <i>not</i> an <b>SoTransform</b>! If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoCenterballManip</b>, which is subclassed from <b>SoTransform</b>. The manipulator creates one of these draggers and uses it as the interface to edit the manipulator's fields. (See the <b>SoCenterballManip</b> man page.)</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoCenterballDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/centerballDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the centerball dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>center</b> <br/> <br/> Center of rotation and scale of the centerball dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCenterballDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translateToCenter</td> <td>MatrixTransform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>antiSquish</td> <td>AntiSquish</td> <td>--</td> <td style="text-align: center;">no</td> </tr> <tr> <td>lightModel</td> <td>LightModel</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>XAxis</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>YAxis</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>ZAxis</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator</td> <td>RotateSphericalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>YRotator</td> <td>RotateCylindricalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>ZCenterChanger</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>ZRotator</td> <td>RotateCylindricalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>YCenterChanger</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>XCenterChanger</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>XRotator</td> <td>RotateCylindricalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>centerballRotator</b> <br/> .in 0n+.5i Part:	rotator.rotator <br/> <br/> Appearance:	Invisible but pickable sphere <br/> <br/> Description:	When picked, initiates free rotation about the center point. Slightly smaller radius than the stripes, so you must pick between the stripes to use it.</p>
<p>.in 0n+.5i Resource:	<b>centerballRotatorActive</b> <br/> .in 0n+.5i Part:	rotator.rotatorActive <br/> <br/> Appearance:	Invisible sphere <br/> <br/> Description:	Displayed during unconstrained 3D rotation instead of centerballRotator.</p>
<p>.in 0n+.5i Resource:	<b>centerballStripe</b> <br/> .in 0n+.5i Parts:	XRotator.rotator <br/> YRotator.rotator <br/> ZRotator.rotator <br/> <br/> Appearance:	White circle aligned with rotation axis. <br/> <br/> Description:	When picked, initiates constrained rotation. Each rotator rotates locally about its Y axis. The centerball contains private transform parts that orient the draggers along three different axes.</p>
<p>.in 0n+.5i Resource:	<b>centerballStripeActive</b> <br/> .in 0n+.5i Parts:	XRotator.rotatorActive <br/> YRotator.rotatorActive <br/> ZRotator.rotatorActive <br/> <br/> Appearance:	White circle aligned with the rotation axis. <br/> <br/> Description:	Displayed during constrained rotation instead of the rotator part. The centerball orients the draggers along three different axes.</p>
<p>.in 0n+.5i Resource:	<b>centerballCenterChanger</b> <br/> .in 0n+.5i Parts:	XCenterChanger.translator <br/> YCenterChanger.translator <br/> ZCenterChanger.translator <br/> <br/> Appearance:	Two sets of small green crosshairs, one located at each intersection of axis and ball. <br/> <br/> Description:	When picked, initiates 2D translation of ball through space. Edits the <b>center</b> field, which becomes center for subsequent rotations. Each translator works locally in its X-Y plane. The centerball contains private transform parts that place the draggers along three different axes.</p>
<p>.in 0n+.5i Resource:	<b>centerballCenterChangerActive</b> <br/> .in 0n+.5i Parts:	XCenterChanger.translatorActive <br/> YCenterChanger.translatorActive <br/> ZCenterChanger.translatorActive <br/> <br/> Appearance:	Yellow version of centerballCenterChanger. <br/> <br/> Description:	Displayed during 2D translation instead of regular translator part. The centerball places the draggers along three different axes.</p>
<p>.in 0n+.5i Resource:	<b>centerballCenterXAxisFeedback</b> <br/> .in 0n+.5i Parts:	XCenterChanger.xAxisFeedback <br/> YCenterChanger.xAxisFeedback <br/> ZCenterChanger.xAxisFeedback <br/> <br/> Appearance:	Double-headed purple arrows, one located at each intersection of axis and ball. Located atop X axis of crosshair. <br/> <br/> Description:	Only shown if dragger is moving and the axis is a permitted direction of motion. When pressing &lt;shift&gt;, motion is constrained, and this is displayed only if the primary motion is in the X direction of the child dragger's local space. The centerball places the draggers along three different axes; so not all of these parts aligns with the X axis in centerball space.</p>
<p>.in 0n+.5i Resource:	<b>centerballCenterYAxisFeedback</b> <br/> .in 0n+.5i Parts:	XCenterChanger.yAxisFeedback <br/> YCenterChanger.yAxisFeedback <br/> ZCenterChanger.yAxisFeedback <br/> <br/> Appearance:	Double-headed purple arrows, one located at each intersection of axis and ball. Located atop Y axis of crosshair. <br/> <br/> Description:	Only shown if dragger is moving and the axis is a permitted direction of motion. When pressing &lt;shift&gt;, motion is constrained, and this is displayed only if the primary motion is in the Y direction of the child dragger's local space. The centerball places the draggers along three different axes; so not all of these parts aligns with the Y axis in centerball space.</p>
<p>.in 0n+.5i Resource:	<b>centerballXAxis</b> <br/> .in 0n+.5i Part:	XAxis <br/> <br/> Appearance:	Thin yellow line connecting left and right crosshairs. <br/> <br/> Description:	Feedback shown alone during rotation about X axis; displayed with centerballYAxis and centerballZAxis while center is dragged.</p>
<p>.in 0n+.5i Resource:	<b>centerballYAxis</b> <br/> .in 0n+.5i Part:	YAxis <br/> <br/> Appearance:	Thin yellow line connecting lower and upper crosshairs. <br/> <br/> Description:	Feedback shown alone during rotation about Y axis; displayed with centerballXAxis and centerballZAxis while center is dragged.</p>
<p>.in 0n+.5i Resource:	<b>centerballZAxis</b> <br/> .in 0n+.5i Part:	ZAxis <br/> <br/> Appearance:	Thin yellow line connecting near and far crosshairs. <br/> <br/> Description:	Feedback shown alone during rotation about Z axis; displayed with centerballXAxis and centerballYAxis while center is dragged.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>CenterballDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
rotation	0 0 1  0
center	0 0 0
callbackList	NULL
translateToCenter	MatrixTransform {
    matrix 1 0 0 0
	    0 1 0 0
	    0 0 1 0
	    0 0 0 1 }
surroundScale	NULL
antiSquish	AntiSquish {
    sizing LONGEST_DIAGONAL }
lightModel	LightModel {
    model PHONG }
XAxis	&lt;centerballXAxis resource&gt;
YAxis	&lt;centerballYAxis resource&gt;
ZAxis	&lt;centerballZAxis resource&gt;
rotator	RotateSphericalDragger {
}
YRotator	RotateCylindricalDragger {
}
ZCenterChanger	Translate2Dragger {
}
ZRotator	RotateCylindricalDragger {
}
YCenterChanger	Translate2Dragger {
}
XCenterChanger	Translate2Dragger {
}
XRotator	RotateCylindricalDragger {
}
rotator.rotator	&lt;centerballRotator resource&gt;
rotator.rotatorActive	&lt;centerballRotatorActive resource&gt;
XRotator.rotator	&lt;centerballStripe resource&gt;
YRotator.rotator	&lt;centerballStripe resource&gt;
ZRotator.rotator	&lt;centerballStripe resource&gt;
XRotator.rotatorActive	&lt;centerballStripeActive resource&gt;
YRotator.rotatorActive	&lt;centerballStripeActive resource&gt;
ZRotator.rotatorActive	&lt;centerballStripeActive resource&gt;
XCenterChanger.translator	&lt;centerballCenterChanger resource&gt;
YCenterChanger.translator	&lt;centerballCenterChanger resource&gt;
ZCenterChanger.translator	&lt;centerballCenterChanger resource&gt;
XCenterChanger.translatorActive	&lt;centerballCenterChangerActive resource&gt;
YCenterChanger.translatorActive	&lt;centerballCenterChangerActive resource&gt;
ZCenterChanger.translatorActive	&lt;centerballCenterChangerActive resource&gt;
XCenterChanger.xAxisFeedback	&lt;centerballCenterXAxisFeedback resource&gt;
YCenterChanger.xAxisFeedback	&lt;centerballCenterXAxisFeedback resource&gt;
ZCenterChanger.xAxisFeedback	&lt;centerballCenterXAxisFeedback resource&gt;
XCenterChanger.yAxisFeedback	&lt;centerballCenterYAxisFeedback resource&gt;
YCenterChanger.yAxisFeedback	&lt;centerballCenterYAxisFeedback resource&gt;
ZCenterChanger.yAxisFeedback	&lt;centerballCenterYAxisFeedback resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger,</b> <b>SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTranslate1Dragger,</b> <b>SoTranslate2Dragger</b></p>
