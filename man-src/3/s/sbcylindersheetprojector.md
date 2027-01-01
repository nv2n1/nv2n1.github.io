---
title: "SbCylinderSheetProjector(3)"
name: "sbcylindersheetprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbcylindersheetprojector/"
description: "SbCylinderSheetProjector – cylinder-sheet projector"
---

<p>SbCylinderSheetProjector – cylinder-sheet projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbCylinderProjector &gt; SbCylinderSheetProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbCylinderSheetProjector.h&gt;</code></pre><p>Methods from class SbCylinderSheetProjector:</p><pre><code>SbCylinderSheetProjector(SbBool orientToEye = TRUE)
SbCylinderSheetProjector(const SbCylinder &amp;cyl, SbBool orientToEye = TRUE)
~SbCylinderSheetProjector()</code></pre><p>Methods from class SbCylinderProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setCylinder(const SbCylinder &amp;cyl) const SbCylinder &amp; getCylinder() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbCylinderSheetProjector</b> projects a window space point (usually based on the mouse location) onto the surface of a cylinder with a hyperbolic sheet draped over it. This allows smooth transitions onto and off of the cylinder. Two projected points can produce a rotation along the cylinder's axis. When the mouse position projects on to the sheet, the rotations will be as if the sheet is being dragged, causing the cylinder to roll beneath it.</p>
<p>Incremental changes (delta rotation) can be computed during interactive sessions. Cylinder projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbCylinderSheetProjector</b><b>(SbBool orientToEye = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>SbCylinderSheetProjector</b><b>(const SbCylinder &amp;cyl, SbBool orientToEye = TRUE)</b> <br/> <br/> Constructors. The first uses a default cylinder aligned with the Y axis with radius 1.0; the cylinder is supplied in the second. The <b>orientToEye</b> parameter determines whether the sheet is perpendicular to the eye, or perpendicular to the cylinder's Z axis. Setting that parameter to TRUE (the default) specifies that the plane be perpendicular to the eye, which is most often the desired behavior.</p>
<p>The default view volume is undefined, and the working space is identity.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbCylinderSheetProjector</b><b>()</b> <br/> <br/> Destructor.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderSectionProjector, SbCylinderPlaneProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereProjector, SbSphereSectionProjector, SbSphereSheetProjector</b></p>
