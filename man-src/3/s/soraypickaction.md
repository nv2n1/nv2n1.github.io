---
title: "SoRayPickAction(3)"
name: "soraypickaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soraypickaction/"
description: "SoRayPickAction – intersects objects with a ray cast into scene"
---

<p>SoRayPickAction – intersects objects with a ray cast into scene</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoPickAction &gt; SoRayPickAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoRayPickAction.h&gt;</code></pre><p>Methods from class SoRayPickAction:</p><p>SoRayPickAction(const SbViewportRegion &amp;viewportRegion) void setPoint(const SbVec2s &amp;viewportPoint) void setNormalizedPoint(const SbVec2f &amp;normPoint) void setRadius(float radiusInPixels) void setRay(const SbVec3f &amp;start, const SbVec3f &amp;direction, float nearDistance = -1.0, float farDistance = -1.0) void setPickAll(SbBool flag) SbBool isPickAll() const const SoPickedPointList &amp; getPickedPointList() const SoPickedPoint * getPickedPoint(int index = 0) const</p><p>Methods from class SoPickAction:</p><p>void setViewportRegion(const SbViewportRegion &amp;newRegion) const SbViewportRegion &amp; getViewportRegion() const</p><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This class performs picking by casting a ray into a scene and performing intersection tests with each object. The ray is extended to be a cone or cylinder, depending on the camera type, for intersection with points and lines. Each intersection is returned as an <b>SoPickedPoint</b> instance.</p>
<p>The picking ray can be specified as either a ray from the camera location through a particular viewport pixel, or as a world-space ray. In the former case, a valid camera must be encountered during traversal of the graph to determine the location of the ray in world space.</p>
<p>Callers can cause the action to compute all intersections along the ray (sorted closest to farthest) by setting the <b>pickAll</b> flag to TRUE. By default, the action computes only the closest intersection. In either case, the intersections are returned in an <b>SoPickedPointList</b>. Each intersection can be examined by accessing the appropriate <b>SoPickedPoint</b> in the list. The <b>SoPickedPoint</b> class provides methods to get the intersection point, normal, and other info.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoRayPickAction</b><b>(const SbViewportRegion &amp;viewportRegion)</b> <br/> <br/> Constructor takes viewport region to use for picking. Even though the picking operation may not involve a window per se, some nodes need this information to determine their size and placement.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPoint</b><b>(const SbVec2s &amp;viewportPoint)</b> <br/> <br/> Sets the viewport-space point through which the ray passes, starting at the camera's viewpoint. Viewport coordinates range from (0,0) at the lower left to (width-1,height-1) at the upper right.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setNormalizedPoint</b><b>(const SbVec2f &amp;normPoint)</b> <br/> <br/> Sets the viewport point in normalized coordinates, which range from (0,0) at the lower left to (1,1) at the upper right.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setRadius</b><b>(float radiusInPixels)</b> <br/> <br/> Set the radius (in pixels) around the point. This is used when testing the ray against lines and points. By default, the radius is 5 pixels. For perspective cameras, the ray is extended to be a cone when testing against lines and points. For orthographic cameras, the ray is extended to be a cylinder. The radius has no effect for shapes of other types.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setRay</b><b>(const SbVec3f &amp;start, const SbVec3f &amp;direction, float nearDistance = -1.0, float farDistance = -1.0)</b> <br/> <br/> Sets a world-space ray along which to pick. The ray is defined as a world space starting point and direction vector. The direction vector will be normalized automatically. The last two arguments are the parametric distances between which intersections along the ray must occur. The distances are measured as if the direction vector is unit length; e.g., if <b>nearDistance</b> is 2.0, the intersection must occur past (<b>start</b> + 2*(length of the direction vector)) units along the ray. These distances can be used to achieve near and far plane clipping. A negative distance (such as the default values) means disable clipping to that plane.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPickAll</b><b>(SbBool flag)</b> <br/> <br/> <b>SbBool	</b><b></b><b>isPickAll</b><b>() const</b> <br/> <br/> Sets/returns whether the action will return all objects intersected or just the closest one.</p>
<p> <br/> <br/> <b>const SoPickedPointList &amp;	</b><b></b><b>getPickedPointList</b><b>() const</b> <br/> <br/> Returns list of picked points.</p>
<p> <br/> <br/> <b>SoPickedPoint *	</b><b></b><b>getPickedPoint</b><b>(int index = 0) const</b> <br/> <br/> Returns the indexed picked point from the list.</p>
 <h2>SEE ALSO</h2>
<p><b>SoPickedPoint, SoPickedPointList</b></p>
