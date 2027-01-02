---
title: "SoTranslate2Dragger(3)"
name: "sotranslate2dragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotranslate2dragger/"
description: "SoTranslate2Dragger – object you can translate within a plane by dragging with the mouse"
---

<p>SoTranslate2Dragger – object you can translate within a plane by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoTranslate2Dragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoTranslate2Dragger.h&gt;</code></pre><p>Fields from class SoTranslate2Dragger:</p><p>SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoTranslate2Dragger:</p><pre><code>SoTranslate2Dragger()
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
<p><b>SoTranslate2Dragger</b> is a simple dragger that translates in two dimensions when dragged with the mouse. It moves within the x-y plane of its local space, determined by its location in the scene graph. Transformation nodes placed before it will affect both the dragger and the direction of motion.</p>
<p>Pressing the <b>&lt;Shift&gt;</b> key allows you to constrain motion to either the x axis or the y axis. The direction is determined by your initial mouse gesture after pressing the key. Releasing the key removes the constraint.</p>
<p>This node has a <b>translation</b> field which always reflects its position in local space. If you set the field, the dragger will move accordingly. You can also connect fields of other nodes or engines from this one to make them follow the dragger's motion.</p>
<p>This dragger contains six parts, <i>translator</i>, <i>translatorActive</i>, <i>feedback</i>, <i>feedbackActive</i>, <i>xAxisFeedback</i>, and <i>yAxisFeedback</i>. The last two parts are only displayed during motion, and only when their direction of motion is enabled. (Pressing the <b>&lt;Shift&gt;</b> key and then dragging disables one of the two directions.)</p>
<p>Each of these is set by default from a resource described in the <b>Dragger Resources</b> section of the online reference page for this class. You can change the parts in any instance of this dragger using <b>setPart()</b>.</p>
<p>You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/translate2Dragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTranslate2Dragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>feedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>feedbackActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xAxisFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yAxisFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>translate2Translator</b> <br/> .in 0n+.5i Part:	translator <br/> <br/> Appearance:	pair of white crossing arrows <br/> <br/> Description:	picking this initiates translation</p>
<p>.in 0n+.5i Resource:	<b>translate2TranslatorActive</b> <br/> .in 0n+.5i Part:	translatorActive <br/> <br/> Appearance:	pair of yellow crossing arrows <br/> <br/> Description:	displayed during translation instead of the translator</p>
<p>.in 0n+.5i Resource:	<b>translate2Feedback</b> <br/> .in 0n+.5i Part:	feedback <br/> <br/> Appearance:	empty Separator by default <br/> <br/> Description:	feedback displayed when not moving</p>
<p>.in 0n+.5i Resource:	<b>translate2FeedbackActive</b> <br/> .in 0n+.5i Part:	feedbackActive <br/> <br/> Appearance:	empty Separator by default <br/> <br/> Description:	feedback displayed when moving</p>
<p>.in 0n+.5i Resource:	<b>translate2XAxisFeedback</b> <br/> .in 0n+.5i Part:	xAxisFeedback <br/> <br/> Appearance:	thin purple line <br/> <br/> Description:	Only shown if dragger is moving and the axis is a permissable direction of motion. When pressing &lt;shift&gt;, motion is constrained, and this is displayed only if the primary motion is in the x direction.</p>
<p>.in 0n+.5i Resource:	<b>translate2YAxisFeedback</b> <br/> .in 0n+.5i Part:	yAxisFeedback <br/> <br/> Appearance:	thin purple line <br/> <br/> Description:	Only shown if dragger is moving and the axis is a permissable direction of motion. When pressing &lt;shift&gt;, motion is constrained, and this is displayed only if the primary motion is in the y direction.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Translate2Dragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
callbackList	NULL
translator	&lt;translate2Translator resource&gt;
translatorActive	&lt;translate2TranslatorActive resource&gt;
feedback	&lt;translate2Feedback resource&gt;
feedbackActive	&lt;translate2FeedbackActive resource&gt;
xAxisFeedback	&lt;translate2XAxisFeedback resource&gt;
yAxisFeedback	&lt;translate2YAxisFeedback resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger,</b> <b>SoTransformerDragger, SoTranslate1Dragger</b></p>
