---
title: "SbSphereSheetProjector(3)"
name: "sbspheresheetprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbspheresheetprojector/"
description: "SbSphereSheetProjector – sphere-sheet projector"
---

<p>SbSphereSheetProjector – sphere-sheet projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbSphereProjector &gt; SbSphereSheetProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbSphereSheetProjector.h&gt;</code></pre><p>Methods from class SbSphereSheetProjector:</p><pre><code>SbSphereSheetProjector(SbBool orientToEye = TRUE)
SbSphereSheetProjector(const SbSphere &amp;sph, SbBool orientToEye = TRUE)
~SbSphereSheetProjector()</code></pre><p>Methods from class SbSphereProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setSphere(const SbSphere &amp;sph) const SbSphere &amp; getSphere() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbSphereSheetProjector</b> projects a window space point (usually based on the mouse location) onto the surface of a sphere with a hyperbolic sheet draped over it. This allows smooth transitions onto and off of the sphere. Two projected points can produce a rotation about the sphere's center. When the mouse position projects on to the sheet, the rotations will be as if the sheet is being dragged, causing the sphere to roll beneath it.</p>
<p>Incremental changes (delta rotation) can be computed during interactive sessions. Sphere projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbSphereSheetProjector</b><b>(SbBool orientToEye = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>SbSphereSheetProjector</b><b>(const SbSphere &amp;sph, SbBool orientToEye = TRUE)</b> <br/> <br/> Constructors. The first uses a default sphere centered at the origin with radius 1.0; the sphere is supplied in the second. The <b>orientToEye</b> parameter determines whether the sheet is perpendicular to the eye, or perpendicular to the sphere's Z axis. Setting that parameter to TRUE (the default) specifies that the sheet be perpendicular to the eye, which is most often the desired behavior.</p>
<p>The default view volume is undefined, and the working space is identity.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbSphereSheetProjector</b><b>()</b> <br/> <br/> Destructor.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderPlaneProjector, SbCylinderSectionProjector, SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector</b></p>
