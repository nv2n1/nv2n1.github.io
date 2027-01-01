---
title: "SoCylinder(3)"
name: "socylinder"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socylinder/"
description: "SoCylinder – cylinder shape node"
---

<p>SoCylinder – cylinder shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoCylinder</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoCylinder.h&gt;</code></pre><p>enum Part { SoCylinder::SIDES The cylindrical part SoCylinder::TOP The top circular face SoCylinder::BOTTOM The bottom circular face SoCylinder::ALL All parts }</p><p>Fields from class SoCylinder:</p><p>SoSFBitMask parts SoSFFloat radius SoSFFloat height</p><p>Methods from class SoCylinder:</p><pre><code>SoCylinder()
void addPart(SoCylinder::Part part)
void removePart(SoCylinder::Part part)
SbBool hasPart(SoCylinder::Part part) const
static SoType getClassTypeId()</code></pre><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
SbBool isOverride() const
SoNode * copy(SbBool copyConnections = FALSE) const
virtual SbBool affectsState() const
static SoNode * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoNodeList &amp;list)</code></pre><p>Methods from class SoFieldContainer:</p><pre><code>void setToDefaults()
SbBool hasDefaultValues() const
SbBool fieldsAreEqual(const SoFieldContainer *fc) const
void copyFieldValues(const SoFieldContainer *fc, SbBool copyConnections = FALSE)
SbBool set(const char *fieldDataString)
void get(SbString &amp;fieldDataString)
virtual int getFields(SoFieldList &amp;resultList) const
virtual SoField * getField(const SbName &amp;fieldName) const
SbBool getFieldName(const SoField *field, SbName &amp;fieldName) const
SbBool isNotifyEnabled() const
SbBool enableNotify(SbBool flag)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>This node represents a simple capped cylinder centered around the y-axis. By default, the cylinder is centered at (0,0,0) and has a default size of -1 to +1 in all three dimensions. You can use the <b>radius</b> and <b>height</b> fields to create a cylinder with a different size.</p>
<p>The cylinder is transformed by the current cumulative transformation and is drawn with the current lighting model, drawing style, material, and geometric complexity.</p>
<p>If the current material binding is <b>PER_PART</b> or <b>PER_PART_INDEXED</b>, the first current material is used for the sides of the cylinder, the second is used for the top, and the third is used for the bottom. Otherwise, the first material is used for the entire cylinder.</p>
<p>When a texture is applied to a cylinder, it is applied differently to the sides, top, and bottom. On the sides, the texture wraps counterclockwise (from above) starting at the back of the cylinder. The texture has a vertical seam at the back, intersecting the yz-plane. For the top and bottom, a circle is cut out of the texture square and applied to the top or bottom circle. The top texture appears right side up when the top of the cylinder is tilted toward the camera, and the bottom texture appears right side up when the top of the cylinder is tilted away from the camera.</p> <h2>FIELDS</h2><p><b>SoSFBitMask	</b><b></b><b>parts</b> <br/> <br/> Visible parts of cylinder.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>radius</b> <br/> <br/> <b>SoSFFloat	</b><b></b><b>height</b> <br/> <br/> Define the cylinder's height and radius; values must be greater than 0.0.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCylinder</b><b>()</b> <br/> <br/> Creates a cylinder node with default settings.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addPart</b><b>(SoCylinder::Part part)</b> <br/> <br/> <b>void	</b><b></b><b>removePart</b><b>(SoCylinder::Part part)</b> <br/> <br/> These are convenience functions that make it easy to turn on or off a part of the cylinder.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>hasPart</b><b>(SoCylinder::Part part) const</b> <br/> <br/> This convenience function returns whether a given part is on or off.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws cylinder based on the current coordinates, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Intersects the ray with the cylinder. The part of the cylinder that was picked is available from the <b>SoCylinderDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses the cylinder.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle that approximates the cylinder.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Cylinder {</b>
parts	ALL
radius	1
height	2
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCone, SoCube, SoCylinderDetail, SoSphere</b></p>
