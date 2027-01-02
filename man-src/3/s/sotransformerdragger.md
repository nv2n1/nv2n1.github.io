---
title: "SoTransformerDragger(3)"
name: "sotransformerdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotransformerdragger/"
description: "SoTransformerDragger – box-like object you scale, rotate, and translate by dragging with the mouse"
---

<p>SoTransformerDragger – box-like object you scale, rotate, and translate by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoTransformerDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoTransformerDragger.h&gt;</code></pre><p>Fields from class SoTransformerDragger:</p><p>SoSFRotation rotation SoSFVec3f translation SoSFVec3f scaleFactor SoSFFloat minDiscRotDot</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoTransformerDragger:</p><pre><code>SoTransformerDragger()
static const SoNodekitCatalog * getClassNodekitCatalog() const
static SoType getClassTypeId()
static const SoNodekitCatalog * getClassNodekitCatalog() const
static SoType getClassTypeId()
void setColinearThreshold(int newVal )
int getColinearThreshold()
void setLocateHighlighting(SbBool onOff )
SbBool isLocateHighlighting()
void unsquishKnobs()</code></pre><p>Methods from class SoDragger:</p><pre><code>void addStartCallback(SoDraggerCB *f, void *userData = NULL)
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
<p><b>SoTransformerDragger</b> is a dragger shaped like a box. It has small cubes at the corners and small balls sticking out of the middle of each face. Click and drag any face of the box for 2D translation in the plane of that face. Drag any corner-cube to scale the box uniformly. Pick any of the mid-face balls to rotate the whole dragger about its center.</p>
<p>The <b>SoTransformerDragger</b> uses locate highlighting, so you can tell which part you are about to select before pressing the mouse button. By default, the locate highlight color is gold.</p>
<p>Click-drag any <i>face</i> to translate the dragger within the plane of that face. The face you selected will highlight in yellow. While you drag, yellow <i>feedback arrows</i> display the two directions of motion. Press the <b>&lt;Shift&gt;</b> key and the arrows turn orange; you may now pick between these two directions to <i>constrain</i> the motion. The direction you move the cursor in will determine which direction is chosen. Press the <b>&lt;Control&gt;</b> key and the dragger will translate <i>perpendicular</i> to that plane. The <b>translation</b> field is modified as the face is dragged.</p>
<p>Click a <i>corner</i> to scale the dragger. The corner you selected will turn yellow and radial lines will indicate that you may move toward and away from the center of the box. Drag radially and you will perform uniform scale. Press the <b>&lt;Control&gt;</b> key to scale about the opposite corner instead of the center of the box.</p>
<p>To stretch the dragger non-uniformly, press <b>&lt;Shift&gt;</b> when you drag the corner cube. Now you will see three orange arrows indicating that your gesture will determine which direction to choose. Move the cursor and the selected arrow will turn yellow while the others disappear. Now the dragger will stretch only in the direction you selected. Pressing <b>&lt;Control&gt;</b> at the same time as <b>&lt;Shift&gt;</b> allows you to stretch the dragger while keeping the opposite side pinned in place. When you drag a corner, this modifies the <b>scaleFactor</b> and possibly the <b>translation</b> field of the dragger.</p>
<p>Click one of the <i>spherical knobs</i> to rotate the dragger. When you first click, you'll see two orange lines and two purple circles. The purple circles indicate the two ways you can rotate. The orange lines are, once again, the two choices for your mouse gesture. Each line begins you moving around one of the two circles. Once you move the cursor far enough, the selected line turns yellow and you begin rotating the dragger about the selected circle. The other circle and line will disappear.</p>
<p>To perform unconstrained (&quot;free&quot;) rotation, just press <b>&lt;Shift&gt;</b> while you drag the spherical knob. There will be no choices; instead all three purple circles will be displayed, forming a ball that you can roll around. Regardless of how you rotate, dragging the spherical knobs will modify the <b>rotatation</b> field of the dragger. Depending on how it is centered and what transforms precede it in the scene graph, rotation is likely to affect the <b>translation</b> and <b>scaleFactor</b> fields as well.</p>
<p>Pressing the <b>&lt;Control&gt;</b> key will change the center of rotation in both the constrained and unconstrained (<b>&lt;Shift&gt;</b>) case. By default, rotation occurs about the center of the bounding box. With <b>&lt;Control&gt;</b> depressed, rotation occurs about the middle of the opposite side of the bounding box. The purple feedback will change to illustrate this; the feedback circles increase in size and purple crosshairs sprout at the new rotational center.</p>
<p>Ordinarily, the knobs of the dragger are unsquished upon readin from file and when the mouse button is released at the end of a drag. If you want this to happen more often, then you should call the method <b>unsquishKnobs</b>.</p>
<p>As with all draggers, if you change the fields the dragger will move to match the new settings.</p>
<p><b>Remember:</b> This is <i>not</i> an <b>SoTransform!</b>. If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoTransformerManip</b>, which is subclassed from <b>SoTransform</b>. It creates one of these draggers and uses it as the interface to change its fields. (see the <b>SoTransformerManip</b> man page).</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoTransformerDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/transformerDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFRotation	</b><b></b><b>rotation</b> <br/> <br/> Orientation of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale of the dragger.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>minDiscRotDot</b> <br/> <br/> Specifies the minimum dot product between eyeDir and rotPlane normal before switching from record-player-type rotation to rolling-pin-type rotation. This transition is made so that rotations don't get screwy when the circle is edge-on. Lies in range [0-1]. Best to leave this alone.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoTransformerDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setColinearThreshold</b><b>(int newVal )</b> <br/> <br/> <b>int	</b><b></b><b>getColinearThreshold</b><b>()</b> <br/> <br/> When picking a direction for constraining based on gesture, this paramater determines how many pixels must separate two axes before they are regarded as distinct. If they are deemed &quot;the same&quot; then the shorter of the two will be discarded.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setLocateHighlighting</b><b>(SbBool onOff )</b> <br/> <br/> <b>SbBool	</b><b></b><b>isLocateHighlighting</b><b>()</b> <br/> <br/> Controls whether or not locate highlighting is used. Default is TRUE.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>unsquishKnobs</b><b>()</b> <br/> <br/> Tells the dragger to unsquish its rotation and scale knobs during the next traversal. Ordinarily, the knobs are only unsquished upon readin from file and when the mouse button is released at the end of a drag. If you want this to happen more often, then you should call this method.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator1Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator2Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator3Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator4Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator5Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator6Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator1Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator2Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator3Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator4Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator5Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>rotator6Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale1Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale2Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale3Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale4Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale5Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale6Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale7</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale7Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale8</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scale8Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xAxisFeedbackActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xAxisFeedbackSelect</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xCrosshairFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yAxisFeedbackActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yAxisFeedbackSelect</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yCrosshairFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>zAxisFeedbackActive</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>zAxisFeedbackSelect</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>zCrosshairFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translateBoxFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>scaleBoxFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>posXWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>posXRoundWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>posYWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>posYRoundWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>posZWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>posZRoundWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>negXWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>negXRoundWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>negYWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>negYRoundWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>negZWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>negZRoundWallFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>radialFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>xCircleFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>yCircleFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>zCircleFeedback</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>transformerLocateMaterial</b> <br/> .in 0n+.5i Part:	none <br/> <br/> Appearance:	Gold diffuse and emissive color <br/> <br/> Description:	Locate highlight color used for all parts.</p>
<p>.in 0n+.5i Resource:	<b>transformerOverallStyle</b> <br/> .in 0n+.5i Part:	overallStyle <br/> <br/> Appearance:	White Low-Complexity lines <br/> <br/> Description:	If nothing else specified, this is style of the part.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator1</b> <br/> .in 0n+.5i Part:	translator1 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Top face of transformer. Picking this initiates translation in x-z plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator2</b> <br/> .in 0n+.5i Part:	translator2 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Bottom face of transformer. Picking this initiates translation in x-z plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator3</b> <br/> .in 0n+.5i Part:	translator3 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Left face of transformer. Picking this initiates translation in y-z plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator4</b> <br/> .in 0n+.5i Part:	translator4 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Right face of transformer. Picking this initiates translation in y-z plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator5</b> <br/> .in 0n+.5i Part:	translator5 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Front face of transformer. Picking this initiates translation in x-y plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator6</b> <br/> .in 0n+.5i Part:	translator6 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Back face of transformer. Picking this initiates translation in x-y plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator1Active</b> <br/> .in 0n+.5i Part:	translator1Active <br/> <br/> Appearance:	Yellow version of transformerTranslator1 <br/> <br/> Description:	Replaces transformerTranslator1 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator2Active</b> <br/> .in 0n+.5i Part:	translator2Active <br/> <br/> Appearance:	Yellow version of transformerTranslator2 <br/> <br/> Description:	Replaces transformerTranslator2 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator3Active</b> <br/> .in 0n+.5i Part:	translator3Active <br/> <br/> Appearance:	Yellow version of transformerTranslator3 <br/> <br/> Description:	Replaces transformerTranslator3 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator4Active</b> <br/> .in 0n+.5i Part:	translator4Active <br/> <br/> Appearance:	Yellow version of transformerTranslator4 <br/> <br/> Description:	Replaces transformerTranslator4 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator5Active</b> <br/> .in 0n+.5i Part:	translator5Active <br/> <br/> Appearance:	Yellow version of transformerTranslator5 <br/> <br/> Description:	Replaces transformerTranslator5 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslator6Active</b> <br/> .in 0n+.5i Part:	translator6Active <br/> <br/> Appearance:	Yellow version of transformerTranslator6 <br/> <br/> Description:	Replaces transformerTranslator6 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator1</b> <br/> .in 0n+.5i Part:	rotator1 <br/> <br/> Appearance:	Green Sphere at end of a stick <br/> <br/> Description:	Top knob of transformer. Picking this initiates rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator2</b> <br/> .in 0n+.5i Part:	rotator2 <br/> <br/> Appearance:	Green Sphere at end of a stick <br/> <br/> Description:	Bottom knob of transformer. Picking this initiates rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator3</b> <br/> .in 0n+.5i Part:	rotator3 <br/> <br/> Appearance:	Green Sphere at end of a stick <br/> <br/> Description:	Left knob of transformer. Picking this initiates rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator4</b> <br/> .in 0n+.5i Part:	rotator4 <br/> <br/> Appearance:	Green Sphere at end of a stick <br/> <br/> Description:	Right knob of transformer. Picking this initiates rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator5</b> <br/> .in 0n+.5i Part:	rotator5 <br/> <br/> Appearance:	Green Sphere at end of a stick <br/> <br/> Description:	Front knob of transformer. Picking this initiates rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator6</b> <br/> .in 0n+.5i Part:	rotator6 <br/> <br/> Appearance:	Green Sphere at end of a stick <br/> <br/> Description:	Back knob of transformer. Picking this initiates rotation.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator1Active</b> <br/> .in 0n+.5i Part:	rotator1Active <br/> <br/> Appearance:	Yellow version of transformerRotator1 <br/> <br/> Description:	Replaces transformerRotator1 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator2Active</b> <br/> .in 0n+.5i Part:	rotator2Active <br/> <br/> Appearance:	Yellow version of transformerRotator2 <br/> <br/> Description:	Replaces transformerRotator2 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator3Active</b> <br/> .in 0n+.5i Part:	rotator3Active <br/> <br/> Appearance:	Yellow version of transformerRotator3 <br/> <br/> Description:	Replaces transformerRotator3 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator4Active</b> <br/> .in 0n+.5i Part:	rotator4Active <br/> <br/> Appearance:	Yellow version of transformerRotator4 <br/> <br/> Description:	Replaces transformerRotator4 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator5Active</b> <br/> .in 0n+.5i Part:	rotator5Active <br/> <br/> Appearance:	Yellow version of transformerRotator5 <br/> <br/> Description:	Replaces transformerRotator5 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerRotator6Active</b> <br/> .in 0n+.5i Part:	rotator6Active <br/> <br/> Appearance:	Yellow version of transformerRotator6 <br/> <br/> Description:	Replaces transformerRotator6 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale1</b> <br/> .in 0n+.5i Part:	scale1 <br/> <br/> Appearance:	Small white cube in (+x+y+z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale2</b> <br/> .in 0n+.5i Part:	scale2 <br/> <br/> Appearance:	Small white cube in (+x+y-z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale3</b> <br/> .in 0n+.5i Part:	scale3 <br/> <br/> Appearance:	Small white cube in (+x-y+z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale4</b> <br/> .in 0n+.5i Part:	scale4 <br/> <br/> Appearance:	Small white cube in (+x-y-z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale5</b> <br/> .in 0n+.5i Part:	scale5 <br/> <br/> Appearance:	Small white cube in (-x+y+z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale6</b> <br/> .in 0n+.5i Part:	scale6 <br/> <br/> Appearance:	Small white cube in (-x+y-z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale7</b> <br/> .in 0n+.5i Part:	scale7 <br/> <br/> Appearance:	Small white cube in (-x-y+z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale8</b> <br/> .in 0n+.5i Part:	scale8 <br/> <br/> Appearance:	Small white cube in (-x-y-z) corner of transformer <br/> <br/> Description:	Picking this initiates scaling.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale1Active</b> <br/> .in 0n+.5i Part:	scale1Active <br/> <br/> Appearance:	Yellow version of transformerScale1Active <br/> <br/> Description:	Replaces transformerScale1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale2Active</b> <br/> .in 0n+.5i Part:	scale2Active <br/> <br/> Appearance:	Yellow version of transformerScale2Active <br/> <br/> Description:	Replaces transformerScale2Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale3Active</b> <br/> .in 0n+.5i Part:	scale3Active <br/> <br/> Appearance:	Yellow version of transformerScale3Active <br/> <br/> Description:	Replaces transformerScale3Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale4Active</b> <br/> .in 0n+.5i Part:	scale4Active <br/> <br/> Appearance:	Yellow version of transformerScale4Active <br/> <br/> Description:	Replaces transformerScale4Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale5Active</b> <br/> .in 0n+.5i Part:	scale5Active <br/> <br/> Appearance:	Yellow version of transformerScale5Active <br/> <br/> Description:	Replaces transformerScale5Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale6Active</b> <br/> .in 0n+.5i Part:	scale6Active <br/> <br/> Appearance:	Yellow version of transformerScale6Active <br/> <br/> Description:	Replaces transformerScale6Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale7Active</b> <br/> .in 0n+.5i Part:	scale7Active <br/> <br/> Appearance:	Yellow version of transformerScale7Active <br/> <br/> Description:	Replaces transformerScale7Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerScale8Active</b> <br/> .in 0n+.5i Part:	scale8Active <br/> <br/> Appearance:	Yellow version of transformerScale8Active <br/> <br/> Description:	Replaces transformerScale8Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>transformerXAxisFeedbackActive</b> <br/> .in 0n+.5i Part:	xAxisFeedbackActive <br/> <br/> Appearance:	Yellow arrow along X axis <br/> <br/> Description:	Displayed when translating if X direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>transformerXAxisFeedbackSelect</b> <br/> .in 0n+.5i Part:	xAxisFeedbackSelect <br/> <br/> Appearance:	Orange arrow along X axis <br/> <br/> Description:	Displayed when awaiting gesture to pick between X axis and another direction(s).</p>
<p>.in 0n+.5i Resource:	<b>transformerYAxisFeedbackActive</b> <br/> .in 0n+.5i Part:	yAxisFeedbackActive <br/> <br/> Appearance:	Yellow arrow along Y axis <br/> <br/> Description:	Displayed when translating if Y direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>transformerYAxisFeedbackSelect</b> <br/> .in 0n+.5i Part:	yAxisFeedbackSelect <br/> <br/> Appearance:	Orange arrow along Y axis <br/> <br/> Description:	Displayed when awaiting gesture to pick between Y axis and another direction(s).</p>
<p>.in 0n+.5i Resource:	<b>transformerZAxisFeedbackActive</b> <br/> .in 0n+.5i Part:	zAxisFeedbackActive <br/> <br/> Appearance:	Yellow arrow along Z axis <br/> <br/> Description:	Displayed when translating if Z direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>transformerZAxisFeedbackSelect</b> <br/> .in 0n+.5i Part:	zAxisFeedbackSelect <br/> <br/> Appearance:	Orange arrow along Z axis <br/> <br/> Description:	Displayed when awaiting gesture to pick between Z axis and another direction(s).</p>
<p>.in 0n+.5i Resource:	<b>transformerXCrosshairFeedback</b> <br/> .in 0n+.5i Part:	xCrosshairFeedback <br/> <br/> Appearance:	Yellow crossHair in y-z plane <br/> <br/> Description:	Displayed when translating perpendicular to y-z plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerYCrosshairFeedback</b> <br/> .in 0n+.5i Part:	yCrosshairFeedback <br/> <br/> Appearance:	Yellow crossHair in x-z plane <br/> <br/> Description:	Displayed when translating perpendicular to x-z plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerZCrosshairFeedback</b> <br/> .in 0n+.5i Part:	zCrosshairFeedback <br/> <br/> Appearance:	Yellow crossHair in x-y plane <br/> <br/> Description:	Displayed when translating perpendicular to x-y plane.</p>
<p>.in 0n+.5i Resource:	<b>transformerXCircleFeedback</b> <br/> .in 0n+.5i Part:	xCircleFeedback <br/> <br/> Appearance:	Purple Unit Circle about X axis <br/> <br/> Description:	Displayed when rotating about X axis</p>
<p>.in 0n+.5i Resource:	<b>transformerYCircleFeedback</b> <br/> .in 0n+.5i Part:	yCircleFeedback <br/> <br/> Appearance:	Purple Unit Circle about Y axis <br/> <br/> Description:	Displayed when rotating about Y axis</p>
<p>.in 0n+.5i Resource:	<b>transformerZCircleFeedback</b> <br/> .in 0n+.5i Part:	zCircleFeedback <br/> <br/> Appearance:	Purple Unit Circle about Z axis <br/> <br/> Description:	Displayed when rotating about Z axis</p>
<p>.in 0n+.5i Resource:	<b>transformerRadialFeedback</b> <br/> .in 0n+.5i Part:	radialFeedback <br/> <br/> Appearance:	Purple Rays emanating from center through corners <br/> <br/> Description:	Displayed when scaling uniformly about center.</p>
<p>.in 0n+.5i Resource:	<b>transformerTranslateBoxFeedback</b> <br/> .in 0n+.5i Part:	translateBoxFeedback <br/> <br/> Appearance:	Purple Box with one bright yellow side <br/> <br/> Description:	Displayed when translating. Automatically oriented so yellow side matches selected face.</p>
<p>.in 0n+.5i Resource:	<b>transformerPosXWallFeedback</b> <br/> .in 0n+.5i Part:	posXWallFeedback <br/> <br/> Appearance:	Purple Plane along Right side of transformer <br/> <br/> Description:	Displayed when &lt;Control&gt; scaling and keeping right side fixed.</p>
<p>.in 0n+.5i Resource:	<b>transformerPosYWallFeedback</b> <br/> .in 0n+.5i Part:	posYWallFeedback <br/> <br/> Appearance:	Purple Plane along Top side of transformer <br/> <br/> Description:	Displayed when &lt;Control&gt; scaling and keeping top side fixed.</p>
<p>.in 0n+.5i Resource:	<b>transformerPosZWallFeedback</b> <br/> .in 0n+.5i Part:	posZWallFeedback <br/> <br/> Appearance:	Purple Plane along Front side of transformer <br/> <br/> Description:	Displayed when &lt;Control&gt; scaling and keeping front side fixed.</p>
<p>.in 0n+.5i Resource:	<b>transformerNegXWallFeedback</b> <br/> .in 0n+.5i Part:	negXWallFeedback <br/> <br/> Appearance:	Purple Plane along Left side of transformer <br/> <br/> Description:	Displayed when &lt;Control&gt; scaling and keeping left side fixed.</p>
<p>.in 0n+.5i Resource:	<b>transformerNegYWallFeedback</b> <br/> .in 0n+.5i Part:	negYWallFeedback <br/> <br/> Appearance:	Purple Plane along Bottom side of transformer <br/> <br/> Description:	Displayed when &lt;Control&gt; scaling and keeping bottom side fixed.</p>
<p>.in 0n+.5i Resource:	<b>transformerNegZWallFeedback</b> <br/> .in 0n+.5i Part:	negZWallFeedback <br/> <br/> Appearance:	Purple Plane along Back side of transformer <br/> <br/> Description:	Displayed when &lt;Control&gt; scaling and keeping back side fixed.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>TransformerDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
scaleFactor	1 1 1
rotation	0 0 1  0
minDiscRotDot	0.025
callbackList	NULL
surroundScale	NULL
translator1	&lt;transformerTranslator1 resource&gt;
translator1Active	&lt;transformerTranslator1Active resource&gt;
translator2	&lt;transformerTranslator2 resource&gt;
translator2Active	&lt;transformerTranslator2Active resource&gt;
translator3	&lt;transformerTranslator3 resource&gt;
translator3Active	&lt;transformerTranslator3Active resource&gt;
translator4	&lt;transformerTranslator4 resource&gt;
translator4Active	&lt;transformerTranslator4Active resource&gt;
translator5	&lt;transformerTranslator5 resource&gt;
translator5Active	&lt;transformerTranslator5Active resource&gt;
translator6	&lt;transformerTranslator6 resource&gt;
translator6Active	&lt;transformerTranslator6Active resource&gt;
rotator1	&lt;transformerRotator1 resource&gt;
rotator1Active	&lt;transformerRotator1Active resource&gt;
rotator2	&lt;transformerRotator2 resource&gt;
rotator2Active	&lt;transformerRotator2Active resource&gt;
rotator3	&lt;transformerRotator3 resource&gt;
rotator3Active	&lt;transformerRotator3Active resource&gt;
rotator4	&lt;transformerRotator4 resource&gt;
rotator4Active	&lt;transformerRotator4Active resource&gt;
rotator5	&lt;transformerRotator5 resource&gt;
rotator5Active	&lt;transformerRotator5Active resource&gt;
rotator6	&lt;transformerRotator6 resource&gt;
rotator6Active	&lt;transformerRotator6Active resource&gt;
scale1	&lt;transformerScale1 resource&gt;
scale1Active	&lt;transformerScale1Active resource&gt;
scale2	&lt;transformerScale2 resource&gt;
scale2Active	&lt;transformerScale2Active resource&gt;
scale3	&lt;transformerScale3 resource&gt;
scale3Active	&lt;transformerScale3Active resource&gt;
scale4	&lt;transformerScale4 resource&gt;
scale4Active	&lt;transformerScale4Active resource&gt;
scale5	&lt;transformerScale5 resource&gt;
scale5Active	&lt;transformerScale5Active resource&gt;
scale6	&lt;transformerScale6 resource&gt;
scale6Active	&lt;transformerScale6Active resource&gt;
scale7	&lt;transformerScale7 resource&gt;
scale7Active	&lt;transformerScale7Active resource&gt;
scale8	&lt;transformerScale8 resource&gt;
scale8Active	&lt;transformerScale8Active resource&gt;
xAxisFeedbackActive	&lt;transformerXAxisFeedbackActive resource&gt;
xAxisFeedbackSelect	&lt;transformerXAxisFeedbackSelect resource&gt;
xCrosshairFeedback	&lt;transformerXCrosshairFeedback resource&gt;
yAxisFeedbackActive	&lt;transformerYAxisFeedbackActive resource&gt;
yAxisFeedbackSelect	&lt;transformerYAxisFeedbackSelect resource&gt;
yCrosshairFeedback	&lt;transformerYCrosshairFeedback resource&gt;
zAxisFeedbackActive	&lt;transformerZAxisFeedbackActive resource&gt;
zAxisFeedbackSelect	&lt;transformerZAxisFeedbackSelect resource&gt;
zCrosshairFeedback	&lt;transformerZCrosshairFeedback resource&gt;
translateBoxFeedback	&lt;transformerTranslateBoxFeedback resource&gt;
scaleBoxFeedback	&lt;transformerScaleBoxFeedback resource&gt;
posXWallFeedback	&lt;transformerPosXWallFeedback resource&gt;
posXRoundWallFeedback	&lt;transformerPosXRoundWallFeedback resource&gt;
posYWallFeedback	&lt;transformerPosYWallFeedback resource&gt;
posYRoundWallFeedback	&lt;transformerPosYRoundWallFeedback resource&gt;
posZWallFeedback	&lt;transformerPosZWallFeedback resource&gt;
posZRoundWallFeedback	&lt;transformerPosZRoundWallFeedback resource&gt;
negXWallFeedback	&lt;transformerNegXWallFeedback resource&gt;
negXRoundWallFeedback	&lt;transformerNegXRoundWallFeedback resource&gt;
negYWallFeedback	&lt;transformerNegYWallFeedback resource&gt;
negYRoundWallFeedback	&lt;transformerNegYRoundWallFeedback resource&gt;
negZWallFeedback	&lt;transformerNegZWallFeedback resource&gt;
negZRoundWallFeedback	&lt;transformerNegZRoundWallFeedback resource&gt;
radialFeedback	&lt;transformerRadialFeedback resource&gt;
xCircleFeedback	&lt;transformerXCircleFeedback resource&gt;
yCircleFeedback	&lt;transformerYCircleFeedback resource&gt;
zCircleFeedback	&lt;transformerZCircleFeedback resource&gt;
none	&lt;transformerLocateMaterial resource&gt;
}</pre> <h2>SEE ALSO</h2>
<p><b>SoDragger, SoInteractionKit, SoLocateHighlight, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger,</b> <b>SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
