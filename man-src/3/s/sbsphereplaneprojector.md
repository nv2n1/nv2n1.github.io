---
title: "SbSpherePlaneProjector(3)"
name: "sbsphereplaneprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbsphereplaneprojector/"
description: "SbSpherePlaneProjector – sphere-plane projector"
---

<p>SbSpherePlaneProjector – sphere-plane projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbSphereProjector &gt; SbSphereSectionProjector &gt; SbSpherePlaneProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbSpherePlaneProjector.h&gt;</code></pre><p>Methods from class SbSpherePlaneProjector:</p><pre><code>SbSpherePlaneProjector(float edgeTol = .9, SbBool orientToEye = TRUE)
SbSpherePlaneProjector(const SbSphere &amp;sph, float edgeTol = .9, SbBool orientToEye = TRUE)
~SbSpherePlaneProjector()</code></pre><p>Methods from class SbSphereSectionProjector:</p><pre><code>void setTolerance(float edgeTol)
float getTolerance() const
void setRadialFactor(float radialFactor = 0.0)
float getRadialFactor() const
SbBool isWithinTolerance(const SbVec3f &amp;point)</code></pre><p>Methods from class SbSphereProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setSphere(const SbSphere &amp;sph) const SbSphere &amp; getSphere() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbSpherePlaneProjector</b> projects a window space point (usually based on the mouse location) onto a surface defined by a sphere and plane cutting through the sphere. Two projected points can produce a rotation about the sphere's center. When the mouse position projects onto the plane, the rotations will be as if the plane is being dragged, causing the sphere to roll beneath it.</p>
<p>Incremental changes (delta rotation) can be computed during interactive sessions. Sphere projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbSpherePlaneProjector</b><b>(float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>SbSpherePlaneProjector</b><b>(const SbSphere &amp;sph, float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> Constructors. The first uses a default sphere centered at the origin with radius 1.0; the sphere is supplied in the second. The position of the plane is specified as a fraction of the sphere radius with the parameter <b>edgeTol</b>. A tolerance value of 1.0 positions the plane down the center of the sphere. A tolerance value of 0.5 defines the longitudinal plane halfway between the center and the outside edge of the sphere. The default value is .9, so that almost half the sphere is in front of the plane. The <b>orientToEye</b> parameter determines whether the plane is perpendicular to the eye, or perpendicular to the sphere's Z axis. Setting that parameter to TRUE (the default) specifies that the plane be perpendicular to the eye, which is most often the desired behavior.</p>
<p>The default view volume is undefined, and the working space is identity.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbSpherePlaneProjector</b><b>()</b> <br/> <br/> Destructor.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderPlaneProjector, SbCylinderSectionProjector, SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSphereSheetProjector</b></p>
