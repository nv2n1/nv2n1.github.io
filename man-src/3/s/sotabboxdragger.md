---
title: "SoTabBoxDragger(3)"
name: "sotabboxdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotabboxdragger/"
description: "SoTabBoxDragger – cubic object you can translate and scale by dragging with the mouse"
---

<p>SoTabBoxDragger – cubic object you can translate and scale by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoTabBoxDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoTabBoxDragger.h&gt;</code></pre><p>Fields from class SoTabBoxDragger:</p><p>SoSFVec3f scaleFactor SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoTabBoxDragger:</p><pre><code>SoTabBoxDragger()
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
<p><b>SoTabBoxDragger</b> is a composite dragger shaped like a box. Inside it are six <b>SoTabPlaneDraggers</b> which the dragger positions and orients to form a cube. The operations available in an <b>SoTabPlaneDragger</b> (translation, 1D scaling and 2D scaling) are available on each face of the cube. Since they each move in their local space, the dragger may be easily translated or scaled in any direction.</p>
<p>As a composite dragger, this class makes sure that when one plane is dragged, the entire box moves together.</p>
<p>As each sub-dragger is moved, the <b>SoTabBoxDragger</b> updates its <b>scaleFactor</b> and <b>translation</b> fields. As with all draggers, if you change a field the dragger will move to match the new settings.</p>
<p><i>Remember:</i> This is <i>not</i> an <b>SoTransform!</b>. If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoTabBoxManip</b>, which is subclassed from <b>SoTransform</b>. It creates one of these draggers and uses it as the interface to change its fields. (see the <b>SoTabBoxManip</b> man page).</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoTabBoxDragger</b> class. They are detailed below in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/tabBoxDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTabBoxDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>adjustScaleTabSize</b><b>()</b> <br/> <br/> Cause the scale tab sizes to be re-adjusted on all 6 <b>SoTabPlaneDragger</b>s so that they remain a near constant screen space size. This happens automatically upon dragger finish. Call this to adjust the scale tab sizes at other times, for instance after the camera has changed in a viewer finish callback.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>tabPlane1</td> <td>TabPlaneDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>tabPlane2</td> <td>TabPlaneDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>tabPlane3</td> <td>TabPlaneDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>tabPlane4</td> <td>TabPlaneDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>tabPlane5</td> <td>TabPlaneDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>tabPlane6</td> <td>TabPlaneDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>boxGeom</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>tabBoxTranslator</b> <br/> .in 0n+.5i Parts:	tabPlane1.translator <br/> tabPlane2.translator <br/> tabPlane3.translator <br/> tabPlane4.translator <br/> tabPlane5.translator <br/> tabPlane6.translator <br/> <br/> Appearance:	Outline of a Square. The region within is pickable <br/> <br/> Description:	Begins translation within the plane. The tabBox places and orients each tabPlane so that these squares form a box.</p>
<p>.in 0n+.5i Resource:	<b>tabBoxScaleTabMaterial</b> <br/> .in 0n+.5i Parts:	tabPlane1.scaleTabMaterial <br/> tabPlane2.scaleTabMaterial <br/> tabPlane3.scaleTabMaterial <br/> tabPlane4.scaleTabMaterial <br/> tabPlane5.scaleTabMaterial <br/> tabPlane6.scaleTabMaterial <br/> <br/> Appearance:	Green - half diffuse, half emissive. <br/> <br/> Description:	Used as material for scaling tabs.</p>
<p>.in 0n+.5i Resource:	<b>tabBoxScaleTabHints</b> <br/> .in 0n+.5i Parts:	tabPlane1.scaleTabHints <br/> tabPlane2.scaleTabHints <br/> tabPlane3.scaleTabHints <br/> tabPlane4.scaleTabHints <br/> tabPlane5.scaleTabHints <br/> tabPlane6.scaleTabHints <br/> <br/> Appearance:	shapeHints node:COUNTERCLOCKWISE/SOLID/CONVEX <br/> <br/> Description:	Property for the tab nodes.</p>
<p>.in 0n+.5i Resource:	<b>tabBoxBoxGeom</b> <br/> .in 0n+.5i Part:	boxGeom <br/> <br/> Appearance:	Unpickable grey outline of a box. <br/> <br/> Description:	Just feedback..</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TabBoxDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
scaleFactor	1 1 1
callbackList	NULL
surroundScale	NULL
tabPlane1	TabPlaneDragger {
}
tabPlane2	TabPlaneDragger {
}
tabPlane3	TabPlaneDragger {
}
tabPlane4	TabPlaneDragger {
}
tabPlane5	TabPlaneDragger {
}
tabPlane6	TabPlaneDragger {
}
boxGeom	&lt;tabBoxBoxGeom resource&gt;
tabPlane1.translator	&lt;tabBoxTranslator resource&gt;
tabPlane2.translator	&lt;tabBoxTranslator resource&gt;
tabPlane3.translator	&lt;tabBoxTranslator resource&gt;
tabPlane4.translator	&lt;tabBoxTranslator resource&gt;
tabPlane5.translator	&lt;tabBoxTranslator resource&gt;
tabPlane6.translator	&lt;tabBoxTranslator resource&gt;
tabPlane1.scaleTabMaterial	&lt;tabBoxScaleTabMaterial resource&gt;
tabPlane2.scaleTabMaterial	&lt;tabBoxScaleTabMaterial resource&gt;
tabPlane3.scaleTabMaterial	&lt;tabBoxScaleTabMaterial resource&gt;
tabPlane4.scaleTabMaterial	&lt;tabBoxScaleTabMaterial resource&gt;
tabPlane5.scaleTabMaterial	&lt;tabBoxScaleTabMaterial resource&gt;
tabPlane6.scaleTabMaterial	&lt;tabBoxScaleTabMaterial resource&gt;
tabPlane1.scaleTabHints	&lt;tabBoxScaleTabHints resource&gt;
tabPlane2.scaleTabHints	&lt;tabBoxScaleTabHints resource&gt;
tabPlane3.scaleTabHints	&lt;tabBoxScaleTabHints resource&gt;
tabPlane4.scaleTabHints	&lt;tabBoxScaleTabHints resource&gt;
tabPlane5.scaleTabHints	&lt;tabBoxScaleTabHints resource&gt;
tabPlane6.scaleTabHints	&lt;tabBoxScaleTabHints resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
