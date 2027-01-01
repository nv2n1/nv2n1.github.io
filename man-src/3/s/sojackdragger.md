---
title: "SoJackDragger(3)"
name: "sojackdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sojackdragger/"
description: "SoJackDragger – jack-shaped object you rotate, translate, or scale by dragging with the mouse"
---

<p>SoJackDragger – jack-shaped object you rotate, translate, or scale by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoJackDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoJackDragger.h&gt;</code></pre><p>Fields from class SoJackDragger:</p><p>SoSFRotation rotation SoSFVec3f scaleFactor SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoJackDragger:</p><pre><code>SoJackDragger()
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
<p><b>SoJackDragger</b> is a composite dragger in the shape of a jack from the children's game jacks. Three lines along the x, y, and z axes form the central star shape, which you can drag with the mouse to rotate the jack. Dragging any of the small cubes mounted at the end of the axes will scale the jack uniformly in all 3 dimensions. At the core of the jack is an <b>SoDragPointDragger</b> for translating the jack.</p>
<p>Each of these shapes is a different dragger with the default geometry changed. All of them are parts of the jack dragger, which keeps them moving together. The star is an <b>SoRotateSphericalDragger</b>, and dragging it updates the <b>rotation</b> field of the jack dragger. The small cubes are an <b>SoScaleUniformDragger</b>, tied to the <b>scaleFactor</b> field. The position of the <b>SoDragPointDragger</b> is given by the <b>translation</b> field. As with all draggers, if you change the fields the dragger will move to match the new settings.</p>
<p><i>Remember:</i> This is <i>not</i> an <b>SoTransform!</b>. If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoJackManip</b>, which is subclassed from <b>SoTransform</b>. It creates one of these draggers and uses it as the interface to change its fields. (see the <b>SoJackManip</b> man page).</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoJackDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/jackDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoJackDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>antiSquish</td> <td>AntiSquish</td> <td>--</td> <td style="text-align: center;">no</td> </tr> <tr> <td>scaler</td> <td>ScaleUniformDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator</td> <td>RotateSphericalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator</td> <td>DragPointDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>jackRotatorRotator</b> <br/> .in 0n+.5i Part:	rotator.rotator <br/> <br/> Appearance:	The 'star' of the jack. Set of 3 white axes (lines) <br/> <br/> Description:	Picking star begins rotational dragging of the jackDragger.</p>
<p>.in 0n+.5i Resource:	<b>jackRotatorRotatorActive</b> <br/> .in 0n+.5i Part:	rotator.rotatorActive <br/> <br/> Appearance:	Yellow version of the rotator.rotator part. <br/> <br/> Description:	Displayed while the jackDragger is being rotated</p>
<p>.in 0n+.5i Resource:	<b>jackRotatorFeedback</b> <br/> .in 0n+.5i Part:	rotator.feedback <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedback geometry created in the constructor of the <b>SoRotateSphericalDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>jackRotatorFeedbackActive</b> <br/> .in 0n+.5i Part:	rotator.feedbackActive <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedbackActive geometry created in the constructor of the <b>SoRotateSphericalDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>jackScalerScaler</b> <br/> .in 0n+.5i Part:	scaler.scaler <br/> <br/> Appearance:	Six small white cubes, the tips of the rotator star <br/> <br/> Description:	Picking this initiates uniform 3D scaling of the dragger.</p>
<p>.in 0n+.5i Resource:	<b>jackScalerScalerActive</b> <br/> .in 0n+.5i Part:	scaler.scalerActive <br/> <br/> Appearance:	Yellow version of the scaler.scaler resource. <br/> <br/> Description:	Displayed while the dragger is being scaled.</p>
<p>.in 0n+.5i Resource:	<b>jackScalerFeedback</b> <br/> .in 0n+.5i Part:	scaler.feedback <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedback geometry created in the constructor of the <b>SoScaleUniformDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>jackScalerFeedbackActive</b> <br/> .in 0n+.5i Part:	scaler.feedbackActive <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedbackActive geometry created in the constructor of the <b>SoScaleUniformDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorLineTranslator</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translator <br/> translator.yTranslator.translator <br/> translator.zTranslator.translator <br/> <br/> Appearance:	Skinny white cylinder aligned with axies of motion <br/> <br/> Description:	Picking these parts initiates dragging in the x, y, and z linear draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorLineTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translatorActive <br/> translator.yTranslator.translatorActive <br/> translator.zTranslator.translatorActive <br/> <br/> Appearance:	Skinny yellow cylinder aligned with axies of motion <br/> <br/> Description:	Shown during linear dragging in the x, y, and z directions respectively.</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorPlaneTranslator</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translator <br/> translator.xzTranslator.translator <br/> translator.xyTranslator.translator <br/> <br/> Appearance:	White flattened cube, drawn in wireframe <br/> <br/> Description:	Picking these parts initiates dragging by the yz, xz, and xy planar draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorPlaneTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translatorActive <br/> translator.xzTranslator.translatorActive <br/> translator.xyTranslator.translatorActive <br/> <br/> Appearance:	Yellow flattened cube, drawn in wireframe <br/> <br/> Description:	Shown during planar dragging in the yz, xz, and xy planes respectively.</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorXFeedback</b> <br/> .in 0n+.5i Part:	xFeedback <br/> <br/> Appearance:	Double-headed purple arrow <br/> <br/> Description:	Feedback for motion in x direction</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorYFeedback</b> <br/> .in 0n+.5i Part:	yFeedback <br/> <br/> Appearance:	Double-headed purple arrow <br/> <br/> Description:	Feedback for motion in y direction</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorZFeedback</b> <br/> .in 0n+.5i Part:	zFeedback <br/> <br/> Appearance:	Double-headed purple arrow <br/> <br/> Description:	Feedback for motion in z direction</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorYZFeedback</b> <br/> .in 0n+.5i Part:	yzFeedback <br/> <br/> Appearance:	Semi-transparent green square in yz plane <br/> <br/> Description:	Feedback for motion in yz plane</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorXZFeedback</b> <br/> .in 0n+.5i Part:	xzFeedback <br/> <br/> Appearance:	Semi-transparent green square in yz plane <br/> <br/> Description:	Feedback for motion in xz plane</p>
<p>.in 0n+.5i Resource:	<b>jackTranslatorXYFeedback</b> <br/> .in 0n+.5i Part:	xyFeedback <br/> <br/> Appearance:	Semi-transparent green square in yz plane <br/> <br/> Description:	Feedback for motion in xy plane</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>JackDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
rotation	0 0 1  0
translation	0 0 0
scaleFactor	1 1 1
callbackList	NULL
surroundScale	NULL
antiSquish	AntiSquish {
    sizing BIGGEST_DIMENSION }
scaler	ScaleUniformDragger {
}
rotator	RotateSphericalDragger {
}
translator	DragPointDragger {
}
rotator.rotator	&lt;jackRotatorRotator resource&gt;
rotator.rotatorActive	&lt;jackRotatorRotatorActive resource&gt;
rotator.feedback	&lt;jackRotatorFeedback resource&gt;
rotator.feedbackActive	&lt;jackRotatorFeedbackActive resource&gt;
scaler.scaler	&lt;jackScalerScaler resource&gt;
scaler.scalerActive	&lt;jackScalerScalerActive resource&gt;
scaler.feedback	&lt;jackScalerFeedback resource&gt;
scaler.feedbackActive	&lt;jackScalerFeedbackActive resource&gt;
translator.xTranslator.translator	&lt;jackTranslatorLineTranslator resource&gt;
translator.yTranslator.translator	&lt;jackTranslatorLineTranslator resource&gt;
translator.zTranslator.translator	&lt;jackTranslatorLineTranslator resource&gt;
translator.xTranslator.translatorActive	&lt;jackTranslatorLineTranslatorActive resource&gt;
translator.yTranslator.translatorActive	&lt;jackTranslatorLineTranslatorActive resource&gt;
translator.zTranslator.translatorActive	&lt;jackTranslatorLineTranslatorActive resource&gt;
translator.yzTranslator.translator	&lt;jackTranslatorPlaneTranslator resource&gt;
translator.xzTranslator.translator	&lt;jackTranslatorPlaneTranslator resource&gt;
translator.xyTranslator.translator	&lt;jackTranslatorPlaneTranslator resource&gt;
translator.yzTranslator.translatorActive	&lt;jackTranslatorPlaneTranslatorActive resource&gt;
translator.xzTranslator.translatorActive	&lt;jackTranslatorPlaneTranslatorActive resource&gt;
translator.xyTranslator.translatorActive	&lt;jackTranslatorPlaneTranslatorActive resource&gt;
xFeedback	&lt;jackTranslatorXFeedback resource&gt;
yFeedback	&lt;jackTranslatorYFeedback resource&gt;
zFeedback	&lt;jackTranslatorZFeedback resource&gt;
yzFeedback	&lt;jackTranslatorYZFeedback resource&gt;
xzFeedback	&lt;jackTranslatorXZFeedback resource&gt;
xyFeedback	&lt;jackTranslatorXYFeedback resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger,</b> <b>SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
