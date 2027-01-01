---
title: "SoCube(3)"
name: "socube"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socube/"
description: "SoCube – cube shape node"
---

<p>SoCube – cube shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoCube</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoCube.h&gt;</code></pre><p>Fields from class SoCube:</p><p>SoSFFloat width SoSFFloat height SoSFFloat depth</p><p>Methods from class SoCube:</p><pre><code>SoCube()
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
<p>This node represents a cuboid aligned with the coordinate axes. By default, the cube is centered at (0,0,0) and measures 2 units in each dimension, from -1 to +1. The cube is transformed by the current cumulative transformation and is drawn with the current lighting model, drawing style, material, and geometric complexity.</p>
<p>If the current material binding is <b>PER_PART</b>, <b>PER_PART_INDEXED</b>, <b>PER_FACE</b>, or <b>PER_FACE_INDEXED</b>, materials will be bound to the faces of the cube in this order: front, back, left, right, top, and bottom.</p>
<p>Textures are applied individually to each face of the cube; the entire texture goes on each face. On the front, back, right, and left sides of the cube, the texture is applied right side up. On the top, the texture appears right side up when the top of the cube is tilted toward the camera. On the bottom, the texture appears right side up when the top of the cube is tilted away from the camera.</p> <h2>FIELDS</h2><p><b>SoSFFloat	</b><b></b><b>width</b> <br/> <br/> <b>SoSFFloat	</b><b></b><b>height</b> <br/> <br/> <b>SoSFFloat	</b><b></b><b>depth</b> <br/> <br/> Sizes in the x, y, and z dimensions, respectively.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoCube</b><b>()</b> <br/> <br/> Creates a cube node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws cube based on the current coordinates, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Intersects the ray with the cube. The face of the cube that was picked is available from the <b>SoCubeDetail</b>.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses the cube.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle that approximates the cube.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Cube {</b>
width	2
height	2
depth	2
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCone, SoCubeDetail, SoCylinder, SoSphere</b></p>
