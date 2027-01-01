---
title: "SoInteractionKit(3)"
name: "sointeractionkit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sointeractionkit/"
description: "SoInteractionKit – base class for all interaction nodekit classes"
---

<p>SoInteractionKit – base class for all interaction nodekit classes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoInteractionKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoInteractionKit.h&gt;</code></pre><p>enum CacheEnabled { SoInteractionKit::OFF Never build or use a cache SoInteractionKit::ON Always try to build a cache SoInteractionKit::AUTO Automatic caching }</p><p>Fields from class SoInteractionKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoInteractionKit:</p><pre><code>SoInteractionKit()
virtual SbBool setPartAsPath(const SbName &amp;partName, SoPath *surrogatePath )
static const SoNodekitCatalog * getClassNodekitCatalog() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoBaseKit:</p><pre><code>virtual const SoNodekitCatalog * getNodekitCatalog() const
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
<p>This is the base class for all classes of interaction nodekits. Currently, the only subclass is <b>SoDragger</b>, which reacts to click-drag-release events from the mouse.</p>
<p>This node has four fields corresponding to those of an <b>SoSeparator</b>: They are <b>renderCaching</b>, <b>boundingBoxCaching</b>, <b>renderCulling</b>, and <b>pickCulling</b>. They behave the same here as they do for an <b>SoSeparator</b></p>
<p>The <b>setPartAsPath()</b> method provides support for creating &quot;stand-in&quot; objects for parts in the interaction kit. The &quot;stand-in&quot;, or &quot;surrogate&quot; part, is a path to an object that lies somewhere else in the scene graph.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>renderCaching</b> <br/> <br/> Set render caching mode. Default is <b>AUTO</b>.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>boundingBoxCaching</b> <br/> <br/> Set bounding box caching mode. Default is <b>ON</b>. Setting this value to <b>AUTO</b> is equivalent to <b>ON - automatic culling is not implemented.</b></p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>renderCulling</b> <br/> <br/> Set render culling mode. Default is <b>OFF</b>. Setting this value to <b>AUTO</b> is equivalent to <b>ON - automatic culling is not implemented.</b></p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>pickCulling</b> <br/> <br/> Set pick caching mode. Default is <b>AUTO</b>.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoInteractionKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>setPartAsPath</b><b>(const SbName &amp;partName, SoPath *surrogatePath )</b> <br/> <br/> Sets any public part in the interaction kit as a &quot;surrogate&quot; path instead. The object at the end of the path serves as a stand-in when a pick occurs, and can thus initiate interaction.</p>
<p>Instead of the usual <b>setPart()</b>, which replaces <b>partName</b> with a new node, this will remove the node being used for <b>partName</b> from the scene and remember the <b>surrogatePath</b> you give it. Later, any pick on <b>surrogatePath</b> will be regarded as a pick on <b>partName</b>.</p>
<p>For example, set the <i>XRotator</i> part of an <b>SoTrackballDragger</b> to be the path to an object in the scene. The rest of the trackball will look the same, but the <i>XRotator</i> stripe will disappear. However, click the mouse on the object at the end of <b>surrogatePath</b> and the ball will start to drag in rotation around its X axis.</p>
<p>Note that this is different from setting the part to be the node at the end of the path. When you set the part as a node, a second instance will be drawn in the local space of the interaction kit. When you set it as a path, the object itself is used, not a copy.</p>
<p>The <b>partName</b> may be any part name that follows the nodekit syntax for parts, such as <b>childList[0].shape</b> or <b>rotator.rotatorActive</b>. (See the <b>getPart()</b> method in the <b>SoBaseKit</b> reference page for a complete description.)</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoInteractionKit</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>InteractionKit {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
callbackList	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoBaseKit, SoInteraction, SoNodeKitDetail, SoNodeKitPath, SoNodekitCatalog, SoDragger, SoCenterballDragger, SoDirectionalLightDragger, SoDragPointDragger, SoHandleBoxDragger, SoJackDragger, SoPointLightDragger,</b> <b>SoRotateCylindricalDragger, SoRotateDiscDragger, SoRotateSphericalDragger, SoScale1Dragger, SoScale2Dragger, SoScale2UniformDragger, SoScaleUniformDragger, SoSpotLightDragger, SoTabBoxDragger, SoTabPlaneDragger,</b> <b>SoTrackballDragger, SoTransformBoxDragger, SoTranslate1Dragger, SoTranslate2Dragger</b></p>
