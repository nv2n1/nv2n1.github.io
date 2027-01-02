---
title: "SoWrapperKit(3)"
name: "sowrapperkit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sowrapperkit/"
description: "SoWrapperKit – wrapper nodekit class"
---

<p>SoWrapperKit – wrapper nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoSeparatorKit &gt; SoWrapperKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoWrapperKit.h&gt;</code></pre><p>Fields from class SoSeparatorKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoWrapperKit:</p><p>(SoTransform) localTransform (SoSeparator) contents</p><p>Parts from class SoSeparatorKit:</p><p>(SoPickStyle) pickStyle (SoAppearanceKit) appearance (SoUnits) units (SoTransform) transform (SoTexture2Transform) texture2Transform (SoNodeKitListPart) childList</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoWrapperKit:</p><pre><code>SoWrapperKit()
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
<p><b>SoWrapperKit</b> is derived from <b>SoSeparatorKit</b>. It adds the capability to wrap an arbitrary scene graph, (non-nodekit), within an <b>SoSeparatorKit</b>, so that it may be used along with other shape kits in a hierarchy. There are two additional parts included in <b>SoWrapperKit</b>: <i>localTransform</i> and <i>contents</i>.</p>
<p>The part <i>contents</i> is an <b>SoSeparator</b> node beneath which any arbitrary scene graph can be added. This is especially useful for importing scene graphs of unknown structure (non-nodekits) into nodekit format.</p>
<p>Since an <b>SoWrapperKit</b> is a class descended from <b>SoSeparatorKit</b>, it may be put into another <b>SoSeparatorKit</b>'s <i>childList</i>.</p> <h2>PARTS</h2><p><b>(SoTransform)	</b><b></b><b>localTransform</b><b></b> <br/> <br/> This part is an <b>SoTransform</b> node that is used to affect the scene graph defined in <i>contents</i> part. This part is <b>NULL</b> by default and is automatically created if requested.</p>
<p> <br/> <br/> <b>(SoSeparator)	</b><b></b><b>contents</b><b></b> <br/> <br/> This part is an <b>SoSeparator</b> node that contains a user-supplied scene graph. This scene graph can contain any nodes. This part is <b>NULL</b> by default and an <b>SoSeparator</b> is automatically created if the user asks the nodekit to build the part.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoWrapperKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoWrapperKit</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>pickStyle</td> <td>PickStyle</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>appearance</td> <td>AppearanceKit</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>units</td> <td>Units</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>transform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>texture2Transform</td> <td>Texture2Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>childList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>localTransform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>contents</td> <td>Separator</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> <td>childList</td> <td>Separator</td> <td>ShapeKit, SeparatorKit</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>WrapperKit {</b>
renderCaching	AUTO
boundingBoxCaching	AUTO
renderCulling	AUTO
pickCulling	AUTO
callbackList	NULL
pickStyle	NULL
appearance	NULL
units	NULL
transform	NULL
texture2Transform	NULL
childList	NULL
localTransform	NULL
contents	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoCameraKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit</b></p>
