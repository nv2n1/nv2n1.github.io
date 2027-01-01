---
title: "SoLightKit(3)"
name: "solightkit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solightkit/"
description: "SoLightKit – light nodekit class"
---

<p>SoLightKit – light nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoLightKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoLightKit.h&gt;</code></pre><p>Parts from class SoLightKit:</p><p>(SoTransform) transform (SoLight) light (SoNode) icon</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoLightKit:</p><pre><code>SoLightKit()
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
<p>This nodekit class is used to create light nodes that have a local transformation and a geometry icon to represent the light source. <b>SoLightKit</b> adds three public parts to the basic nodekit: <i>transform</i>, <i>light</i>, and <i>icon</i>.</p>
<p><b>SoLightKit</b> creates an <b>SoDirectionalLight</b> as the <i>light</i> part by default - all other parts are <b>NULL</b> at creation.</p>
<p>You can move the light relative to the rest of the scene by creating and editing the <i>transform</i> part.</p>
<p>You can add a geometrical representation for the light by setting the <i>icon</i> part to be any scene graph you like.</p>
<p><b>SoLightKit</b> also adds two private parts. An <b>SoTransformSeparator</b> contains the effect of <i>transform</i> to move only the <i>light</i> and <i>icon</i>, while allowing the <i>light</i> to illuminate the rest of the scene. The second private part is an <b>SoSeparator</b>, which keeps property nodes within the <i>icon</i> geometry from affecting the rest of the scene. It also serves to cache the <i>icon</i> even when the <i>light</i> or <i>transform</i> is changing.</p>
<p><b>SoLightKit</b> is derived from <b>SoBaseKit</b> and thus also includes a <i>callbackList</i> part for adding callback nodes.</p> <h2>PARTS</h2><p><b>(SoTransform)	</b><b></b><b>transform</b><b></b> <br/> <br/> This part positions and orients the light and icon relative to the rest of the scene. Its effect is kept local to this nodekit by a private part of type <b>SoTransformSeparator</b>. The <i>transform</i> part is <b>NULL</b> by default. If you ask for <i>transform</i> using <b>getPart()</b>, an <b>SoTransform</b> will be returned. But you may set the part to be any subclass of <b>SoTransform</b>. For example, set the <i>transform</i> to be an <b>SoDragPointManip</b> and the <i>light</i> to be an <b>SoPointLight</b>. Then you can move the light by dragging the manipulator with the mouse.</p>
<p> <br/> <br/> <b>(SoLight)	</b><b></b><b>light</b><b></b> <br/> <br/> The light node for this nodekit. This can be set to any node derived from <b>SoLight</b>. An <b>SoDirectionalLight</b> is created by default, and it is also the type of light returned when the you request that the nodekit build a light for you.</p>
<p> <br/> <br/> <b>(SoNode)	</b><b></b><b>icon</b><b></b> <br/> <br/> This part is a user-supplied scene graph that represents the light source. It is <b>NULL</b> by default — an <b>SoCube</b> is created by the lightkit when a method requires it to build the part itself.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoLightKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoLightKit</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>transform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>light</td> <td>Light</td> <td>DirectionalLight</td> <td style="text-align: center;">no</td> </tr> <tr> <td>icon</td> <td>Node</td> <td>Cube</td> <td style="text-align: center;">yes</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>LightKit {</b>
callbackList	NULL
transform	NULL
light	DirectionalLight {
}
icon	NULL
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoCameraKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoShapeKit, SoWrapperKit</b></p>
