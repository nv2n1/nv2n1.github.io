---
title: "SoCameraKit(3)"
name: "socamerakit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socamerakit/"
description: "SoCameraKit – camera nodekit class"
---

<p>SoCameraKit – camera nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoCameraKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoCameraKit.h&gt;</code></pre><p>Parts from class SoCameraKit:</p><p>(SoTransform) transform (SoCamera) camera</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoCameraKit:</p><pre><code>SoCameraKit()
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
<p>This nodekit class is used to create camera nodes that have a local transformation. <b>SoCameraKit</b> adds two public parts to the basic nodekit: <i>transform</i> and <i>camera</i>.</p>
<p>The <i>camera</i> part is created by default as an <b>SoPerspectiveCamera</b> node, but may later be changed to any subclass of <b>SoCamera</b>.</p>
<p>You can move the camera relative to the rest of the scene by creating and editing the <i>transform</i> part.</p>
<p><b>SoCameraKit</b> also adds a private part, <i>transformGroup</i>, which is of type <b>SoTransformSeparator</b>. The kit uses this part to contain the effect of <i>transform</i> to move only the <i>camera</i>, while allowing the <i>camera</i> to affect the rest of the scene.</p>
<p><b>SoCameraKit</b> is derived from <b>SoBaseKit</b> and thus also includes a <i>callbackList</i> part for adding callback nodes.</p> <h2>PARTS</h2><p><b>(SoTransform)	</b><b></b><b>transform</b><b></b> <br/> <br/> A transform that positions and orients the camera relative to the rest of the scene. Private parts keep the effect of the <i>transform</i> part localized. This part is <b>NULL</b> by default, but may be set to any subclass of <b>SoTransform</b></p>
<p> <br/> <br/> <b>(SoCamera)	</b><b></b><b>camera</b><b></b> <br/> <br/> The camera node for this nodekit. The <i>camera</i> part is created by default as an <b>SoPerspectiveCamera</b> node, but may later be changed to any subclass of <b>SoCamera</b>. (e.g., <b>SoPerspectiveCamera</b>, <b>SoOrthographicCamera</b>).</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCameraKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoCameraKit</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>transform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>camera</td> <td>Camera</td> <td>PerspectiveCamera</td> <td style="text-align: center;">no</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>CameraKit {</b>
callbackList	NULL
transform	NULL
camera	PerspectiveCamera {
}
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit, SoWrapperKit</b></p>
