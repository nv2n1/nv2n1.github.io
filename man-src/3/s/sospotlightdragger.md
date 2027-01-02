---
title: "SoSpotLightDragger(3)"
name: "sospotlightdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sospotlightdragger/"
description: "SoSpotLightDragger – spotlight shaped dragger that allows you to change position, direction, and width of the beam"
---

<p>SoSpotLightDragger – spotlight shaped dragger that allows you to change position, direction, and width of the beam</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoSpotLightDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoSpotLightDragger.h&gt;</code></pre><p>Fields from class SoSpotLightDragger:</p><p>SoSFRotation rotation SoSFVec3f translation SoSFFloat angle</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoSpotLightDragger:</p><pre><code>SoSpotLightDragger()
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
<p><b>SoSpotLightDragger</b> is a composite dragger. It is shaped like a beam of light emanating from a sun-like ball. An arrow runs along the axis of the beam and extends past the end of the beam.</p>
<p>When you click and drag the beam, it opens and closes with an umbrella-like motion. The angle between the center and edge of the beam is stored in the <b>angle</b> field of this dragger; setting the <b>angle</b> field causes the beam to widen or narrow in response. The spotlight dragger does not use a standard dragger class to execute this motion. More details are given later in this section.</p>
<p>Dragging the arrow rotates it arount the sun, and the beam moves with it. The arrow is an <b>SoRotateSphericalDragger</b> that controls the <b>rotation</b> field. See the reference page for <b>SoDirectionalLightDragger</b>, which works the same way, for details.</p>
<p>The sun-shape can be dragged to translate all three pieces together through 3-space. Its movement controls the <b>translation</b> field and works exactly as described in the reference pages for <b>SoDirectionalLightDragger</b> and <b>SoPointLightDragger</b> (which goes into more detail).</p>
<p><i>Remember:</i> This is <i>not</i> a light source! It just looks like one. If you want to move a light with this dragger, you can do the following:</p>
<p>[a] Use an <b>SoSpotLightManip</b>, which is subclassed from <b>SoLight</b>. It creates an <b>SoSpotLightDragger</b> and uses it as the interface to change the <b>location</b>, <b>direction</b>, and <b>cutOffAngle</b> of its light source (see the <b>SoSpotLightManip</b> man page). The manip also edits the <b>material</b> part of this dragger to match the color of light the manip is producing.</p>
<p>[b] Connect the <b>angle</b> field of this dragger to the <b>cutOffAngle</b> field of an <b>SoSpotLight</b> with a field-to-field connection.</p>
<p>See the <b>SoPointLightDragger</b> and <b>SoDirectionalLightDragger</b> man pages for other ways to control light parameters with the <b>rotation</b> and <b>translation</b> fields.</p>
<p>This class creates its own projector and handles mouse events to do it's own dragging of the beam angle. When the mouse picks a point on the beam, that point is dragged in a circle just like in an <b>SoRotateDiscDragger</b>, but the plane of the disc is re-defined every time a drag is initiated. Imagine placing the metal tip of a compass at the apex of the cone and the pencil tip at the picked point. If you swing an arc through the central axis of the cone, you will be drawing the arc used to drag the beam open and closed.</p>
<p>The beam is opened and closed not by rotating, but by scaling. The dragger scales the beam-cone so that the height and radius change to move the picked point along the circle. Then the <b>angle</b> field is calculated from the height and radius.</p>
<p>You can change the geometry of parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoSpotLightDragger</b> class. They are detailed below in the <b>DRAGGER RESOURCE</b> section. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/spotLightDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the rotating part (an arrow by default).</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>angle</b> <br/> <br/> Angle between center and edge of beam.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSpotLightDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>material</td> <td>Material</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator</td> <td>DragPointDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator</td> <td>RotateSphericalDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>beamPlacement</td> <td>Translation</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>beamScale</td> <td>Scale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>beam</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>beamActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>spotLightBeam</b> <br/> .in 0n+.5i Part:	beam <br/> <br/> Appearance:	wire-frame cone with no <b>SoMaterial</b> node <br/> <br/> Description:	picking this initiates dragging of the beam angle. The beam inherits colors from the <b>material</b> part, just like the stationary version of the sun shape.</p>
<p>.in 0n+.5i Resource:	<b>spotLightBeamActive</b> <br/> .in 0n+.5i Part:	beamActive <br/> <br/> Appearance:	yellow wire-frame cone <br/> <br/> Description:	displayed during dragging of the beam angle.</p>
<p>.in 0n+.5i Resource:	<b>spotLightBeamPlacement</b> <br/> .in 0n+.5i Part:	beamPlacement <br/> <br/> Appearance:	translation of (0,0,-1) <br/> <br/> Description:	This translation node moves the beam parts relative to the rest of the dragger. In this case, moving by (0,0,-1) slides the cone outward along rotator part toward its arrow-head. The distance chosen places the apex of the cone on the surface of the sun shape.</p>
<p>.in 0n+.5i Resource:	<b>spotLightRotatorRotator</b> <br/> .in 0n+.5i Part:	rotator.rotator <br/> <br/> Appearance:	white arrow that goes through the sun <br/> <br/> Description:	picking this begins rotation of the arrow about the sun-shape</p>
<p>.in 0n+.5i Resource:	<b>spotLightRotatorRotatorActive</b> <br/> .in 0n+.5i Part:	rotator.rotatorActive <br/> <br/> Appearance:	yellow arrow that goes through the sun <br/> <br/> Description:	displayed while the arrow is being rotated</p>
<p>.in 0n+.5i Resource:	<b>spotLightRotatorFeedback</b> <br/> .in 0n+.5i Part:	rotator.feedback <br/> <br/> Appearance:	empty Separator <br/> <br/> Description:	this disables display of the axes that a rotateSpherical dragger uses by default</p>
<p>.in 0n+.5i Resource:	<b>spotLightRotatorFeedbackActive</b> <br/> .in 0n+.5i Part:	rotator.feedbackActive <br/> <br/> Appearance:	empty Separator <br/> <br/> Description:	this disables display of the axes that a rotateSpherical dragger uses by default</p>
<p>.in 0n+.5i Resource:	<b>spotLightOverallMaterial</b> <br/> .in 0n+.5i Part:	material <br/> <br/> Appearance:	white. half strength emissive, half strength diffuse <br/> <br/> Description:	sets material for the sun shape when stationary. Resource for the moving sun, spotLightTranslatorPlaneTranslatorActive, contains a yellow material for highlighting.</p>
<p>.in 0n+.5i Resource:	<b>spotLightTranslatorPlaneTranslator</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translator <br/> translator.xzTranslator.translator <br/> translator.xyTranslator.translator <br/> <br/> Appearance:	sun shape with no material <br/> <br/> Description:	picking these parts initiates dragging by the yz, xz, and xy planar draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>spotLightTranslatorPlaneTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translatorActive <br/> translator.xzTranslator.translatorActive <br/> translator.xyTranslator.translatorActive <br/> <br/> Appearance:	yellow sun shape <br/> <br/> Description:	shown during planar dragging in the yz, xz, and xy planes respectively.</p>
<p>.in 0n+.5i Resource:	<b>spotLightTranslatorLineTranslator</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translator <br/> translator.yTranslator.translator <br/> translator.zTranslator.translator <br/> <br/> Appearance:	white cylinder <br/> <br/> Description:	picking these parts initiates dragging in the x, y, and z linear draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>spotLightTranslatorLineTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translatorActive <br/> translator.yTranslator.translatorActive <br/> translator.zTranslator.translatorActive <br/> <br/> Appearance:	yellow cylinder <br/> <br/> Description:	shown during linear dragging in the x, y, and z directions respectively.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SpotLightDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
rotation	0 0 1  0
translation	0 0 0
angle	1
callbackList	NULL
material	&lt;spotLightOverallMaterial resource&gt;
translator	DragPointDragger {
}
rotator	RotateSphericalDragger {
}
beamPlacement	&lt;spotLightBeamPlacement resource&gt;
beamScale	Scale {
    scaleFactor 0.841471 0.841471 0.540302 }
beam	&lt;spotLightBeam resource&gt;
beamActive	&lt;spotLightBeamActive resource&gt;
rotator.rotator	&lt;spotLightRotatorRotator resource&gt;
rotator.rotatorActive	&lt;spotLightRotatorRotatorActive resource&gt;
rotator.feedback	&lt;spotLightRotatorFeedback resource&gt;
rotator.feedbackActive	&lt;spotLightRotatorFeedbackActive resource&gt;
translator.yzTranslator.translator	&lt;spotLightTranslatorPlaneTranslator resource&gt;
translator.xzTranslator.translator	&lt;spotLightTranslatorPlaneTranslator resource&gt;
translator.xyTranslator.translator	&lt;spotLightTranslatorPlaneTranslator resource&gt;
translator.yzTranslator.translatorActive	&lt;spotLightTranslatorPlaneTranslatorActive resource&gt;
translator.xzTranslator.translatorActive	&lt;spotLightTranslatorPlaneTranslatorActive resource&gt;
translator.xyTranslator.translatorActive	&lt;spotLightTranslatorPlaneTranslatorActive resource&gt;
translator.xTranslator.translator	&lt;spotLightTranslatorLineTranslator resource&gt;
translator.yTranslator.translator	&lt;spotLightTranslatorLineTranslator resource&gt;
translator.zTranslator.translator	&lt;spotLightTranslatorLineTranslator resource&gt;
translator.xTranslator.translatorActive	&lt;spotLightTranslatorLineTranslatorActive resource&gt;
translator.yTranslator.translatorActive	&lt;spotLightTranslatorLineTranslatorActive resource&gt;
translator.zTranslator.translatorActive	&lt;spotLightTranslatorLineTranslatorActive resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
