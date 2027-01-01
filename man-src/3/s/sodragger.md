---
title: "SoDragger(3)"
name: "sodragger"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodragger/"
description: "SoDragger – base class for nodekits that move in response to click-drag-release mouse events"
---

<p>SoDragger – base class for nodekits that move in response to click-drag-release mouse events</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit &gt; SoDragger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/draggers/SoDragger.h&gt;
typedef void SoDraggerCB(void *userData, SoDragger *dragger)</code></pre><p>Fields from class SoDragger:</p><p>SoSFBool isActive</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoDragger:</p><pre><code>void addStartCallback(SoDraggerCB *f, void *userData = NULL)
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
static float getMinScale()
static const SoNodekitCatalog * getClassNodekitCatalog() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoInteractionKit:</p><pre><code>virtual SbBool setPartAsPath(const SbName &amp;partName, SoPath *surrogatePath )</code></pre><p>Methods from class SoBaseKit:</p><pre><code>virtual const SoNodekitCatalog * getNodekitCatalog() const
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
<p><b>SoDragger</b> is the base class for all nodekits you move by using the mouse to click-drag-and-release. More specifically, they are operated by a start (mouse button 1 pressed over dragger to pick it), followed by dragging (mouse motion events are interpreted by the dragger and result in some form of motion and/or change to a field), followed by finish (mouse up).</p>
<p>Each dragger has a different paradigm for interpreting mouse motion and changing its fields as a result. Draggers map 2D mouse motion into motion of a point on 3D lines, planes, spheres or cylinders. (See the <b>SbProjector</b> reference pages.) Then they react to this motion of a point through 3-space by scaling, translating, or rotating. For example, <b>SoTranslate2Dragger</b> maps mouse motion onto a 3D plane, then translates to follow the cursor as it moves within that plane.</p>
<p>Every dragger has <i>fields</i> that describe its current state. Scaling draggers have a <b>scaleFactor</b> field, rotational draggers have a <b>rotation</b> field, etc. All draggers have the <b>isActive</b> field, defined in this class. It is TRUE while the dragger is being dragged, FALSE otherwise.</p>
<p>Draggers that have only one part to pick and one motion field are called <i>simple draggers</i>. Examples are the <b>SoRotateDiscDragger</b>, <b>SoScale1Dragger</b>, and <b>SoTranslate2Dragger</b>.</p>
<p>Draggers that create assemblies out of other draggers and then orchestrate the motion of the whole assembly are call <i>composite draggers</i>. <b>SoTransformBoxDragger</b> is a composite dragger made entirely of simple draggers. <b>SoDirectionalLightDragger</b> contains both a simple dragger (<b>SoRotateSphericalDragger</b>) and a composite dragger (<b>SoDragPointDragger</b>) When using a composite dragger, the fields of the composite dragger are the ones you should work with. Draggers lower down in the assemblage usually have zeroed out values. For example, when you drag the face of a transformBox, an <b>SoTranslate2Dragger</b>, the transformBox &quot;steals&quot; the translation from the child dragger and transfers it up to the top of the composite dragger, where it effects all pieces of the assemblage.</p>
<p>Draggers always keep their fields up to date, including while they are being dragged. So you can use field-to-field connections and engines to connect dragger values to other parts of your scene graph. Hence draggers can be easily utilized as input devices for mouse-driven 3D interface elements. You can also register value-changed callbacks, which are called whenever any of the fields is changed.</p>
<p>Also, if you set the field of a dragger through some method other than dragging, (by calling <b>setValue()</b>, for example), the dragger's internal <b>SoFieldSensor</b> will sense this and the dragger will move to satisfy that new value.</p>
<p>This makes it easy to constrain draggers to keep their fields within certain limits: if the limit is exceeded, just set it back to the exceeded maximum or minimum. You can do this even as the dragger is in use, by constraining the field value within a value-changed callback that you add with <b>addValueChangedCallback()</b>. In this case, be sure to temporarily disable the other value-changed callbacks using <b>enableValueChangedCallbacks()</b>. Doing this will prevent infinite-looping; changing the value followed by calling the callbacks which change the value ad infinitum.</p>
<p>When you drag a dragger, the dragger only moves itself. Draggers do not change the state or affect objects that follow in the scene graph. For example a dragger does not ever behave like an <b>SoTransform</b> and change the current transformation matrix. Draggers are not transforms, even if they have field names like translation, rotation, scaleFactor. Many draggers, such as <b>SoTrackballDragger</b>, have a corresponding <b>SoTransformManip</b>, in this case <b>SoTrackballManip</b>. The manipulator is a subclass of <b>SoTransform</b>, and affects other objects in the scene; it uses a trackball <i>dragger</i> to provide its user interface. In this way, draggers are employed extensively by manipulators. Callback functions on the dragger allow its employer to be notified of start, motion, finish, and value changes. In all cases, the callback function is passed a pointer to the dragger which initiated the callback. (See the various man pages for more details on specific draggers and manipulators).</p>
<p>All draggers are nodekits. However, draggers do not list their parts in the Parts section of the reference page. Instead, there is a section called Dragger Resources, more suited to describe the parts made available to the programmer. Because of space limitations, the Dragger Resources section only appears in the online versions of the reference pages. Each dragger has some parts you can pick on, and other parts that replace them when they are <i>active</i> or moving. These active parts are often just the same geometry in another color. Draggers also have pieces for displaying feedback. Each of these pieces has a default scene graph, as well as a special function within the dragger. Each part also has a <b>resource name</b>. All this information is contained in the <b>DRAGGER RESOURCES</b> section.</p>
<p>Since draggers are nodekits, you can set the parts in any instance of a dragger using <b>setPart()</b>.</p>
<p>But draggers also give each part a <i>resource name</i>. When a dragger builds a part, it looks in the global dictionary for the node with that <b>resourceName</b>. By putting a new entry in the dictionary, you can override that default. The default part geometries are defined as resources for each class, and each class has a file you can change to alter the defaults. The files are listed in each dragger's man page. You can make your program use different default resources for the parts by copying the listed file from the directory <b>/usr/share/data/draggerDefaults</b> into your own directory, editing the file, and then setting the environment variable <b>SO_DRAGGER_DIR</b> to be a path to that directory.</p> <h2>FIELDS</h2><p><b>SoSFBool	</b><b></b><b>isActive</b> <br/> <br/> TRUE when mouse is down and dragging, else FALSE.</p>
 <h2>METHODS</h2><p><b>void	</b><b></b><b>addStartCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeStartCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> Start callbacks are made after the mouse button 1 goes down and the dragger determines that it has been picked. If it is going to begin dragging, it grabs events and invokes the startCallbacks.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addMotionCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeMotionCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> Motion callbacks are called after each movement of the mouse during dragging.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addFinishCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeFinishCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> Finish callbacks are made after dragging ends and the dragger has stopped grabbing events.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addValueChangedCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> <b>void	</b><b></b><b>removeValueChangedCallback</b><b>(SoDraggerCB *f, void *userData = NULL)</b> <br/> <br/> Value-changed callbacks are made after a dragger changes any of its fields. This does not include changes to the <b>isActive</b> field. See also <b>enableValueChangedCallbacks</b>.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>enableValueChangedCallbacks</b><b>()</b> <br/> <br/> You can temporarily disable a dragger's valueChangedCallbacks. The method returns a value that tells you if callbacks were already enabled. Use this method if you write a valueChanged callback of your own and you change one of the dragger's fields within the callback. (For example, when writing a callback to constrain your dragger). Disable first, then change the field, then re-enable the callbacks (if they were enabled to start with). All this prevents you from entering an infinite loop of changing values, calling callbacks which change values, etc.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setMinGesture</b><b>(int pixels)</b> <br/> <br/> <b>int	</b><b></b><b>getMinGesture</b><b>() const</b> <br/> <br/> Set and get the number of pixels of movement required to initiate a constraint gesture. Default is 8.</p>
<p> <br/> <br/> <b>static void	</b><b></b><b>setMinScale</b><b>(float newMinScale)</b> <br/> <br/> <b>static float	</b><b></b><b>getMinScale</b><b>()</b> <br/> <br/> The smallest scale that any dragger will write. If the user attempts to go below this amount, the dragger will set it to this minimum. Default is .001</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for this class.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Dragger {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
isActive	FALSE
callbackList	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoInteractionKit, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger, SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger,</b> <b>SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger, SoTrackballDragger, SoTransformBoxDragger, SoTransformerDragger,</b> <b>SoTranslate1Dragger, SoTranslate2Dragger</b></p>
