---
title: "SoTabPlaneDragger(3)"
name: "sotabplanedragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotabplanedragger/"
description: "SoTabPlaneDragger – object you can translate or scale within a plane by dragging with the mouse"
---

<p>SoTabPlaneDragger – object you can translate or scale within a plane by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoTabPlaneDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoTabPlaneDragger.h&gt;</code></pre><p>Fields from class SoTabPlaneDragger:</p><p>SoSFVec3f scaleFactor SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoTabPlaneDragger:</p><pre><code>SoTabPlaneDragger()
void adjustScaleTabSize()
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
<p><b>SoTabPlaneDragger</b> is a dragger which allows the user to interactively translate and scale in a plane. It looks like a square white outline with smaller green squares (or <i>tabs</i>) set in the corners and along the center of each edge. Dragging a <b>corner tab</b> scales the dragger in 2D by scaling about the opposite corner. Dragging an <b>edge tab</b> performs 1D scaling about the opposite edge. The rest of the dragger is invisible but pickable; selecting it initiates translation within the plane.</p>
<p>The dragger tries to keep the small tabs a constant size in screen space. Every time a drag begins or ends, the size is recalculated based on the viewing and modeling matrix.</p>
<p>When dragging the translator part, press the <b>&lt;Shift&gt;</b> key and you can constrain motion to either the local <b>x axis</b> or the <b>y axis</b>. The direction is determined by your initial mouse gesture after pressing the key. Releasing the key removes the constraint.</p>
<p>When the translator part drags, the dragger updates its <b>translation</b> field. The various scaling parts cause changes to both the <b>scaleFactor</b> and <b>translation</b> field, since scaling about a point other than the center adds translation to the center of the dragger. If you set the field, the dragger will move accordingly. You can also connect fields of other nodes or engines from this one to make them follow the dragger's motion.</p>
<p>You can not change the shape used to draw the tabs. This part is kept privately and may not be changed; the coordinates for the tabs are edited during <b>adjustScaleTabSize()</b>.</p>
<p>The <b>SoTabPlaneDragger</b> class does contain three other parts you can change: <i>tabPlaneTranslator</i>, <i>tabPlaneScaleTabMaterial</i> and <i>tabPlaneScaleTabHints</i>.</p>
<p>Each of these is set by default from a resource described in the Dragger Resources section of the online reference page for this class. You can change the parts in any instance of this dragger using <b>setPart()</b>.</p>
<p>You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/tabPlaneDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale factor affecting the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTabPlaneDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>adjustScaleTabSize</b><b>()</b> <br/> <br/> Cause the scale tab sizes to be re-adjusted so that they remain a near constant screen space size. This happens automatically upon dragger finish. Call this to adjust the scale tab sizes at other times, for instance after the camera has changed in a viewer finish callback.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scaleTabMaterial</td> <td>Material</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scaleTabHints</td> <td>ShapeHints</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>tabPlaneTranslator</b> <br/> .in 0n+.5i Part:	translator <br/> <br/> Appearance:	Outline of a Square. The region within it is pickable <br/> <br/> Description:	Begins translation within the plane</p>
<p>.in 0n+.5i Resource:	<b>tabPlaneScaleTabMaterial</b> <br/> .in 0n+.5i Part:	scaleTabMaterial <br/> <br/> Appearance:	Green - half diffuse, half emissive. <br/> <br/> Description:	Used as material for scaling tabs.</p>
<p>.in 0n+.5i Resource:	<b>tabPlaneScaleTabHints</b> <br/> .in 0n+.5i Part:	scaleTabHints <br/> <br/> Appearance:	shapeHints node:COUNTERCLOCKWISE/SOLID/CONVEX <br/> <br/> Description:	Property for the tab nodes.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TabPlaneDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
scaleFactor	1 1 1
callbackList	NULL
translator	&lt;tabPlaneTranslator resource&gt;
scaleTabMaterial	&lt;tabPlaneScaleTabMaterial resource&gt;
scaleTabHints	&lt;tabPlaneScaleTabHints resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
