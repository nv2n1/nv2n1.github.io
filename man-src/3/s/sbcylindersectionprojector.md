---
title: "SbCylinderSectionProjector(3)"
name: "sbcylindersectionprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbcylindersectionprojector/"
description: "SbCylinderSectionProjector – cylinder-section projector"
---

<p>SbCylinderSectionProjector – cylinder-section projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbCylinderProjector &gt; SbCylinderSectionProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbCylinderSectionProjector.h&gt;</code></pre><p>Methods from class SbCylinderSectionProjector:</p><pre><code>SbCylinderSectionProjector(float edgeTol = .9, SbBool orientToEye = TRUE)
SbCylinderSectionProjector(const SbCylinder &amp;cyl, float edgeTol = .9, SbBool orientToEye = TRUE)
~SbCylinderSectionProjector()
void setTolerance(float edgeTol)
float getTolerance() const
SbBool isWithinTolerance(const SbVec3f &amp;point)</code></pre><p>Methods from class SbCylinderProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setCylinder(const SbCylinder &amp;cyl) const SbCylinder &amp; getCylinder() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbCylinderSectionProjector</b> projects a window space point (usually based on the mouse location) onto the section of a cylinder that has been sliced by a plane. Two projected points can produce a rotation along the cylinder's axis. The tolerance slice can be specified as a fraction of the radius of the cylinder. The projection point will not extend beyond the sliced portion of the cylinder.</p>
<p>Incremental changes (delta rotation) can be computed during interactive sessions. Cylinder projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbCylinderSectionProjector</b><b>(float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>SbCylinderSectionProjector</b><b>(const SbCylinder &amp;cyl, float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> Constructors. The first uses a default cylinder aligned with the Y axis with radius 1.0; the cylinder is supplied in the second. The position of the plane which slices the cylinder into a section is specified as a fraction of the cylinder radius with the parameter <b>edgeTol</b>. A tolerance value of 1.0 positions the plane down the center of the cylinder. A tolerance value of 0.5 defines the longitudinal plane halfway between the center and the outside edge of the cylinder. The default value is .9, so that almost half the cylinder is in front of the plane. The <b>orientToEye</b> parameter determines whether the plane is perpendicular to the eye, or perpendicular to the cylinder's Z axis. Setting that parameter to TRUE (the default) specifies that the plane be perpendicular to the eye, which is most often the desired behavior.</p>
<p>The default view volume is undefined, and the working space is identity.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbCylinderSectionProjector</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTolerance</b><b>(float edgeTol)</b> <br/> <br/> <b>float	</b><b></b><b>getTolerance</b><b>() const</b> <br/> <br/> Set and get the edge tolerance as a fraction of the radius of the cylinder. If this is 1.0, the projector is a half cylinder. If this is .1, the projector is a slice of the cylinder with radius .1*radius. Default is .9.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isWithinTolerance</b><b>(const SbVec3f &amp;point)</b> <br/> <br/> Find whether this point on the cylinder or tolerance plane is within tolerance.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderPlaneProjector, SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereProjector, SbSphereSectionProjector, SbSphereSheetProjector</b></p>
