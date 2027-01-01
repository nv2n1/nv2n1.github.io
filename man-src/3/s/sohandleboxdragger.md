---
title: "SoHandleBoxDragger(3)"
name: "sohandleboxdragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sohandleboxdragger/"
description: "SoHandleBoxDragger – box you can scale, stretch and translate by dragging with the mouse"
---

<p>SoHandleBoxDragger – box you can scale, stretch and translate by dragging with the mouse</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger &gt; SoHandleBoxDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoHandleBoxDragger.h&gt;</code></pre><p>Fields from class SoHandleBoxDragger:</p><p>SoSFVec3f scaleFactor SoSFVec3f translation</p><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoHandleBoxDragger:</p><pre><code>SoHandleBoxDragger()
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
<p><b>SoHandleBoxDragger</b> is a dragger shaped like a wireframe box with small <i>corner cubes</i> mounted on each corner. Click and drag any of these cubes to scale the box uniformly. Six other <i>center cubes</i> are centered on the sides of the box; white lines connect them to the center of the dragger. Drag one of the center cubes along its line to stretch the box in that direction. Dragging a face of the box translates the dragger within that plane.</p>
<p>While you drag a face of the box, purple <i>feedback arrows</i> display the possible directions of motion. Press the <b>&lt;Shift&gt;</b> key to <i>constrain</i> the motion to one of the two major directions in the plane. The constraint direction is chosen based on the next user gesture. Press the <b>&lt;Control&gt;</b> key and the dragger will translate <i>perpendicular</i> to that plane. The <b>translation</b> field is modified as the face is dragged.</p>
<p>By default, dragging any of the small cubes scales about the center of the object. Pressing the <b>&lt;Control&gt;</b> key changes this: A corner cube will scale about its opposite corner. A center cube will scale about the center of its opposite face. Dragging one of the small cubes will usually result in changes to both the <b>scaleFactor</b> and <b>translation</b> fields. This is because any scale about a point other than the origin has a translation element.</p>
<p>As with all draggers, if you change the fields the dragger will move to match the new settings.</p>
<p><i>Remember:</i> This is <i>not</i> an <b>SoTransform!</b>. If you want to move other objects with this dragger, you can either:</p>
<p>[a] Use an <b>SoHandleBoxManip</b>, which is subclassed from <b>SoTransform</b>. It creates one of these draggers and uses it as the interface to change its fields. (see the <b>SoHandleBoxManip</b> reference page).</p>
<p>[b] Use field-to-field connections to connect the fields of this dragger to those of any <b>SoTransformation</b> node.</p>
<p>You can change the parts in any instance of this dragger using <b>setPart()</b>. The default part geometries are defined as resources for this <b>SoHandleBoxDragger</b> class. They are detailed in the Dragger Resources section of the online reference page for this class. You can make your program use different default resources for the parts by copying the file <b>/usr/share/data/draggerDefaults/handleBoxDragger.iv</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFVec3f	</b><b></b><b>scaleFactor</b> <br/> <br/> Scale of the dragger.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>translation</b> <br/> <br/> Position of the dragger.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoHandleBoxDragger</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>surroundScale</td> <td>SurroundScale</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator1Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator2Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator3Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator4Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator5Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>translator6Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder1Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder2Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder3Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder4Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder5Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>extruder6Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform1Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform2Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform3Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform4Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform5Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform6Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform7</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform7Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform8</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>uniform8Active</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>arrow1</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>arrow2</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>arrow3</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>arrow4</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>arrow5</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>arrow6</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>DRAGGER RESOURCES</h2>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator1</b> <br/> .in 0n+.5i Part:	translator1 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Top face of handleBox. Picking this initiates scaling in x-z plane.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator2</b> <br/> .in 0n+.5i Part:	translator2 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Bottom face of handleBox. Picking this initiates scaling in x-z plane.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator3</b> <br/> .in 0n+.5i Part:	translator3 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Left face of handleBox. Picking this initiates scaling in y-z plane.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator4</b> <br/> .in 0n+.5i Part:	translator4 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Right face of handleBox. Picking this initiates scaling in y-z plane.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator5</b> <br/> .in 0n+.5i Part:	translator5 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Front face of handleBox. Picking this initiates scaling in x-y plane.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator6</b> <br/> .in 0n+.5i Part:	translator6 <br/> <br/> Appearance:	White Line-Style Square <br/> <br/> Description:	Back face of handleBox. Picking this initiates scaling in x-y plane.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator1Active</b> <br/> .in 0n+.5i Part:	translator1Active <br/> <br/> Appearance:	Yellow version of handleBoxTranslator1 <br/> <br/> Description:	Replaces handleBoxTranslator1 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator2Active</b> <br/> .in 0n+.5i Part:	translator2Active <br/> <br/> Appearance:	Yellow version of handleBoxTranslator2 <br/> <br/> Description:	Replaces handleBoxTranslator2 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator3Active</b> <br/> .in 0n+.5i Part:	translator3Active <br/> <br/> Appearance:	Yellow version of handleBoxTranslator3 <br/> <br/> Description:	Replaces handleBoxTranslator3 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator4Active</b> <br/> .in 0n+.5i Part:	translator4Active <br/> <br/> Appearance:	Yellow version of handleBoxTranslator4 <br/> <br/> Description:	Replaces handleBoxTranslator4 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator5Active</b> <br/> .in 0n+.5i Part:	translator5Active <br/> <br/> Appearance:	Yellow version of handleBoxTranslator5 <br/> <br/> Description:	Replaces handleBoxTranslator5 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxTranslator6Active</b> <br/> .in 0n+.5i Part:	translator6Active <br/> <br/> Appearance:	Yellow version of handleBoxTranslator6 <br/> <br/> Description:	Replaces handleBoxTranslator6 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder1</b> <br/> .in 0n+.5i Part:	extruder1 <br/> <br/> Appearance:	Small white cube at (0,1.25,0) with line to origin <br/> <br/> Description:	Selecting this part initiates 1-D scaling along Y axis.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder2</b> <br/> .in 0n+.5i Part:	extruder2 <br/> <br/> Appearance:	Small white cube at (0,-1.25,0) with line to origin <br/> <br/> Description:	Selecting this part initiates 1-D scaling along Y axis.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder3</b> <br/> .in 0n+.5i Part:	extruder3 <br/> <br/> Appearance:	Small white cube at (-1.25,0,0) with line to origin <br/> <br/> Description:	Selecting this part initiates 1-D scaling along X axis.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder4</b> <br/> .in 0n+.5i Part:	extruder4 <br/> <br/> Appearance:	Small white cube at (1.25,0,0) with line to origin <br/> <br/> Description:	Selecting this part initiates 1-D scaling along X axis.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder5</b> <br/> .in 0n+.5i Part:	extruder5 <br/> <br/> Appearance:	Small white cube at (0,0,1.25) with line to origin <br/> <br/> Description:	Selecting this part initiates 1-D scaling along Z axis.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder6</b> <br/> .in 0n+.5i Part:	extruder6 <br/> <br/> Appearance:	Small white cube at (0,0,-1.25) with line to origin <br/> <br/> Description:	Selecting this part initiates 1-D scaling along Z axis.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder1Active</b> <br/> .in 0n+.5i Part:	extruder1Active <br/> <br/> Appearance:	Yellow version of handleBoxExtruder1 <br/> <br/> Description:	Replaces handleBoxExtruder1 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder2Active</b> <br/> .in 0n+.5i Part:	extruder2Active <br/> <br/> Appearance:	Yellow version of handleBoxExtruder1 <br/> <br/> Description:	Replaces handleBoxExtruder1 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder3Active</b> <br/> .in 0n+.5i Part:	extruder3Active <br/> <br/> Appearance:	Yellow version of handleBoxExtruder3 <br/> <br/> Description:	Replaces handleBoxExtruder3 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder4Active</b> <br/> .in 0n+.5i Part:	extruder4Active <br/> <br/> Appearance:	Yellow version of handleBoxExtruder4 <br/> <br/> Description:	Replaces handleBoxExtruder4 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder5Active</b> <br/> .in 0n+.5i Part:	extruder5Active <br/> <br/> Appearance:	Yellow version of handleBoxExtruder5 <br/> <br/> Description:	Replaces handleBoxExtruder5 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxExtruder6Active</b> <br/> .in 0n+.5i Part:	extruder6Active <br/> <br/> Appearance:	Yellow version of handleBoxExtruder6 <br/> <br/> Description:	Replaces handleBoxExtruder6 during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform1</b> <br/> .in 0n+.5i Part:	uniform1 <br/> <br/> Appearance:	Small white cube in (+x+y+z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform2</b> <br/> .in 0n+.5i Part:	uniform2 <br/> <br/> Appearance:	Small white cube in (+x+y-z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform3</b> <br/> .in 0n+.5i Part:	uniform3 <br/> <br/> Appearance:	Small white cube in (+x-y+z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform4</b> <br/> .in 0n+.5i Part:	uniform4 <br/> <br/> Appearance:	Small white cube in (+x-y-z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform5</b> <br/> .in 0n+.5i Part:	uniform5 <br/> <br/> Appearance:	Small white cube in (-x+y+z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform6</b> <br/> .in 0n+.5i Part:	uniform6 <br/> <br/> Appearance:	Small white cube in (-x+y-z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform7</b> <br/> .in 0n+.5i Part:	uniform7 <br/> <br/> Appearance:	Small white cube in (-x-y+z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform8</b> <br/> .in 0n+.5i Part:	uniform8 <br/> <br/> Appearance:	Small white cube in (-x-y-z) corner of handleBox <br/> <br/> Description:	Picking this initiates uniform scaling.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform1Active</b> <br/> .in 0n+.5i Part:	uniform1Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform2Active</b> <br/> .in 0n+.5i Part:	uniform2Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform3Active</b> <br/> .in 0n+.5i Part:	uniform3Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform4Active</b> <br/> .in 0n+.5i Part:	uniform4Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform5Active</b> <br/> .in 0n+.5i Part:	uniform5Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform6Active</b> <br/> .in 0n+.5i Part:	uniform6Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform7Active</b> <br/> .in 0n+.5i Part:	uniform7Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxUniform8Active</b> <br/> .in 0n+.5i Part:	uniform8Active <br/> <br/> Appearance:	Yellow version of handleBoxUniform1Active <br/> <br/> Description:	Replaces handleBoxUniform1Active during dragging.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxArrow1</b> <br/> .in 0n+.5i Part:	arrow1 <br/> <br/> Appearance:	Purple Arrow, pointing up <br/> <br/> Description:	Displayed when translating if Y direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxArrow2</b> <br/> .in 0n+.5i Part:	arrow2 <br/> <br/> Appearance:	Purple Arrow, pointing down <br/> <br/> Description:	Displayed when translating if Y direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxArrow3</b> <br/> .in 0n+.5i Part:	arrow3 <br/> <br/> Appearance:	Purple Arrow, pointing left <br/> <br/> Description:	Displayed when translating if X direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxArrow4</b> <br/> .in 0n+.5i Part:	arrow4 <br/> <br/> Appearance:	Purple Arrow, pointing right <br/> <br/> Description:	Displayed when translating if X direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxArrow5</b> <br/> .in 0n+.5i Part:	arrow5 <br/> <br/> Appearance:	Purple Arrow, pointing forward <br/> <br/> Description:	Displayed when translating if Z direction is permitted.</p>
<p>.in 0n+.5i Resource:	<b>handleBoxArrow6</b> <br/> .in 0n+.5i Part:	arrow6 <br/> <br/> Appearance:	Purple Arrow, pointing backward <br/> <br/> Description:	Displayed when translating if Z direction is permitted.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>HandleBoxDragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
translation	0 0 0
scaleFactor	1 1 1
callbackList	NULL
surroundScale	NULL
translator1	&lt;handleBoxTranslator1 resource&gt;
translator1Active	&lt;handleBoxTranslator1Active resource&gt;
translator2	&lt;handleBoxTranslator2 resource&gt;
translator2Active	&lt;handleBoxTranslator2Active resource&gt;
translator3	&lt;handleBoxTranslator3 resource&gt;
translator3Active	&lt;handleBoxTranslator3Active resource&gt;
translator4	&lt;handleBoxTranslator4 resource&gt;
translator4Active	&lt;handleBoxTranslator4Active resource&gt;
translator5	&lt;handleBoxTranslator5 resource&gt;
translator5Active	&lt;handleBoxTranslator5Active resource&gt;
translator6	&lt;handleBoxTranslator6 resource&gt;
translator6Active	&lt;handleBoxTranslator6Active resource&gt;
extruder1	&lt;handleBoxExtruder1 resource&gt;
extruder1Active	&lt;handleBoxExtruder1Active resource&gt;
extruder2	&lt;handleBoxExtruder2 resource&gt;
extruder2Active	&lt;handleBoxExtruder2Active resource&gt;
extruder3	&lt;handleBoxExtruder3 resource&gt;
extruder3Active	&lt;handleBoxExtruder3Active resource&gt;
extruder4	&lt;handleBoxExtruder4 resource&gt;
extruder4Active	&lt;handleBoxExtruder4Active resource&gt;
extruder5	&lt;handleBoxExtruder5 resource&gt;
extruder5Active	&lt;handleBoxExtruder5Active resource&gt;
extruder6	&lt;handleBoxExtruder6 resource&gt;
extruder6Active	&lt;handleBoxExtruder6Active resource&gt;
uniform1	&lt;handleBoxUniform1 resource&gt;
uniform1Active	&lt;handleBoxUniform1Active resource&gt;
uniform2	&lt;handleBoxUniform2 resource&gt;
uniform2Active	&lt;handleBoxUniform2Active resource&gt;
uniform3	&lt;handleBoxUniform3 resource&gt;
uniform3Active	&lt;handleBoxUniform3Active resource&gt;
uniform4	&lt;handleBoxUniform4 resource&gt;
uniform4Active	&lt;handleBoxUniform4Active resource&gt;
uniform5	&lt;handleBoxUniform5 resource&gt;
uniform5Active	&lt;handleBoxUniform5Active resource&gt;
uniform6	&lt;handleBoxUniform6 resource&gt;
uniform6Active	&lt;handleBoxUniform6Active resource&gt;
uniform7	&lt;handleBoxUniform7 resource&gt;
uniform7Active	&lt;handleBoxUniform7Active resource&gt;
uniform8	&lt;handleBoxUniform8 resource&gt;
uniform8Active	&lt;handleBoxUniform8Active resource&gt;
arrow1	&lt;handleBoxArrow1 resource&gt;
arrow2	&lt;handleBoxArrow2 resource&gt;
arrow3	&lt;handleBoxArrow3 resource&gt;
arrow4	&lt;handleBoxArrow4 resource&gt;
arrow5	&lt;handleBoxArrow5 resource&gt;
arrow6	&lt;handleBoxArrow6 resource&gt;
}</pre> <h2>NOTE</h2>
<p>Unlike most multi-function draggers, <b>SoHandleBoxDragger</b> is not a compound dragger made up of other draggers that perform its smaller tasks. This is not because it was inappropriate, but because was written before implementation of the methods that synchronize multiple child draggers. The younger <b>SoTransformBoxDragger</b> has similarities to the handle box dragger, but the transform box dragger <i>is</i> a compound dragger.</p> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger,</b> <b>SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
