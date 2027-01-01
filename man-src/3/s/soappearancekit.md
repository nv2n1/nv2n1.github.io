---
title: "SoAppearanceKit(3)"
name: "soappearancekit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soappearancekit/"
description: "SoAppearanceKit – appearance nodekit class"
---

<p>SoAppearanceKit – appearance nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoAppearanceKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoAppearanceKit.h&gt;</code></pre><p>Parts from class SoAppearanceKit:</p><p>(SoLightModel) lightModel (SoEnvironment) environment (SoDrawStyle) drawStyle (SoMaterial) material (SoComplexity) complexity (SoTexture2) texture2 (SoFont) font</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoAppearanceKit:</p><pre><code>SoAppearanceKit()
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
<p>The <b>SoAppearanceKit</b> is used to create a group of property nodes that will be used to affect subsequent <i>shape</i> nodes or nodekits in the scene graph.</p>
<p>This nodekit defines seven new parts: <i>lightModel</i>, <i>environment</i>, <i>drawStyle</i>, <i>material</i>, <i>complexity</i>, <i>texture2</i>, and <i>font</i>. Note that it does not include <i>binding</i> nodes such as <b>SoMaterialBinding</b>.</p>
<p><b>SoAppearanceKit</b> is derived from <b>SoBaseKit</b> and thus also includes a <i>callbackList</i> part for adding callback nodes.</p> <h2>PARTS</h2><p><b>(SoLightModel)	</b><b></b><b>lightModel</b><b></b> <br/> <br/> An <b>SoLightModel</b> node that affects any shapes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
<p> <br/> <br/> <b>(SoEnvironment)	</b><b></b><b>environment</b><b></b> <br/> <br/> An <b>SoEnvironment</b> node that affects any nodes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
<p> <br/> <br/> <b>(SoDrawStyle)	</b><b></b><b>drawStyle</b><b></b> <br/> <br/> An <b>SoDrawStyle</b> node that affects any shapes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
<p> <br/> <br/> <b>(SoMaterial)	</b><b></b><b>material</b><b></b> <br/> <br/> An <b>SoMaterial</b> node that affects any shapes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
<p> <br/> <br/> <b>(SoComplexity)	</b><b></b><b>complexity</b><b></b> <br/> <br/> An <b>SoComplexity</b> node that affects any shapes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
<p> <br/> <br/> <b>(SoTexture2)	</b><b></b><b>texture2</b><b></b> <br/> <br/> An <b>SoTexture2</b> node that affects any shapes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
<p> <br/> <br/> <b>(SoFont)	</b><b></b><b>font</b><b></b> <br/> <br/> An <b>SoFont</b> node that affects any text nodes that follow this nodekit in the scene graph. This part is <b>NULL</b> by default.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoAppearanceKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns the <b>SoNodekitCatalog</b> for this class</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>lightModel</td> <td>LightModel</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>environment</td> <td>Environment</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>drawStyle</td> <td>DrawStyle</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>material</td> <td>Material</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>complexity</td> <td>Complexity</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>texture2</td> <td>Texture2</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>font</td> <td>Font</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>AppearanceKit {</b>
callbackList	NULL
lightModel	NULL
environment	NULL
drawStyle	NULL
material	NULL
complexity	NULL
texture2	NULL
font	NULL
}</pre> <h2>NOTE</h2>
<p>Note that <b>SoSeparatorKit</b> includes an <b>SoAppearanceKit</b> as a part.</p> <h2>SEE ALSO</h2>
<p><b>SoBaseKit, SoCameraKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit, SoWrapperKit</b></p>
