---
title: "SoGetBoundingBoxAction(3)"
name: "sogetboundingboxaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sogetboundingboxaction/"
description: "SoGetBoundingBoxAction – computes bounding box of a scene"
---

<p>SoGetBoundingBoxAction – computes bounding box of a scene</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoGetBoundingBoxAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoGetBoundingBoxAction.h&gt;</code></pre><p>enum ResetType { SoGetBoundingBoxAction::TRANSFORM Transformation SoGetBoundingBoxAction::BBOX Bounding Box SoGetBoundingBoxAction::ALL Both Transform and Bounding Box }</p><p>Methods from class SoGetBoundingBoxAction:</p><p>SoGetBoundingBoxAction(const SbViewportRegion &amp;viewportRegion) void setViewportRegion(const SbViewportRegion &amp;newRegion) const SbViewportRegion &amp; getViewportRegion() const SbBox3f getBoundingBox() const SbXfBox3f &amp; getXfBoundingBox() const SbVec3f &amp; getCenter() const void setInCameraSpace(SbBool flag) SbBool isInCameraSpace() const void setResetPath(const SoPath *path, SbBool resetBefore = TRUE, ResetType what = ALL) const SoPath * getResetPath() const SbBool isResetPath() const SbBool isResetBefore() const SoGetBoundingBoxAction::ResetType getWhatReset() const</p><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to compute a 3D bounding box enclosing objects defined by a scene graph. The box is a rectangular prism. The action also computes the center point, which is defined differently for different objects. (For example, the center of an <b>SoFaceSet</b> is the average of its vertices' coordinates.) For a group, the center point is defined as the average of the centers of all shapes in it.</p>
<p>Each bounding box is calculated as a <b>SbXfBox3f</b>, where the transformation matrix is defined so that the bounding box can be stored in the object space of the <b>SoShape</b>. When two bounding boxes are combined by a group node, the combination is performed so as to produce the smaller untransformed box. The result of the calculation by the action can be returned as an <b>SbXfBox3f</b> or as a world-space-aligned <b>SbBox3f</b>.</p>
<p>To calculate the bounding box of a subgraph bounded by two paths, specify the left edge of the subgraph with <b>setResetPath()</b>, and apply the action to the path that defines the right edge of the subgraph. The accumulated bounding box and transformation will be reset when the tail of the reset path is traversed.</p>
<p>If the subgraph being traversed does not contain any shapes, the returned bounding box will be empty (that is, <b>box.isEmpty()</b> will return TRUE).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoGetBoundingBoxAction</b><b>(const SbViewportRegion &amp;viewportRegion)</b> <br/> <br/> Constructor takes viewport region to use for picking. Even though the bounding box computation may not involve a window per se, some nodes need this information to determine their size and placement.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewportRegion</b><b>(const SbViewportRegion &amp;newRegion)</b> <br/> <br/> <b>const SbViewportRegion &amp;	</b><b></b><b>getViewportRegion</b><b>() const</b> <br/> <br/> Sets/returns current viewport region to use for action.</p>
<p> <br/> <br/> <b>SbBox3f	</b><b></b><b>getBoundingBox</b><b>() const</b> <br/> <br/> Returns computed bounding box in world space.</p>
<p> <br/> <br/> <b>SbXfBox3f &amp;	</b><b></b><b>getXfBoundingBox</b><b>()</b> <br/> <br/> Returns computed bounding box before transformation into world space.</p>
<p> <br/> <br/> <b>const SbVec3f &amp;	</b><b></b><b>getCenter</b><b>() const</b> <br/> <br/> Returns computed center point in world space.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setInCameraSpace</b><b>(SbBool flag)</b> <br/> <br/> Set this flag to TRUE if you want the returned bounding box to be in the space of whatever camera is in the graph. Camera space is defined to have the viewpoint at the origin, with the direction of view along the negative z axis. This space can be used to determine distances of objects from the camera.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isInCameraSpace</b><b>() const</b> <br/> <br/> Returns camera space flag.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setResetPath</b><b>(const SoPath *path, SbBool resetBefore = TRUE, ResetType what = ALL)</b> <br/> <br/> If a non-NULL path is specified, the action will reset the computed bounding box to be empty and/or the current transformation to identity. The <b>resetBefore</b> flag indicates whether to perform the reset before or after the tail node of the path is traversed.</p>
<p> <br/> <br/> <b>const SoPath *	</b><b></b><b>getResetPath</b><b>() const</b> <br/> <br/> Returns the current reset path, or NULL.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isResetPath</b><b>() const</b> <br/> <br/> Returns TRUE if the current reset path is not NULL.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isResetBefore</b><b>() const</b> <br/> <br/> Returns TRUE if the <b>resetBefore</b> flag was specified for the reset path.</p>
<p> <br/> <br/> <b>SoGetBoundingBoxAction::ResetType</b> 	<b>getWhatReset</b><b>() const</b> <br/> <br/> Returns what flags were specified to be reset for the reset path.</p>
 <h2>SEE ALSO</h2>
<p><b>SbBox3f, SbXfBox3f, SoGetMatrixAction</b></p>
