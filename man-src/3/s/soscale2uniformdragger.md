---
title: "SoScale2UniformDragger(3)"
name: "soscale2uniformdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soscale2uniformdragger/"
description: "SoScale2UniformDragger – object you can scale uniformly in two dimensions by dragging with the mouse"
---

<p>SoScale2UniformDragger – object you can scale uniformly in two dimensions by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoScale2UniformDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoScale2UniformDragger.h&gt;</code></pre><p>Fields from class SoScale2UniformDragger:</p><p>SoSFVec3f scaleFactor</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoScale2UniformDragger:</p><pre><code>SoScale2UniformDragger()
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
<p><b>SoScale2UniformDragger</b> is a simple dragger that scales uniformly in the x and y dimensions when dragged within the x-y plane with the mouse. The local space is determined by its location in the scene graph. Transformation nodes placed before it will affect both the dragger and the plane of motion.</p>
<p>This node has a <b>scaleFactor</b> field which always reflects its size in local space. If you set the field, the dragger will change accordingly. You can also connect fields of other nodes or engines from this one to make them follow the dragger's motion.</p>
<p>This dragger contains four parts, <i>scaler</i>, <i>scalerActive</i>, <i>feedback</i>, and <i>feedbackActive</i>.</p>
<p>Each of these is set by default from a resource described in the Dragger Resource section of the online reference page for this class. You can change the parts in any instance of this dragger using <b>setPart()</b>.</p>
<p>You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/scale2UniformDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale factor affecting the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoScale2UniformDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scaler</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scalerActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>feedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>feedbackActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>scale2UniformScaler</b> <br/> .in 0n+.5i Part:	scaler <br/> <br/> Appearance:	white outline of square with photo-corner shapes at vertices. Lies within plane of motion <br/> <br/> Description:	picking this initiates the scaling</p>
<p>.in 0n+.5i Resource:	<b>scale2UniformScalerActive</b> <br/> .in 0n+.5i Part:	scalerActive <br/> <br/> Appearance:	yellow version of scaler, but with an extra yellow surrounding box <br/> <br/> Description:	displayed instead of scaler while in motion</p>
<p>.in 0n+.5i Resource:	<b>scale2UniformFeedback</b> <br/> .in 0n+.5i Part:	feedback <br/> <br/> Appearance:	thin purple 3-D crosshair <br/> <br/> Description:	shows center of scale when still</p>
<p>.in 0n+.5i Resource:	<b>scale2UniformFeedbackActive</b> <br/> .in 0n+.5i Part:	feedbackActive <br/> <br/> Appearance:	thin, slightly brighter purple 3-D crosshair <br/> <br/> Description:	shows center of scale while in motion</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Scale2UniformDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
scaleFactor	1 1 1
callbackList	NULL
scaler	&lt;scale2UniformScaler resource&gt;
scalerActive	&lt;scale2UniformScalerActive resource&gt;
feedback	&lt;scale2UniformFeedback resource&gt;
feedbackActive	&lt;scale2UniformFeedbackActive resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
