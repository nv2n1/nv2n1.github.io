---
title: "SoSphere(3)"
name: "sosphere"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosphere/"
description: "SoSphere – sphere shape node"
---

<p>SoSphere – sphere shape node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoShape &gt; SoSphere</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoSphere.h&gt;</code></pre><p>Fields from class SoSphere:</p><p>SoSFFloat radius</p><p>Methods from class SoSphere:</p><pre><code>SoSphere()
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
<p>This node represents a sphere. By default, the sphere is centered at the origin and has a radius of 1. The sphere is transformed by the current cumulative transformation and is drawn with the current lighting model, drawing style, material, and geometric complexity.</p>
<p>A sphere does not have faces or parts. Therefore, the sphere ignores material and normal bindings, using the first material for the entire sphere and using its own normals. When a texture is applied to a sphere, the texture covers the entire surface, wrapping counterclockwise from the back of the sphere. The texture has a seam at the back on the yz-plane.</p> <h2>FIELDS</h2><p><b>SoSFFloat	</b><b></b><b>radius</b> <br/> <br/> Radius of sphere. This must be greater than 0.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoSphere</b><b>()</b> <br/> <br/> Creates a sphere node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction</b> <br/> <br/> Draws sphere based on the current coordinates, materials, drawing style, and so on.</p>
<p> <br/> <b>SoRayPickAction</b> <br/> <br/> Intersects the ray with the sphere. No details are created for intersections.</p>
<p> <br/> <b>SoGetBoundingBoxAction</b> <br/> <br/> Computes the bounding box that encloses the sphere.</p>
<p> <br/> <b>SoCallbackAction</b> <br/> <br/> If any triangle callbacks are registered with the action, they will be invoked for each successive triangle that approximates the sphere.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>Sphere {</b>
radius	1
}</pre> <h2>SEE ALSO</h2>
<p><b>SoCone, SoCube, SoCylinder</b></p>
