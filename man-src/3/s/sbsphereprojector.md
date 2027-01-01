---
title: "SbSphereProjector(3)"
name: "sbsphereprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbsphereprojector/"
description: "SbSphereProjector – sphere projector"
---

<p>SbSphereProjector – sphere projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbSphereProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbSphereProjector.h&gt;</code></pre><p>Methods from class SbSphereProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setSphere(const SbSphere &amp;sph) const SbSphere &amp; getSphere() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbSphereProjector</b> is an abstract base class for projectors that use a sphere in their projection. Sphere projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>SbVec3f	</b><b></b><b>projectAndGetRotation</b><b>(const SbVec2f &amp;point, SbRotation &amp;rot)</b> <br/> <br/> Apply the projector using the given point, returning the point in three dimensions that it projects to. This also returns in <b>rot</b> a rotation on the surface of the sphere from the last projected point to this one. The passed <b>point</b> should be normalized (i.e. lie in the range [0.0,1.0]), with (0,0) at the lower-left.</p>
<p> <br/> <br/> <b>virtual SbRotation	</b><b></b><b>getRotation</b><b>(const SbVec3f &amp;point1, const SbVec3f &amp;point2)</b> <br/> <br/> Get a rotation given two points on this sphere projector. The rotation will be on the surface of the sphere.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setSphere</b><b>(const SbSphere &amp;sph)</b> <br/> <br/> <b>const SbSphere &amp;	</b><b></b><b>getSphere</b><b>() const</b> <br/> <br/> Set and get the sphere on which to project points. The default sphere has radius 1.0.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setOrientToEye</b><b>(SbBool orientToEye)</b> <br/> <br/> <b>SbBool	</b><b></b><b>isOrientToEye</b><b>() const</b> <br/> <br/> Set and get whether the projector should always be oriented towards the eye. Set to FALSE if the tolerance should be evaluated in working space.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFront</b><b>(SbBool isFront)</b> <br/> <br/> <b>SbBool	</b><b></b><b>isFront</b><b>() const</b> <br/> <br/> <b>SbBool	</b><b></b><b>isPointInFront</b><b>(const SbVec3f &amp;point) const</b> <br/> <br/> Set and get whether the projector should intersect the half of the sphere that faces the eye. Set to FALSE if the projector should intersect with the rear half.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderPlaneProjector, SbCylinderSectionProjector, SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereSectionProjector, SbSphereSheetProjector</b></p>
