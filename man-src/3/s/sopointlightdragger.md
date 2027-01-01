---
title: "SoPointLightDragger(3)"
name: "sopointlightdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopointlightdragger/"
description: "SoPointLightDragger – sun-shaped icon you can translate in 3D by dragging with the mouse"
---

<p>SoPointLightDragger – sun-shaped icon you can translate in 3D by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoPointLightDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoPointLightDragger.h&gt;</code></pre><p>Fields from class SoPointLightDragger:</p><p>SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoPointLightDragger:</p><pre><code>SoPointLightDragger()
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
<p><b>SoPointLightDragger</b> is a dragger that looks like a point light source, can be translated in three directions, and has a <b>translation</b> field that always reflects its position in local space. The point light dragger also has a special <b>material</b> part which can be used to make it take on the color of a light source.</p>
<p><i>Remember:</i> This is <i>not</i> a light source! It just looks like one. If you want to move a light with this dragger, you can either:</p>
<p>[a] Use an <b>SoPointLightManip</b>, which is subclassed from <b>SoLight</b>. It creates one of these draggers and uses it as the interface to change the <b>location</b> of its light source (see the <b>SoPointLightManip</b> reference page). The manipulator also edits the <b>material</b> part of this dragger to match the color of light the manipulator is producing.</p>
<p>[b] Use a field-to-field connection to connect the <b>location</b> of a light source from this dragger's <b>translation</b> field.</p>
<p>This dragger contains an <b>SoDragPointDragger</b>, which you drag through 3-space using an integrated set of linear and planar draggers. (For detailed information on how to use <b>SoDragPointDragger</b>, see its reference page.) The point light dragger sets the planar translation parts of this dragPoint dragger with a new default that looks like a shining sun emanating rays of light (okay, so use your imagination).</p>
<p>By changing the <b>material</b> part you can change the color of the sun shape, because the default part contains no <b>SoMaterial</b> nodes. This fact enables the <b>SoPointLightManip</b> (not the dragger, the manipulator) to color its dragger to match the color of the light it is emanating. Recall that a point light <i>manip</i> is derived from <b>SoLight</b> and creates a point light <i>dragger</i> to provide an interface and geometrical presence on screen. The manipulator also has a <b>color</b> field; when the light color changes, it changes the <b>material</b> part of its dragger so that they match.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>.</p>
<p>The default part geometries are defined as resources for this <b>SoPointLightDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/pointLightDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPointLightDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>material</td> <td>Material</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator</td> <td>DragPointDragger</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>pointLightOverallMaterial</b> <br/> .in 0n+.5i Part:	material <br/> <br/> Appearance:	white. half strength emissive, half strength diffuse <br/> <br/> Description:	sets material for the sun shape when stationary. Resource for the moving sun, pointLightTranslatorPlaneTranslatorActive, contains a yellow material for highlighting.</p>
<p>.in 0n+.5i Resource:	<b>pointLightTranslatorPlaneTranslator</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translator <br/> translator.xzTranslator.translator <br/> translator.xyTranslator.translator <br/> <br/> Appearance:	sun shape with no material <br/> <br/> Description:	picking these parts initiates dragging by the yz, xz, and xy planar draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>pointLightTranslatorPlaneTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.yzTranslator.translatorActive <br/> translator.xzTranslator.translatorActive <br/> translator.xyTranslator.translatorActive <br/> <br/> Appearance:	yellow sun shape <br/> <br/> Description:	shown during planar dragging in the yz, xz, and xy planes respectively.</p>
<p>.in 0n+.5i Resource:	<b>pointLightTranslatorLineTranslator</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translator <br/> translator.yTranslator.translator <br/> translator.zTranslator.translator <br/> <br/> Appearance:	white cylinder <br/> <br/> Description:	picking these parts initiates dragging in the x, y, and z linear draggers respectively.</p>
<p>.in 0n+.5i Resource:	<b>pointLightTranslatorLineTranslatorActive</b> <br/> .in 0n+.5i Parts:	translator.xTranslator.translatorActive <br/> translator.yTranslator.translatorActive <br/> translator.zTranslator.translatorActive <br/> <br/> Appearance:	yellow cylinder <br/> <br/> Description:	shown during linear dragging in the x, y, and z directions respectively.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>PointLightDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
callbackList	NULL
material	&lt;pointLightOverallMaterial resource&gt;
translator	DragPointDragger {
}
translator.yzTranslator.translator	&lt;pointLightTranslatorPlaneTranslator resource&gt;
translator.xzTranslator.translator	&lt;pointLightTranslatorPlaneTranslator resource&gt;
translator.xyTranslator.translator	&lt;pointLightTranslatorPlaneTranslator resource&gt;
translator.yzTranslator.translatorActive	&lt;pointLightTranslatorPlaneTranslatorActive resource&gt;
translator.xzTranslator.translatorActive	&lt;pointLightTranslatorPlaneTranslatorActive resource&gt;
translator.xyTranslator.translatorActive	&lt;pointLightTranslatorPlaneTranslatorActive resource&gt;
translator.xTranslator.translator	&lt;pointLightTranslatorLineTranslator resource&gt;
translator.yTranslator.translator	&lt;pointLightTranslatorLineTranslator resource&gt;
translator.zTranslator.translator	&lt;pointLightTranslatorLineTranslator resource&gt;
translator.xTranslator.translatorActive	&lt;pointLightTranslatorLineTranslatorActive resource&gt;
translator.yTranslator.translatorActive	&lt;pointLightTranslatorLineTranslatorActive resource&gt;
translator.zTranslator.translatorActive	&lt;pointLightTranslatorLineTranslatorActive resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger,</b> <b>SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
