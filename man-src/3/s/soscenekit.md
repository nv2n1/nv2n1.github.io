---
title: "SoSceneKit(3)"
name: "soscenekit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soscenekit/"
description: "SoSceneKit – scene nodekit class"
---

<p>SoSceneKit – scene nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoSceneKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoSceneKit.h&gt;</code></pre><p>Parts from class SoSceneKit:</p><p>(SoNodeKitListPart) cameraList (SoNodeKitListPart) lightList (SoNodeKitListPart) childList</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoSceneKit:</p><pre><code>SoSceneKit()
static const SoNodekitCatalog * getClassNodekitCatalog() const
int getCameraNumber()
void setCameraNumber(int camNum)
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
<p>This nodekit is used to organize camera, (<b>SoCameraKit</b>), light, (<b>SoLightKit</b>), and object, (<b>SoShapeKit</b>, <b>SoSeparatorKit</b>, and <b>SoWrapperKit</b>) nodekits into a scene. A scene is composed of a list of cameras, a list of lights, and a list of children. There are three parts created by this nodekit: <i>cameraList</i>, <i>lightList</i>, and <i>childList</i>.</p>
<p>The <i>cameraList</i> part is a <i>list part</i> of <b>SoCameraKit</b> nodes. The list itself is an <b>SoNodeKitListPart</b>, and since only one camera can be active at a time, the <i>container</i> of the <i>list part</i> is an <b>SoSwitch</b> node. Use <b>setCameraNumber()</b>, and the scene kit will set the switch to make that camera active.</p>
<p>The <i>lightList</i> part is a list of <b>SoLightKit</b> nodes. The <i>lightList</i> is used to illuminate the objects contained in the <i>childList</i> part.</p>
<p>The <i>childList</i> part contains a set of <b>SoSeparatorKit</b> nodes. You can add any kind of <b>SoSeparatorKit</b> to this list, including <b>SoShapeKit</b> and <b>SoWrapperKit</b>. Since each <b>SoSeparatorKit</b> in turn contains a <i>childList</i>, this part is used to describe a hierarchical scene. (See the reference page for <b>SoSeparatorKit</b>). All members of <i>childList</i> are lit by the lights in <i>lightList</i> and rendered by the active camera in <i>cameraList</i>.</p> <h2>PARTS</h2><p><b>(SoNodeKitListPart)	</b><b></b><b>cameraList</b><b></b> <br/> <br/> This part is an <b>SoNodeKitListPart</b> It has a <i>container</i> that is an <b>SoSwitch</b> node. The list may contain only <b>SoCameraKit</b> nodekits. The active child of the <b>SoSwitch</b> is the <i>active</i> camera. This part is <b>NULL</b> by default, but is automatically created whenever you add a camera, as with <b>setPart(&quot;cameraList[0]&quot;, myNewCamera) </b>.</p>
<p> <br/> <br/> <b>(SoNodeKitListPart)	</b><b></b><b>lightList</b><b></b> <br/> <br/> This part is an <b>SoNodeKitListPart</b> that uses an defines an <b>SoGroup</b> as its <i>container</i> The list may contain only <b>SoLightKit</b> nodekits. Add <b>SoLightKits</b> to this list and they will light the members of the <i>childList</i> of this <b>SoSceneKit</b>. This part is <b>NULL</b> by default, but is automatically created when you add a light.</p>
<p> <br/> <br/> <b>(SoNodeKitListPart)	</b><b></b><b>childList</b><b></b> <br/> <br/> This part is an <b>SoNodeKitListPart</b> that uses an <b>SoGroup</b> for its <i>container</i>. The list may contain only <b>SoSeparatorKit</b> nodekits or nodekits derived from <b>SoSeparatorKit</b> (e.g., <b>SoShapeKit</b> and <b>SoWrapperKit</b>). These children represent the objects in the scene. This part is <b>NULL</b> by default, but is automatically created whenever you add a child to the <i>childList</i>. Also, when asked to build a member of the <i>childList</i>, the scenekit will build an <b>SoShapeKit</b> by default. So if the <i>childList</i> part is NULL, and you call: <b>getPart(&quot;childList[0]&quot;, TRUE) </b>. the scene kit will create the <i>childList</i> and add an <b>SoShapeKit</b> as the new element in the list.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSceneKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoSceneKit</b>.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getCameraNumber</b><b>()</b> <br/> <br/> <b>void	</b><b></b><b>setCameraNumber</b><b>(int camNum)</b> <br/> <br/> Gets and sets current camera index. This index refers to which child is active in the <i>cameraList</i> part (<b>SoSwitch</b> node).</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>cameraList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>lightList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>childList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> <td>cameraList</td> <td>Switch</td> <td>CameraKit</td> </tr> <tr> <td>lightList</td> <td>Group</td> <td>LightKit</td> </tr> <tr> <td>childList</td> <td>Group</td> <td>ShapeKit, SeparatorKit</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SceneKit {</b>
callbackList	NULL
cameraList	NodeKitListPart {
    containerTypeName &quot;Switch&quot;     childTypeNames &quot;CameraKit&quot;     containerNode     Switch {
	whichChild 0 	CameraKit {
	    camera 	    PerspectiveCamera {
	    }
 	}
    }
 }
lightList	NULL
childList	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoCameraKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSeparatorKit, SoShapeKit, SoWrapperKit</b></p>
