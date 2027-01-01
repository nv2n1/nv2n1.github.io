---
title: "SoCamera(3)"
name: "socamera"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socamera/"
description: "SoCamera – abstract base class for camera nodes"
---

<p>SoCamera – abstract base class for camera nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoFieldContainer &gt; SoNode &gt; SoCamera</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/nodes/SoCamera.h&gt;
#define SO_ASPECT_SQUARE 1.00
#define SO_ASPECT_VIDEO 1.333333333
#define SO_ASPECT_35mm_ACADEMY 1.371
#define SO_ASPECT_16mm 1.369
#define SO_ASPECT_35mm_FULL 1.33333
#define SO_ASPECT_70mm 2.287
#define SO_ASPECT_CINEMASCOPE 2.35
#define SO_ASPECT_HDTV 1.777777777
#define SO_ASPECT_PANAVISION 2.361
#define SO_ASPECT_35mm 1.5
#define SO_ASPECT_VISTAVISION 2.301</code></pre><p>enum ViewportMapping { SoCamera::CROP_VIEWPORT_FILL_FRAME Crops the viewport within the current window, so that the aspect ratio matches that of the camera. As the window size changes, the aspect ratio remains unchanged. The cropped region is drawn as a filled gray area. SoCamera::CROP_VIEWPORT_LINE_FRAME Crops the viewport, but draws a thin frame around the viewport SoCamera::CROP_VIEWPORT_NO_FRAME Crops the viewport, but gives no visual feedback as to the viewport dimensions within the window SoCamera::ADJUST_CAMERA Adjusts the camera aspect ratio and height to make it fit within the given window. (The camera's fields are not affected, just the values sent to the graphics library.) SoCamera::LEAVE_ALONE Do nothing. Camera image may become stretched out of proportion }</p><p>Fields from class SoCamera:</p><p>SoSFEnum viewportMapping SoSFVec3f position SoSFRotation orientation SoSFFloat aspectRatio SoSFFloat nearDistance SoSFFloat farDistance SoSFFloat focalDistance</p><p>Methods from class SoCamera:</p><pre><code>void pointAt(const SbVec3f &amp;targetPoint)
virtual void scaleHeight(float scaleFactor)
virtual SbViewVolume getViewVolume(float useAspectRatio = 0.0) const
void viewAll(SoNode *sceneRoot, const SbViewportRegion &amp;vpRegion, float slack = 1.0)
void viewAll(SoPath *path, const SbViewportRegion &amp;vpRegion, float slack = 1.0)
SbViewportRegion getViewportBounds(const SbViewportRegion &amp;region) const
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
<p>This is the abstract base class for all camera nodes. It defines the common methods and fields that all cameras have. Cameras are used to view a scene. When a camera is encountered during rendering, it sets the projection and viewing matrices and viewport appropriately; it does not draw geometry. Cameras should be placed before any shape nodes or light nodes in a scene graph; otherwise, those shapes or lights cannot be rendered properly. Cameras are affected by the current transformation, so you can position a camera by placing a transformation node before it in the scene graph . The default position and orientation of a camera is at (0,0,1) looking along the negative z-axis.</p>
<p>You can also use a node kit to create a camera; see the reference page for <b>SoCameraKit</b>.</p> <h2>FIELDS</h2><p><b>SoSFEnum	</b><b></b><b>viewportMapping</b> <br/> <br/> Defines how to map the rendered image into the current viewport, when the aspect ratio of the camera differs from that of the viewport.</p>
<p> <br/> <br/> <b>SoSFVec3f	</b><b></b><b>position</b> <br/> <br/> The location of the camera viewpoint.</p>
<p> <br/> <br/> <b>SoSFRotation	</b><b></b><b>orientation</b> <br/> <br/> The orientation of the camera viewpoint, defined as a rotation of the viewing direction from its default (0,0,-1) vector.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>aspectRatio</b> <br/> <br/> The ratio of camera viewing width to height. This value must be greater than 0.0. There are several standard camera aspect ratios defined in <b>SoCamera.h</b>.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>nearDistance</b> <br/> <br/> <b>SoSFFloat	</b><b></b><b>farDistance</b> <br/> <br/> The distance from the camera viewpoint to the near and far clipping planes.</p>
<p> <br/> <br/> <b>SoSFFloat	</b><b></b><b>focalDistance</b> <br/> <br/> The distance from the viewpoint to the point of focus. This is typically ignored during rendering, but may be used by some viewers to define a point of interest.</p>
 <h2>METHODS</h2><p><b>void	</b><b></b><b>pointAt</b><b>(const SbVec3f &amp;targetPoint)</b> <br/> <br/> Sets the orientation of the camera so that it points toward the given target point while keeping the &quot;up&quot; direction of the camera parallel to the positive y-axis. If this is not possible, it uses the positive z-axis as &quot;up.&quot;</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>scaleHeight</b><b>(float scaleFactor)</b> <br/> <br/> Scales the height of the camera. Perspective cameras scale their <b>heightAngle</b> fields, and orthographic cameras scale their <b>height</b> fields.</p>
<p> <br/> <br/> <b>virtual SbViewVolume	</b><b></b><b>getViewVolume</b><b>(float useAspectRatio = 0.0) const</b> <br/> <br/> Returns a view volume structure, based on the camera's viewing parameters. If the <b>useAspectRatio</b> argument is not 0.0 (the default), the camera uses that ratio instead of the one it has.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>viewAll</b><b>(SoNode *sceneRoot, const SbViewportRegion &amp;vpRegion, float slack = 1.0)</b> <br/> <br/> <b>void	</b><b></b><b>viewAll</b><b>(SoPath *path, const SbViewportRegion &amp;vpRegion, float slack = 1.0)</b> <br/> <br/> Sets the camera to view the scene rooted by the given node or defined by the given path. The near and far clipping planes will be positioned <b>slack</b> bounding sphere radii away from the bounding box's center. A value of 1.0 will make the clipping planes the tightest around the bounding sphere.</p>
<p> <br/> <br/> <b>SbViewportRegion	</b><b></b><b>getViewportBounds</b><b>(const SbViewportRegion &amp;region) const</b> <br/> <br/> Returns the viewport region this camera would use to render into the given viewport region, accounting for cropping.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<p>This is an abstract class. See the reference page of a derived class for the format and default values.</p> <h2>SEE ALSO</h2>
<p><b>SoOrthographicCamera, SoPerspectiveCamera, SoCameraKit</b></p>
