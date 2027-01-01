---
title: "SbCylinderPlaneProjector(3)"
name: "sbcylinderplaneprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbcylinderplaneprojector/"
description: "SbCylinderPlaneProjector – cylinder-plane projector"
---

<p>SbCylinderPlaneProjector – cylinder-plane projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbCylinderProjector &gt; SbCylinderSectionProjector &gt; SbCylinderPlaneProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbCylinderPlaneProjector.h&gt;</code></pre><p>Methods from class SbCylinderPlaneProjector:</p><pre><code>SbCylinderPlaneProjector(float edgeTol = .9, SbBool orientToEye = TRUE)
SbCylinderPlaneProjector(const SbCylinder &amp;cyl, float edgeTol = .9, SbBool orientToEye = TRUE)
~SbCylinderPlaneProjector()</code></pre><p>Methods from class SbCylinderSectionProjector:</p><pre><code>void setTolerance(float edgeTol)
float getTolerance() const
SbBool isWithinTolerance(const SbVec3f &amp;point)</code></pre><p>Methods from class SbCylinderProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setCylinder(const SbCylinder &amp;cyl) const SbCylinder &amp; getCylinder() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbCylinderPlaneProjector</b> projects a window space point (usually based on the mouse location) onto a surface defined by a cylinder and plane cutting through the cylinder. Two projected points can produce a rotation along the cylinder's axis. When the mouse position projects onto the plane, the rotations will be as if the plane is being dragged, causing the cylinder to roll beneath it.</p>
<p>Incremental changes (delta rotation) can be computed during interactive sessions. Cylinder projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbCylinderPlaneProjector</b><b>(float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>SbCylinderPlaneProjector</b><b>(const SbCylinder &amp;cyl, float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> Constructors. The first uses a default cylinder aligned with the Y axis with radius 1.0; the cylinder is supplied in the second. The position of the plane is specified as a fraction of the cylinder radius with the parameter <b>edgeTol</b>. A tolerance value of 1.0 positions the plane down the center of the cylinder. A tolerance value of 0.5 defines the longitudinal plane halfway between the center and the outside edge of the cylinder. The default value is .9, so that almost half the cylinder is in front of the plane. The <b>orientToEye</b> parameter determines whether the plane is perpendicular to the eye, or perpendicular to the cylinder's Z axis. Setting that parameter to TRUE (the default) specifies that the plane be perpendicular to the eye, which is most often the desired behavior.</p>
<p>The default view volume is undefined, and the working space is identity.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbCylinderPlaneProjector</b><b>()</b> <br/> <br/> Destructor.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereProjector, SbSphereSectionProjector, SbSphereSheetProjector</b></p>
