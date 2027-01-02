---
title: "SoTransformBoxDragger(3)"
name: "sotransformboxdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransformboxdragger/"
description: "SoTransformBoxDragger – box-like object you scale, rotate, and translate by dragging with the mouse"
---

<p>SoTransformBoxDragger – box-like object you scale, rotate, and translate by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoTransformBoxDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoTransformBoxDragger.h&gt;</code></pre><p>Fields from class SoTransformBoxDragger:</p><p>SoSFRotation rotation SoSFVec3f translation SoSFVec3f scaleFactor</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoTransformBoxDragger:</p><pre><code>SoTransformBoxDragger()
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
<p><b>SoTransformBoxDragger</b> is a composite dragger shaped like a box with small cubes at the corners. Click and drag any of these cubes to scale the box uniformly. Drag any edge of the box to rotate the whole dragger about its center, along an axis parallel to that edge. Pick any face of the box for 2D translation in the plane of that face.</p>
<p>Although the box looks just about like a wireframe cube, it is composed of many different simple draggers arranged in a composite assembly. When one part is dragged, the transformBox makes sure they all move together. Each of the parts of the box is a different dragger with the default geometry changed. The faces of the box are <b>SoTranslate2Draggers</b>, the edges are <b>SoRotateCylindricalDraggers</b>, and the cubes are an <b>SoScaleUniformDragger</b>. Drag them and the dragger will update its <b>translation</b>, <b>rotation</b> and <b>scaleFactor</b> fields to reflect the changes. As with all draggers, if you change the fields the dragger will move to match the new settings.</p>
<p><b>Remember:</b> This is <i>not</i> an <b>SoTransform!</b>. If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoTransformBoxManip</b>, which is subclassed from <b>SoTransform</b>. It creates one of these draggers and uses it as the interface to change its fields. (see the <b>SoTransformBoxManip</b> man page).</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoTransformBoxDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/transformBoxDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransformBoxDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>antiSquish</td> <td>AntiSquish</td> <td>--</td> <td style="text-align: center;">no</td> </tr> <tr> <td>scaler</td> <td>ScaleUniformDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator1</td> <td>RotateCylindricalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator2</td> <td>RotateCylindricalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator3</td> <td>RotateCylindricalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator1</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator2</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator3</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator4</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator5</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator6</td> <td>Translate2Dragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>transformBoxScalerScaler</b> <br/> .in 0n+.5i Part:	scaler.scaler <br/> <br/> Appearance:	Eight small white cubes at the corners of the box <br/> <br/> Description:	Picking this initiates uniform 3D scaling of the dragger.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxScalerScalerActive</b> <br/> .in 0n+.5i Part:	scaler.scalerActive <br/> <br/> Appearance:	Yellow version of the regular scaler part <br/> <br/> Description:	Displayed while the dragger is being scaled.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxScalerFeedback</b> <br/> .in 0n+.5i Part:	scaler.feedback <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedback geometry created in the constructor of the <b>SoScaleUniformDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxScalerFeedbackActive</b> <br/> .in 0n+.5i Part:	scaler.feedbackActive <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedbackActive geometry created in the constructor of the <b>SoScaleUniformDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxRotatorRotator</b> <br/> .in 0n+.5i Parts:	rotator1.rotator <br/> rotator2.rotator <br/> rotator3.rotator <br/> <br/> Appearance:	Four white lines along the edges of the box <br/> <br/> Description:	Picking this begins rotational dragging. In each of the three rotateCylindrical draggers, the lines of the rotator part are oriented parallel to the axis of rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxRotatorRotatorActive</b> <br/> .in 0n+.5i Parts:	rotator1.rotatorActive <br/> rotator2.rotatorActive <br/> rotator3.rotatorActive <br/> <br/> Appearance:	Four yellow lines along the edges of the box <br/> <br/> Description:	Displayed while the dragger is being rotated</p>
<p>.in 0n+.5i Resource:	<b>transformBoxRotatorFeedback</b> <br/> .in 0n+.5i Parts:	rotator1.feedback <br/> rotator2.feedback <br/> rotator3.feedback <br/> <br/> Appearance:	Empty separator <br/> <br/> Description:	Removes any feedback geometry created in the constructor of the <b>SoRotateCylindricalDragger</b>.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxRotatorFeedbackActive</b> <br/> .in 0n+.5i Parts:	rotator1.feedbackActive <br/> rotator2.feedbackActive <br/> rotator3.feedbackActive <br/> <br/> Appearance:	Thin purple line through center of box <br/> <br/> Description:	Displayed to show axis of rotation during rotational dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxTranslatorTranslator</b> <br/> .in 0n+.5i Parts:	translator1.translator <br/> translator2.translator <br/> translator3.translator <br/> translator4.translator <br/> translator5.translator <br/> translator6.translator <br/> <br/> Appearance:	Invisible but pickable square surface <br/> <br/> Description:	Picking these begins 2-D translational dragging within the plane of one of the sides of the box. The invisible squares of the six translate2Draggers are arranged to form the sides of the box. The squares are easy to discern, although rendered as invisible; they are bounded by the lines of the rotational dragger parts.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxTranslatorTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator1.translatorActive <br/> translator2.translatorActive <br/> translator3.translatorActive <br/> translator4.translatorActive <br/> translator5.translatorActive <br/> translator6.translatorActive <br/> <br/> Appearance:	Invisible square surface <br/> <br/> Description:	Shown during 2-D translational dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxTranslatorXAxisFeedback</b> <br/> .in 0n+.5i Parts:	translator1.xAxisFeedback <br/> translator2.xAxisFeedback <br/> translator3.xAxisFeedback <br/> translator4.xAxisFeedback <br/> translator5.xAxisFeedback <br/> translator6.xAxisFeedback <br/> <br/> Appearance:	Short thin purple line <br/> <br/> Description:	Only shown if dragger is moving and the axis is a permissable direction of motion. When pressing &lt;shift&gt;, motion is constrained, and this is displayed only if the primary motion is in the X direction.</p>
<p>.in 0n+.5i Resource:	<b>transformBoxTranslatorYAxisFeedback</b> <br/> .in 0n+.5i Parts:	translator1.yAxisFeedback <br/> translator2.yAxisFeedback <br/> translator3.yAxisFeedback <br/> translator4.yAxisFeedback <br/> translator5.yAxisFeedback <br/> translator6.yAxisFeedback <br/> <br/> Appearance:	Short thin purple line <br/> <br/> Description:	Only shown if dragger is moving and the axis is a permissable direction of motion. When pressing &lt;shift&gt;, motion is constrained, and this is displayed only if the primary motion is in the Y direction.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TransformBoxDragger {</b>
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
rotator1	RotateCylindricalDragger {
}
rotator2	RotateCylindricalDragger {
}
rotator3	RotateCylindricalDragger {
}
translator1	Translate2Dragger {
}
translator2	Translate2Dragger {
}
translator3	Translate2Dragger {
}
translator4	Translate2Dragger {
}
translator5	Translate2Dragger {
}
translator6	Translate2Dragger {
}
scaler.scaler	&lt;transformBoxScalerScaler resource&gt;
scaler.scalerActive	&lt;transformBoxScalerScalerActive resource&gt;
scaler.feedback	&lt;transformBoxScalerFeedback resource&gt;
scaler.feedbackActive	&lt;transformBoxScalerFeedbackActive resource&gt;
rotator1.rotator	&lt;transformBoxRotatorRotator resource&gt;
rotator2.rotator	&lt;transformBoxRotatorRotator resource&gt;
rotator3.rotator	&lt;transformBoxRotatorRotator resource&gt;
rotator1.rotatorActive	&lt;transformBoxRotatorRotatorActive resource&gt;
rotator2.rotatorActive	&lt;transformBoxRotatorRotatorActive resource&gt;
rotator3.rotatorActive	&lt;transformBoxRotatorRotatorActive resource&gt;
rotator1.feedback	&lt;transformBoxRotatorFeedback resource&gt;
rotator2.feedback	&lt;transformBoxRotatorFeedback resource&gt;
rotator3.feedback	&lt;transformBoxRotatorFeedback resource&gt;
rotator1.feedbackActive	&lt;transformBoxRotatorFeedbackActive resource&gt;
rotator2.feedbackActive	&lt;transformBoxRotatorFeedbackActive resource&gt;
rotator3.feedbackActive	&lt;transformBoxRotatorFeedbackActive resource&gt;
translator1.translator	&lt;transformBoxTranslatorTranslator resource&gt;
translator2.translator	&lt;transformBoxTranslatorTranslator resource&gt;
translator3.translator	&lt;transformBoxTranslatorTranslator resource&gt;
translator4.translator	&lt;transformBoxTranslatorTranslator resource&gt;
translator5.translator	&lt;transformBoxTranslatorTranslator resource&gt;
translator6.translator	&lt;transformBoxTranslatorTranslator resource&gt;
translator1.translatorActive	&lt;transformBoxTranslatorTranslatorActive resource&gt;
translator2.translatorActive	&lt;transformBoxTranslatorTranslatorActive resource&gt;
translator3.translatorActive	&lt;transformBoxTranslatorTranslatorActive resource&gt;
translator4.translatorActive	&lt;transformBoxTranslatorTranslatorActive resource&gt;
translator5.translatorActive	&lt;transformBoxTranslatorTranslatorActive resource&gt;
translator6.translatorActive	&lt;transformBoxTranslatorTranslatorActive resource&gt;
translator1.xAxisFeedback	&lt;transformBoxTranslatorXAxisFeedback resource&gt;
translator2.xAxisFeedback	&lt;transformBoxTranslatorXAxisFeedback resource&gt;
translator3.xAxisFeedback	&lt;transformBoxTranslatorXAxisFeedback resource&gt;
translator4.xAxisFeedback	&lt;transformBoxTranslatorXAxisFeedback resource&gt;
translator5.xAxisFeedback	&lt;transformBoxTranslatorXAxisFeedback resource&gt;
translator6.xAxisFeedback	&lt;transformBoxTranslatorXAxisFeedback resource&gt;
translator1.yAxisFeedback	&lt;transformBoxTranslatorYAxisFeedback resource&gt;
translator2.yAxisFeedback	&lt;transformBoxTranslatorYAxisFeedback resource&gt;
translator3.yAxisFeedback	&lt;transformBoxTranslatorYAxisFeedback resource&gt;
translator4.yAxisFeedback	&lt;transformBoxTranslatorYAxisFeedback resource&gt;
translator5.yAxisFeedback	&lt;transformBoxTranslatorYAxisFeedback resource&gt;
translator6.yAxisFeedback	&lt;transformBoxTranslatorYAxisFeedback resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
