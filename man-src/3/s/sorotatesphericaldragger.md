---
title: "SoRotateSphericalDragger(3)"
name: "sorotatesphericaldragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sorotatesphericaldragger/"
description: "SoRotateSphericalDragger – object you can rotate about a spherical surface by dragging with the mouse"
---

<p>SoRotateSphericalDragger – object you can rotate about a spherical surface by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoRotateSphericalDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoRotateSphericalDragger.h&gt;</code></pre><p>Fields from class SoRotateSphericalDragger:</p><p>SoSFRotation rotation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoRotateSphericalDragger:</p><pre><code>SoRotateSphericalDragger()
void setProjector(SbSphereProjector *p)
const SbSphereProjector * getProjector() const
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
<p><b>SoRotateSphericalDragger</b> is a simple dragger that rotates freely in all directions. The feel of the rotation is as if you were rolling a ball. The center of rotation is the origin of the local space, determined by the dragger's location in the scene graph. Transformation nodes placed before it will affect both the dragger and the direction of motion.</p>
<p>This node has a <b>rotation</b> field which always reflects its orientation in local space. If you set the field, the dragger will rotate accordingly. You can also connect fields of other nodes or engines from this one to make them follow the dragger's orientation.</p>
<p>This dragger contains four parts, <i>rotator</i>, <i>rotatorActive</i>, <i>feedback</i>, and <i>feedbackActive</i>.</p>
<p>Each of these is set by default from a resource described in the Dragger Resources section of the online reference page for this class. You can change the parts in any instance of this dragger using <b>setPart()</b>.</p>
<p>You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/rotateSphericalDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoRotateSphericalDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setProjector</b><b>(SbSphereProjector *p)</b> <br/> <br/> <b>const SbSphereProjector *	</b><b></b><b>getProjector</b><b>() const</b> <br/> <br/> Set and get a different sphere projector. See the <b>SbSphereProjector</b> man pages to find out how each kind affects the feel of your dragger's motion. The default uses an <b>SbSpherePlaneProjector</b>.</p>
<p>Passing in NULL will cause the default type of projector to be used. Any projector you pass in will be deleted by this dragger when this dragger is deleted. Note that the center and radius of the sphere are determined by the dragger, based on the origin of the local space and the distance between the initial mouse click and that origin.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>feedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>feedbackActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>rotateSphericalRotator</b> <br/> .in 0n+.5i Part:	rotator <br/> <br/> Appearance:	white sphere made of three intersecting circles. Each circle is in a different plane of local space <br/> <br/> Description:	picking this initiates rotation</p>
<p>.in 0n+.5i Resource:	<b>rotateSphericalRotatorActive</b> <br/> .in 0n+.5i Part:	rotatorActive <br/> <br/> Appearance:	yellow version of rotator <br/> <br/> Description:	displayed while in motion instead of the rotator</p>
<p>.in 0n+.5i Resource:	<b>rotateSphericalFeedback</b> <br/> .in 0n+.5i Part:	feedback <br/> <br/> Appearance:	thin purple 3-D crosshairs at origin <br/> <br/> Description:	shows center of rotation when not moving</p>
<p>.in 0n+.5i Resource:	<b>rotateSphericalFeedbackActive</b> <br/> .in 0n+.5i Part:	feedbackActive <br/> <br/> Appearance:	thin, slightly brighter purple 3-D crosshairs at origin <br/> <br/> Description:	shows center of rotation when moving</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>RotateSphericalDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
rotation	0 0 1  0
callbackList	NULL
rotator	&lt;rotateSphericalRotator resource&gt;
rotatorActive	&lt;rotateSphericalRotatorActive resource&gt;
feedback	&lt;rotateSphericalFeedback resource&gt;
feedbackActive	&lt;rotateSphericalFeedbackActive resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
