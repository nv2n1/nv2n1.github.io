---
title: "SoDirectionalLightDragger(3)"
name: "sodirectionallightdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodirectionallightdragger/"
description: "SoDirectionalLightDragger – directional icon you rotate and translate by dragging with the mouse"
---

<p>SoDirectionalLightDragger – directional icon you rotate and translate by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoDirectionalLightDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoDirectionalLightDragger.h&gt;</code></pre><p>Fields from class SoDirectionalLightDragger:</p><p>SoSFRotation rotation SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoDirectionalLightDragger:</p><pre><code>SoDirectionalLightDragger()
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
<p><b>SoDirectionalLightDragger</b> is a composite dragger. It looks like a sun with a large arrow coming out of it. The arrow can be rotated about the sun by dragging with the mouse; its orientation is given by the <b>rotation</b> field. You can also drag the sun (and the arrow with it) through 3-space. The location is stored in the <b>translation</b> field.</p>
<p>The dragger uses an <b>SoRotateSphericalDragger</b> for changing the rotation. Instead of using the default spherical geometry, this dragger uses an arrow shape.</p>
<p>The sun is an <b>SoDragPointDragger</b>. Dragging it edits the <b>translation</b> field; conversely, if you change the <b>translation</b> field the sun will move to that new location, bringing the arrow with it. The sun looks and behaves just like the sun in an <b>SoPointLightDragger</b>, as does the <b>material</b> part. See the <b>SoPointLightDragger</b> man page for details.</p>
<p><i>Remember:</i> This is <i>not</i> a light source! It just looks like one. If you want to move a light with this dragger, you can either:</p>
<p>[a] Use an <b>SoDirectionalLightManip</b>, which is subclassed from <b>SoLight</b>. It creates an <b>SoDirectionalLightDragger</b> and uses it as the interface to change the <b>direction</b> of its light source (see the <b>SoDirectionalLightManip</b> man page). The manipulator also edits the <b>material</b> part of this dragger to match the color of light the manipulator is producing. However, the directional light manipulator will ignore the <b>translation</b> field, because a directional light has no location or translation field. So in this case the translation dragger merely allows you to move the physical arrow to wherever you'd like it to be.</p>
<p>[b] Put an <b>SoTransform</b> under an <b>SoTransformSeparator</b>. Add the <b>SoDirectionalLight</b> as the next child. Use a field-to-field connection between the <b>rotation</b> fields of this dragger and the transform node to synchronize the light with this dragger.</p>
<p>[c] Use engines to connect the <b>rotation</b> field of this dragger to the <b>direction</b> field of an <b>SoDirectionalLight</b>. Use the <b>rotation</b> as input to an <b>SoComposeMatrix</b> engine. Then, use an <b>SoTransformVec3f</b> engine to apply that matrix to (0,0,-1), the default light direction.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoDirectionalLightDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/directionalLightDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the rotating part (an arrow by default).</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the origin of the directional light dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoDirectionalLightDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>material</td> <td>Material</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translatorRotInv</td> <td>Rotation</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator</td> <td>DragPointDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator</td> <td>RotateSphericalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>directionalLightRotatorRotator</b> <br/> .in 0n+.5i Part:	rotator.rotator <br/> <br/> Appearance:	white arrow that goes through the sun <br/> <br/> Description:	picking this begins rotation of the arrow about the sun-shape</p>
<p>.in 0n+.5i Resource:	<b>directionalLightRotatorRotatorActive</b> <br/> .in 0n+.5i Part:	rotator.rotatorActive <br/> <br/> Appearance:	yellow arrow that goes through the sun <br/> <br/> Description:	displayed while the arrow is being rotated</p>
<p>.in 0n+.5i Resource:	<b>directionalLightRotatorFeedback</b> <br/> .in 0n+.5i Part:	rotator.feedback <br/> <br/> Appearance:	empty Separator <br/> <br/> Description:	this disables display of the axes that a rotateSpherical dragger uses by default</p>
<p>.in 0n+.5i Resource:	<b>directionalLightRotatorFeedbackActive</b> <br/> .in 0n+.5i Part:	rotator.feedbackActive <br/> <br/> Appearance:	empty Separator <br/> <br/> Description:	this disables display of the axes that a rotateSpherical dragger uses by default</p>
<p>.in 0n+.5i Resource:	<b>directionalLightOverallMaterial</b> <br/> .in 0n+.5i Part:	material <br/> <br/> Appearance:	white. half strength emissive, half strength diffuse <br/> <br/> Description:	sets material for the sun shape when stationary. Resource for the moving sun, directionalLightTranslatorPlaneTranslatorActive, contains a yellow material for highlighting.</p>
<p>.in 0n+.5i Resource:	<b>directionalLightTranslatorPlaneTranslator</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translator <br/> translator.xzTranslator.translator <br/> translator.xyTranslator.translator <br/> <br/> Appearance:	sun shape with no material <br/> <br/> Description:	picking these parts initiates dragging by the yz, xz, and xy planar draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>directionalLightTranslatorPlaneTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translatorActive <br/> translator.xzTranslator.translatorActive <br/> translator.xyTranslator.translatorActive <br/> <br/> Appearance:	yellow sun shape <br/> <br/> Description:	shown during planar dragging in the yz, xz, and xy planes respectively.</p>
<p>.in 0n+.5i Resource:	<b>directionalLightTranslatorLineTranslator</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translator <br/> translator.yTranslator.translator <br/> translator.zTranslator.translator <br/> <br/> Appearance:	white cylinder <br/> <br/> Description:	picking these parts initiates dragging in the x, y, and z linear draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>directionalLightTranslatorLineTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translatorActive <br/> translator.yTranslator.translatorActive <br/> translator.zTranslator.translatorActive <br/> <br/> Appearance:	yellow cylinder <br/> <br/> Description:	shown during linear dragging in the x, y, and z directions respectively.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>DirectionalLightDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
rotation	0 0 1  0
callbackList	NULL
material	&lt;directionalLightOverallMaterial resource&gt;
translatorRotInv	NULL
translator	DragPointDragger {
}
rotator	RotateSphericalDragger {
}
rotator.rotator	&lt;directionalLightRotatorRotator resource&gt;
rotator.rotatorActive	&lt;directionalLightRotatorRotatorActive resource&gt;
rotator.feedback	&lt;directionalLightRotatorFeedback resource&gt;
rotator.feedbackActive	&lt;directionalLightRotatorFeedbackActive resource&gt;
translator.yzTranslator.translator	&lt;directionalLightTranslatorPlaneTranslator resource&gt;
translator.xzTranslator.translator	&lt;directionalLightTranslatorPlaneTranslator resource&gt;
translator.xyTranslator.translator	&lt;directionalLightTranslatorPlaneTranslator resource&gt;
translator.yzTranslator.translatorActive	&lt;directionalLightTranslatorPlaneTranslatorActive resource&gt;
translator.xzTranslator.translatorActive	&lt;directionalLightTranslatorPlaneTranslatorActive resource&gt;
translator.xyTranslator.translatorActive	&lt;directionalLightTranslatorPlaneTranslatorActive resource&gt;
translator.xTranslator.translator	&lt;directionalLightTranslatorLineTranslator resource&gt;
translator.yTranslator.translator	&lt;directionalLightTranslatorLineTranslator resource&gt;
translator.zTranslator.translator	&lt;directionalLightTranslatorLineTranslator resource&gt;
translator.xTranslator.translatorActive	&lt;directionalLightTranslatorLineTranslatorActive resource&gt;
translator.yTranslator.translatorActive	&lt;directionalLightTranslatorLineTranslatorActive resource&gt;
translator.zTranslator.translatorActive	&lt;directionalLightTranslatorLineTranslatorActive resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger, SoScale1Dragger,</b> <b>SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger, SoTranslate1Dragger,</b> <b>SoTranslate2Dragger</b></p>
