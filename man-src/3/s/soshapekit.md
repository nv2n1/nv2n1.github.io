---
title: "SoShapeKit(3)"
name: "soshapekit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soshapekit/"
description: "SoShapeKit – shape nodekit class"
---

<p>SoShapeKit – shape nodekit class</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoBaseKit &gt; SoSeparatorKit &gt; SoShapeKit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodekits/SoShapeKit.h&gt;</code></pre><p>Fields from class SoSeparatorKit:</p><p>SoSFEnum renderCaching SoSFEnum boundingBoxCaching SoSFEnum renderCulling SoSFEnum pickCulling</p><p>Parts from class SoShapeKit:</p><p>(SoSeparator) shapeSeparator (SoMaterialBinding) materialBinding (SoNormalBinding) normalBinding (SoTextureCoordinateBinding) textureCoordinateBinding (SoShapeHints) shapeHints (SoCoordinate3) coordinate3 (SoCoordinate4) coordinate4 (SoNormal) normal (SoTextureCoordinate2) textureCoordinate2 (SoTextureCoordinateFunction) textureCoordinateFunction (SoProfileCoordinate2) profileCoordinate2 (SoProfileCoordinate3) profileCoordinate3 (SoNodeKitListPart) profileList (SoTransform) localTransform (SoShape) shape</p><p>Parts from class SoSeparatorKit:</p><p>(SoPickStyle) pickStyle (SoAppearanceKit) appearance (SoUnits) units (SoTransform) transform (SoTexture2Transform) texture2Transform (SoNodeKitListPart) childList</p><p>Parts from class SoBaseKit:</p><p>(SoNodeKitListPart) callbackList</p><p>Methods from class SoShapeKit:</p><pre><code>SoShapeKit()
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
<p>A nodekit that is used for creating a shape (i.e. geometry). <b>SoShapeKit</b> is derived from <b>SoSeparatorKit</b> and <b>SoBaseKit</b>, and thus inherits all the parts defined by these classes.</p>
<p>Furthermore, <b>SoShapeKit</b> adds numerous parts that can be used to define a variety of <i>shape</i> objects, a <i>localTransform</i> part, and of course a <i>shape</i> part.</p>
<p>All of the property nodes requires to define any of the Inventor shapes are included as parts in this class. Not all of these parts (nodes) are needed for any one type of shape. For example, if you set the <i>shape</i> part to be an <b>SoSphere</b> node, then it is not necessary to create a <i>profileCoordinate3</i> part since it will be ignored in drawing the sphere. (And the unneeded parts will not be created, so there is no performance penalty for using this class of node.</p>
<p>This class contains two private parts. They are both <b>SoSeparator</b> nodes. One of them sits just below the nodekit itself, and serves to contain all properties within this nodekit from affecting nodes that come after this nodekit. The second separator sits above the <i>shape</i> part, and serves to cache the shape even when the <i>transform</i>, <i>localTransform</i>, or <i>appearance</i> parts are changing.</p> <h2>PARTS</h2><p><b>(SoSeparator)	</b><b></b><b>shapeSeparator</b><b></b> <br/> <br/> This is a private part. The parent node of the actual shape part. It is a <b>SoSeparator</b> and is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoMaterialBinding)	</b><b></b><b>materialBinding</b><b></b> <br/> <br/> An <b>SoMaterialBinding</b> node that can be used to set the material binding for the shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoNormalBinding)	</b><b></b><b>normalBinding</b><b></b> <br/> <br/> An <b>SoNormalBinding</b> node that can be used to set the normal binding for the shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoTextureCoordinateBinding)</b> 	<b>textureCoordinateBinding</b><b></b> <br/> <br/> An <b>SoTextureCoordinateBinding</b> node that can be used to set the texture coordinate binding for the shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoShapeHints)	</b><b></b><b>shapeHints</b><b></b> <br/> <br/> An <b>SoShapeHints</b> node that can be used to set the shape hints for the shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoCoordinate3)	</b><b></b><b>coordinate3</b><b></b> <br/> <br/> An <b>SoCoordinate3</b> node that can be used to set the 3D coordinates for a vertex-based shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoCoordinate4)	</b><b></b><b>coordinate4</b><b></b> <br/> <br/> An <b>SoCoordinate4</b> node that can be used to set the 4D coordinates for a NURBS shapes. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoNormal)	</b><b></b><b>normal</b><b></b> <br/> <br/> An <b>SoNormal</b> node that can be used to set the normal vectors for a vertex-based shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoTextureCoordinate2)	</b><b></b><b>textureCoordinate2</b><b></b> <br/> <br/> An <b>SoTextureCoordinate2</b> node that can be used to set the texture coordinates for a vertex-based shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoTextureCoordinateFunction)</b> 	<b>textureCoordinateFunction</b><b></b> <br/> <br/> An <b>SoTextureCoordinateFunction</b> node that can be used to set the a procedural texture coordinates function for a vertex-based shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoProfileCoordinate2)	</b><b></b><b>profileCoordinate2</b><b></b> <br/> <br/> An <b>SoProfileCoordinate2</b> node that can be used to set the 2D profile coordinates for a shape that uses them, (e.g., <b>SoText3</b>). This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoProfileCoordinate3)	</b><b></b><b>profileCoordinate3</b><b></b> <br/> <br/> An <b>SoProfileCoordinate3</b> node that can be used to set the 3D profile coordinates for a shape that uses them, (e.g., <b>SoSoNURBSCurve</b>). This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoNodeKitListPart)	</b><b></b><b>profileList</b><b></b> <br/> <br/> An <b>SoProfileList</b> node that can be used to set the profile curve for a shape that uses them, (e.g., <b>SoNurbsCurve</b>). This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoTransform)	</b><b></b><b>localTransform</b><b></b> <br/> <br/> An <b>SoTransform</b> node that can be used to set a local tranformation on the shape. This part is <b>NULL</b> by default, but is created automatically if necessary.</p>
<p> <br/> <br/> <b>(SoShape)	</b><b></b><b>shape</b><b></b> <br/> <br/> This is the part which specifies the actual shape node. This can be any node derived from <b>SoShape</b> By default, an <b>SoCube</b> is created. It is important to set all of the appropriate parts within this nodekit to suit the type of <b>SoShape</b> that is used. For example, if the <i>shape</i> part is set to an <b>SoFaceSet</b>, then the <i>coordinate3</i> shape and probably the <i>normal</i> shape would be set as well. See the reference page of the shape used for details on which other nodes are necessary.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoShapeKit</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>static const SoNodekitCatalog *</b> 	<b>getClassNodekitCatalog</b><b>() const</b> <br/> <br/> Returns an <b>SoNodekitCatalog</b> for the class <b>SoShapeKit</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>CATALOG PARTS</h2>
<table style="border-style: solid;"> <tr> <td colspan="4" style="text-align: center;"><b>All parts</b></td> </tr> <tr> <td><b></b></td> <td><b></b></td> <td><b></b></td> <td><b>NULL by</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Part Type</b></td> <td><b>Default Type</b></td> <td><b>Default</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>pickStyle</td> <td>PickStyle</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>appearance</td> <td>AppearanceKit</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>units</td> <td>Units</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>transform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>texture2Transform</td> <td>Texture2Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>childList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>materialBinding</td> <td>MaterialBinding</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>normalBinding</td> <td>NormalBinding</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>textureCoordinateBinding</td> <td>TextureCoordinateBinding</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>shapeHints</td> <td>ShapeHints</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>coordinate3</td> <td>Coordinate3</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>coordinate4</td> <td>Coordinate4</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>normal</td> <td>Normal</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>textureCoordinate2</td> <td>TextureCoordinate2</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>textureCoordinateFunction</td> <td>TextureCoordinateFunction</td> <td>TextureCoordinateDefault</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>profileCoordinate2</td> <td>ProfileCoordinate2</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>profileCoordinate3</td> <td>ProfileCoordinate3</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>profileList</td> <td>NodeKitListPart</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>localTransform</td> <td>Transform</td> <td>--</td> <td style="text-align: center;">yes</td> </tr> <tr> <td>shape</td> <td>Shape</td> <td>Cube</td> <td style="text-align: center;">no</td> </tr> <tr> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="3" style="text-align: center;"><b>Extra information for list parts from above table</b></td> </tr> <tr> <td><b>Part Name</b></td> <td><b>Container Type</b></td> <td><b>Permissible Types</b></td> </tr> <tr> </tr> <tr> <td>callbackList</td> <td>Separator</td> <td>Callback, EventCallback</td> </tr> <tr> <td>childList</td> <td>Separator</td> <td>ShapeKit, SeparatorKit</td> </tr> <tr> <td>profileList</td> <td>Group</td> <td>Profile</td> </tr> <tr> </tr>
</table> <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>ShapeKit {</b>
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
materialBinding	NULL
normalBinding	NULL
textureCoordinateBinding	NULL
shapeHints	NULL
coordinate3	NULL
coordinate4	NULL
normal	NULL
textureCoordinate2	NULL
textureCoordinateFunction	NULL
profileCoordinate2	NULL
profileCoordinate3	NULL
profileList	NULL
localTransform	NULL
shape	Cube {
}
}</pre> <h2>SEE ALSO</h2>
<p><b>SoAppearanceKit, SoBaseKit, SoCameraKit, SoLightKit, SoNodeKit, SoNodeKitDetail, SoNodeKitListPart, SoNodeKitPath, SoNodekitCatalog, SoSceneKit, SoSeparatorKit, SoWrapperKit, SoCone, SoCube, SoCylinder,</b> <b>SoIndexedNurbsCurve, SoIndexedNurbsSurface, SoNurbsCurve, SoNurbsSurface, SoShapeHints, SoSphere, SoText2, SoText3, SoVertexShape</b></p>
