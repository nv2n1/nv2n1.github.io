---
title: "SoTrackballDragger(3)"
name: "sotrackballdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotrackballdragger/"
description: "SoTrackballDragger – striped ball you can rotate or scale uniformly by dragging with the mouse"
---

<p>SoTrackballDragger – striped ball you can rotate or scale uniformly by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoTrackballDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoTrackballDragger.h&gt;</code></pre><p>Fields from class SoTrackballDragger:</p><p>SoSFVec3f scaleFactor SoSFRotation rotation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoTrackballDragger:</p><pre><code>SoTrackballDragger()
SbBool isAnimationEnabled()
void setAnimationEnabled(SbBool newVal)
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
<p><b>SoTrackballDragger</b> is a ball wrapped in three circular stripes. The stripes are oriented like wheels that spin around the x, y, and z axes. Drag the stripes to rotate the trackball around those axes. You do not have to hit the lines; pick anywhere within the stripe's outline. To rotate the trackball freely in 3 dimensions, click the area between the stripes and then drag. An invisible but pickable sphere initiates this dragging. If the mouse is still moving when you release it, the trackball will continue to spin.</p>
<p>Press the <b>&lt;Control&gt;</b> key to scale the trackball uniformly instead of rotating.</p>
<p>Press the <b>&lt;Shift&gt;</b> key and the <i>user axis</i> appears; this is a draggable axis with an extra stripe around it. Moving the mouse along the surface of the sphere drags the 'pole' of the axis. Release the <b>&lt;Shift&gt;</b> key and the user axis remains; drag the new stripe for constrained rotation around the user axis. To make the user axis disappear, press <b>&lt;Shift&gt;</b> and drag the pole to where two of other stripes intersect. This aligns the user axis with a primary axis, at which point the user axis disappears.</p>
<p>As you drag the trackball, it updates its <b>rotation</b> field, or its <b>scaleFactor</b> field if the <b>&lt;Control&gt;</b> key is down. As with all draggers, if you change the fields the dragger moves in response.</p>
<p><b>Remember:</b> This is <i>not</i> an <b>SoTransform!</b>. If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoTrackballManip</b>, which is subclassed from <b>SoTransform</b>. The manipulator creates one of these draggers and uses it as the interface to edit the manipulator's fields. (see the <b>SoTrackballManip</b> reference page).</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoTrackballDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/trackballDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale of the dragger.</p>
<p> <br/> <br/> <b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTrackballDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isAnimationEnabled</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>setAnimationEnabled</b><b>(SbBool newVal)</b> <br/> <br/> If the mouse is moving while you release it, the trackball will continue to spin afterwards. These two methods will query and set whether this feature is turned on or off. By default, the animation feature is turned on.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>antiSquish</td> <td>AntiSquish</td> <td>--</td> <td style="text-align: center;">no</td> </tr> <tr> <td>rotator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>XRotator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>XRotatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>YRotator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>YRotatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>ZRotator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>ZRotatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>userAxis</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>userAxisActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>userRotator</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>userRotatorActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>trackballRotator</b> <br/> .in 0n+.5i Part:	rotator <br/> <br/> Appearance:	Invisible but pickable sphere <br/> <br/> Description:	Initiates unconstrained 3D rotation. Slightly smaller radius than the stripes, so you must pick between the stripes to use it.</p>
<p>.in 0n+.5i Resource:	<b>trackballRotatorActive</b> <br/> .in 0n+.5i Part:	rotatorActive <br/> <br/> Appearance:	Invisible sphere <br/> <br/> Description:	Displayed during unconstrained 3D rotation.</p>
<p>.in 0n+.5i Resource:	<b>trackballXRotator</b> <br/> .in 0n+.5i Part:	XRotator <br/> <br/> Appearance:	White outline of a stripe aligned with the X axis. <br/> <br/> Description:	Pick this to initiate constrained rotation about the X axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballXRotatorActive</b> <br/> .in 0n+.5i Part:	XRotatorActive <br/> <br/> Appearance:	Yellow version of the regular XRotator <br/> <br/> Description:	Displayed during constrained rotation about the X axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballYRotator</b> <br/> .in 0n+.5i Part:	YRotator <br/> <br/> Appearance:	White outline of a stripe aligned with the Y axis. <br/> <br/> Description:	Pick this to initiate constrained rotation about the Y axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballYRotatorActive</b> <br/> .in 0n+.5i Part:	YRotatorActive <br/> <br/> Appearance:	Yellow version of the regular YRotator <br/> <br/> Description:	Displayed during constrained rotation about the Y axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballZRotator</b> <br/> .in 0n+.5i Part:	ZRotator <br/> <br/> Appearance:	White outline of a stripe aligned with the Z axis. <br/> <br/> Description:	Pick this to initiate constrained rotation about the Z axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballZRotatorActive</b> <br/> .in 0n+.5i Part:	ZRotatorActive <br/> <br/> Appearance:	Yellow version of the regular ZRotator <br/> <br/> Description:	Displayed during constrained rotation about the Z axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballUserAxis</b> <br/> .in 0n+.5i Part:	userAxis <br/> <br/> Appearance:	Thin purple line <br/> <br/> Description:	Displays the user axis. Dragging the <b>userRotator</b> rotates about this line.</p>
<p>.in 0n+.5i Resource:	<b>trackballUserAxisActive</b> <br/> .in 0n+.5i Part:	userAxisActive <br/> <br/> Appearance:	Thin purple line <br/> <br/> Description:	Displays the user axis. Dragging the <b>userRotator</b> rotates about this line.</p>
<p>.in 0n+.5i Resource:	<b>trackballUserRotator</b> <br/> .in 0n+.5i Part:	userRotator <br/> <br/> Appearance:	Transparent green stripe circling the user axis. <br/> <br/> Description:	Pick to initiate constrained rotation about the user axis.</p>
<p>.in 0n+.5i Resource:	<b>trackballUserRotatorActive</b> <br/> .in 0n+.5i Part:	userRotatorActive <br/> <br/> Appearance:	Brighter green version of the regular userRotator <br/> <br/> Description:	Displayed during constrained rotation about the user axis.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TrackballDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
rotation	0 0 1  0
scaleFactor	1 1 1
callbackList	NULL
surroundScale	NULL
antiSquish	AntiSquish {
    sizing LONGEST_DIAGONAL }
rotator	&lt;trackballRotator resource&gt;
rotatorActive	&lt;trackballRotatorActive resource&gt;
XRotator	&lt;trackballXRotator resource&gt;
XRotatorActive	&lt;trackballXRotatorActive resource&gt;
YRotator	&lt;trackballYRotator resource&gt;
YRotatorActive	&lt;trackballYRotatorActive resource&gt;
ZRotator	&lt;trackballZRotator resource&gt;
ZRotatorActive	&lt;trackballZRotatorActive resource&gt;
userAxis	&lt;trackballUserAxis resource&gt;
userAxisActive	&lt;trackballUserAxisActive resource&gt;
userRotator	&lt;trackballUserRotator resource&gt;
userRotatorActive	&lt;trackballUserRotatorActive resource&gt;
}</pre> <h2>NOTE</h2>
<p>Unlike most multi-function draggers, <b>SoTrackballDragger</b> is not a compound dragger made up of other draggers that perform its smaller tasks. This is not because it was inappropriate, but because the trackball was written before implementation of the methods that take care of synchronizing multiple child draggers. The younger <b>SoCenterballDragger</b> is similar in form to the trackball, but the centerball <i>is</i> a compound dragger.</p> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
