---
title: "SoCone(3)"
name: "socone"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socone/"
description: "SoCone – cone shape node"
---

<p>SoCone – cone shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoCone</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoCone.h&gt;</code></pre><p>enum Part { SoCone::SIDES The conical part SoCone::BOTTOM The bottom circular face SoCone::ALL All parts }</p><p>Fields from class SoCone:</p><p>SoSFBitMask parts SoSFFloat bottomRadius SoSFFloat height</p><p>Methods from class SoCone:</p><pre><code>SoCone()
void addPart(SoCone::Part part)
void removePart(SoCone::Part part)
SbBool hasPart(SoCone::Part part) const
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
<p>This node represents a simple cone whose central axis is aligned with the y-axis. By default, the cone is centered at (0,0,0) and has a size of -1 to +1 in all three directions. The cone has a radius of 1 at the bottom and a height of 2, with its apex at 1. The cone has two parts: the sides and the bottom.</p>
<p>The cone is transformed by the current cumulative transformation and is drawn with the current lighting model, drawing style, material, and geometric complexity.</p>
<p>If the current material binding is <b>PER_PART</b> or <b>PER_PART_INDEXED</b>, the first current material is used for the sides of the cone, and the second is used for the bottom. Otherwise, the first material is used for the entire cone.</p>
<p>When a texture is applied to a cone, it is applied differently to the sides and bottom. On the sides, the texture wraps counterclockwise (from above) starting at the back of the cone. The texture has a vertical seam at the back, intersecting the yz-plane. For the bottom, a circle is cut out of the texture square and applied to the cone's base circle. The texture appears right side up when the top of the cone is tilted away from the camera.</p> <h2>FIELDS</h2><p><b>SoSFBitMask	</b><b></b><b>parts</b> <br/> <br/> Visible parts of cone.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>bottomRadius</b> <br/> <br/> <b>SoSFFloat	</b><b></b><b>height</b> <br/> <br/> These define the cone's height and the radius of the base circle; values must be greater than 0.0.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCone</b><b>()</b> <br/> <br/> Creates a cone node with default settings.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addPart</b><b>(SoCone::Part part)</b> <br/> <br/> <b>void	</b><b></b><b>removePart</b><b>(SoCone::Part part)</b> <br/> <br/> These are convenience functions that make it easy to turn on or off a part of the cone.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>hasPart</b><b>(SoCone::Part part) const</b> <br/> <br/> This convenience function returns whether a given part is on or off.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws cone based on the current coordinates, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Intersects the ray with the cone. The part of the cone that was picked is available from the <b>SoConeDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses the cone.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle that approximates the cone.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Cone {</b>
parts	ALL
bottomRadius	1
height	2
}</pre> <h2>SEE ALSO</h2>
<p><b>SoConeDetail, SoCube, SoCylinder, SoSphere</b></p>
