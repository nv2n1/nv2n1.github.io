---
title: "SoSeparatorKit(3)"
name: "soseparatorkit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soseparatorkit/"
description: "SoSeparatorKit – separator nodekit class"
---

<p>SoSeparatorKit – separator nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoSeparatorKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoSeparatorKit.h&gt;</code></pre><p>enum CacheEnabled { SoSeparatorKit::OFF Never build or use a cache SoSeparatorKit::ON Always try to build a cache SoSeparatorKit::AUTO Automatic caching }</p><p>Fields from class SoSeparatorKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoSeparatorKit:</p><p>(SoPickStyle) pickStyle (SoAppearanceKit) appearance (SoUnits) units (SoTransform) transform (SoTexture2Transform) texture2Transform (SoNodeKitListPart) childList</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoSeparatorKit:</p><pre><code>SoSeparatorKit()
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
<p>A nodekit that is used for creating nodekit hierarchies. <b>SoSeparatorKit</b> contains a <i>transform</i> part, a <i>childList</i> part, and a few others in its catalog. The <i>transform</i> part (an <b>SoTransform</b> node) affects all of the children in the <b>childList</b>. Each of these children must be an <b>SoSeparatorKit</b> or from a class that is derived from <b>SoSeparatorKit</b> (e.g., <b>SoShapeKit</b> and <b>SoWrapperKit</b>). Since all members of the <i>childList</i> are in turn <b>SoSeparatorKit</b>s, and each contains a <i>transform</i>, these nested lists allow you to create a hierarchy of motion, in which each <i>transform</i> affects an entire subgraph of nodekits.</p>
<p>The other parts added to the catalog for the <b>SoSeparatorKit</b> are <i>pickStyle</i>, <i>appearance</i>, <i>units</i> and <i>texture2Transform</i>. Furthermore, since <b>SoSeparator</b> is derived from <b>SoBaseKit</b>, it inherits the <i>callbackList</i> part. This is a list of <b>SoCallback</b> and/or <b>SoEventCallback</b> nodes which enable the <b>SoSeparatorKit</b> to perform special callbacks whenever an action is applied to it.</p>
<p>By creating the <i>pickStyle</i> part, a user can alter the pick style for the entire nodekit hierarchy. The <i>appearance</i> part is an <b>SoAppearanceKit</b> nodekit. Note that all parts contained in the <b>SoAppearanceKit</b> catalog can be accessed as if they were part of the <b>SoSeparatorKit</b>. For example:</p>
<pre><b></b>
<b>myMtl = mySepKit-&gt;getPart(&quot;material&quot;,TRUE)</b>
<b></b></pre><p><br/>
<br/> and</p><pre><b></b>
<b>mySepKit-&gt;setPart(&quot;material&quot;,myMtl)</b>
<b></b></pre><p><br/>
<br/> See <b>SoBaseKit</b> for further explanation.</p><h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>renderCaching</b> <br/> <br/> Set render caching mode. Default is <b>AUTO</b>.</p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>boundingBoxCaching</b> <br/> <br/> Set bounding box caching mode. Default is <b>ON</b>. Setting this value to <b>AUTO</b> is equivalent to <b>ON — automatic culling is not implemented.</b></p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>renderCulling</b> <br/> <br/> Set render culling mode. Default is <b>OFF</b>. Setting this value to <b>AUTO</b> is equivalent to <b>ON — automatic culling is not implemented.</b></p>
<p> <br/> <br/> <b>SoSFEnum	</b><b></b><b>pickCulling</b> <br/> <br/> Set pick culling mode. Default is <b>AUTO</b>.</p>
 <h2>PARTS</h2><p><b>(SoPickStyle)	</b><b></b><b>pickStyle</b><b></b> <br/> <br/> An <b>SoPickStyle</b> property node that can be used to set the picking style of its children. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoAppearanceKit)	</b><b></b><b>appearance</b><b></b> <br/> <br/> An <b>SoAppearanceKit</b> nodekit which can be used to set the appearance properties of its children. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoUnits)	</b><b></b><b>units</b><b></b> <br/> <br/> An <b>SoUnits</b> node which can be used to set the types of units, (e.g., feet), of its children. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoTransform)	</b><b></b><b>transform</b><b></b> <br/> <br/> An <b>SoTransform</b> node which can be used to set the overall position, orientation, and scale of its children. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoTexture2Transform)	</b><b></b><b>texture2Transform</b><b></b> <br/> <br/> An <b>SoTexture2Transform</b> node which can be used to apply a transformation to any textures used by its children. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoNodeKitListPart)	</b><b></b><b>childList</b><b></b> <br/> <br/> This part contains the children nodekits of this <b>SoSeparatorKit</b>. This part is a <i>list part</i> and can have multiple children. This part is <b>NULL</b> by default, but is created automatically when the first child is added to the <i>childList</i>. Also, when asked to build a member of the <i>childList</i>, the separatorKit will build an <b>SoShapeKit</b> by default. So if the <i>childList</i> part is NULL, and you call: <b>getPart(&quot;childList[0]&quot;, TRUE)</b>, the separator kit will create the <i>childList</i> and add an <b>SoShapeKit</b> as the new element in the list.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSeparatorKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoSeparatorKit</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>pickStyle</td> <td>PickStyle</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>appearance</td> <td>AppearanceKit</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>units</td> <td>Units</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>transform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>texture2Transform</td> <td>Texture2Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>childList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> <td>childList</td> <td>Separator</td> <td>ShapeKit, SeparatorKit</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SeparatorKit {</b>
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
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoCameraKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoShapeKit, SoWrapperKit</b></p>
