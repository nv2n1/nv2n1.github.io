---
title: "SoPerspectiveCamera(3)"
name: "soperspectivecamera"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soperspectivecamera/"
description: "SoPerspectiveCamera – perspective camera node"
---

<p>SoPerspectiveCamera – perspective camera node</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoCamera &gt; SoPerspectiveCamera</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoPerspectiveCamera.h&gt;</code></pre><p>Fields from class SoPerspectiveCamera:</p><p>SoSFFloat heightAngle</p><p>Fields from class SoCamera:</p><p>SoSFEnum viewportMapping SoSFVec3f position SoSFRotation orientation SoSFFloat aspectRatio SoSFFloat nearDistance SoSFFloat farDistance SoSFFloat focalDistance</p><p>Methods from class SoPerspectiveCamera:</p><pre><code>SoPerspectiveCamera()
static SoType getClassTypeId()</code></pre><p>Methods from class SoCamera:</p><p>void pointAt(const SbVec3f &amp;targetPoint) virtual void scaleHeight(float scaleFactor) virtual SbViewVolume getViewVolume(float useAspectRatio = 0.0) const void viewAll(SoNode *sceneRoot, const SbViewportRegion &amp;vpRegion, float slack = 1.0) void viewAll(SoPath *path, const SbViewportRegion &amp;vpRegion, float slack = 1.0) SbViewportRegion getViewportBounds(const SbViewportRegion &amp;region) const</p><p>Methods from class SoNode:</p><pre><code>void setOverride(SbBool state)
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
<p>A perspective camera defines a perspective projection from a viewpoint. The viewing volume for a perspective camera is a truncated right pyramid.</p>
<p>By default, the camera is located at (0,0,1) and looks along the negative z-axis; the <b>position</b> and <b>orientation</b> fields can be used to change these values. The <b>heightAngle</b> field defines the total vertical angle of the viewing volume; this and the <b>aspectRatio</b> field determine the horizontal angle.</p> <h2>FIELDS</h2><p><b>SoSFFloat	</b><b></b><b>heightAngle</b> <br/> <br/> Vertical angle of the viewing volume.</p>
 <h2>METHODS</h2><p><b>	</b><b></b><b>SoPerspectiveCamera</b><b>()</b> <br/> <br/> Creates a perspective camera node with default settings.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>ACTION BEHAVIOR</h2>
<p><b>SoGLRenderAction, SoCallbackAction, SoGetBoundingBoxAction, SoHandleEventAction, SoRayPickAction</b> <br/> <br/> Sets the viewport and camera information in the state.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>PerspectiveCamera {</b>
viewportMapping	ADJUST_CAMERA
position	0 0 1
orientation	0 0 1  0
aspectRatio	1
nearDistance	1
farDistance	10
focalDistance	5
heightAngle	0.785398
}</pre> <h2>SEE ALSO</h2>
<p><b>SbViewVolume, SoOrthographicCamera</b></p>
