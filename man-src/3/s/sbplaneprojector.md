---
title: "SbPlaneProjector(3)"
name: "sbplaneprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbplaneprojector/"
description: "SbPlaneProjector – plane projector"
---

<p>SbPlaneProjector – plane projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbPlaneProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbPlaneProjector.h&gt;</code></pre><p>Methods from class SbPlaneProjector:</p><pre><code>SbPlaneProjector(SbBool orient = FALSE)
SbPlaneProjector(const SbPlane &amp;plane, SbBool orient = FALSE)
~SbPlaneProjector()
void setPlane(const SbPlane &amp;plane)
const SbPlane &amp; getPlane() const
void setOrientToEye(SbBool orientToEye)
SbBool isOrientToEye() const
virtual SbVec3f getVector(const SbVec2f &amp;mousePosition1, const SbVec2f &amp;mousePosition2)
virtual SbVec3f getVector(const SbVec2f &amp;mousePosition)
void setStartPosition(const SbVec2f &amp;mousePosition)
void setStartPosition(const SbVec3f &amp;point)</code></pre><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbPlaneProjector</b> projects the mouse onto a plane. This is typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbPlaneProjector</b><b>(SbBool orient = FALSE)</b> <br/> <br/> Constructor. The default plane passes through the origin and is oriented perpendicular to the Z axis.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SbPlaneProjector</b><b>(const SbPlane &amp;plane, SbBool orient = FALSE)</b> <br/> <br/> Constructor which is passed a plane. If orient to eye is TRUE, the plane will be reoriented to the eye.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbPlaneProjector</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setPlane</b><b>(const SbPlane &amp;plane)</b> <br/> <br/> <b>const SbPlane &amp;	</b><b></b><b>getPlane</b><b>() const</b> <br/> <br/> Set and get the plane to use.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setOrientToEye</b><b>(SbBool orientToEye)</b> <br/> <br/> <b>SbBool	</b><b></b><b>isOrientToEye</b><b>() const</b> <br/> <br/> Set and get whether the projector should be oriented towards the eye. If <b>orientToEye</b> is set to TRUE, the given plane's direction is ignored, and the plane will be oriented to the eye. It will pass through the same point from the origin defined by the original dir * dist. Set to FALSE if the plane's direction should remain in working space.</p>
<p> <br/> <br/> <b>virtual SbVec3f	</b><b></b><b>getVector</b><b>(const SbVec2f &amp;mousePosition1, const SbVec2f &amp;mousePosition2)</b> <br/> <br/> Get a vector on this plane given two normalized mouse positions.</p>
<p> <br/> <br/> <b>virtual SbVec3f	</b><b></b><b>getVector</b><b>(const SbVec2f &amp;mousePosition)</b> <br/> <br/> Get a vector given the current mouse point. Uses the last point on this projector from the previous call to <b>getVector()</b> or <b>setStartPostion()</b>. Do not use this if the working space transform is changing since the new point will be in a different space than the old one.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setStartPosition</b><b>(const SbVec2f &amp;mousePosition)</b> <br/> <br/> Set the initial mouse position.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setStartPosition</b><b>(const SbVec3f &amp;point)</b> <br/> <br/> Set the initial position from a point on the projector.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderPlaneProjector, SbCylinderSectionProjector, SbCylinderSheetProjector, SbLineProjector, SbSpherePlaneProjector, SbSphereProjector, SbSphereSectionProjector, SbSphereSheetProjector</b></p>
