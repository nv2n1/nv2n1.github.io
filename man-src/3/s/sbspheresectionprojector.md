---
title: "SbSphereSectionProjector(3)"
name: "sbspheresectionprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbspheresectionprojector/"
description: "SbSphereSectionProjector – sphere-section projector"
---

<p>SbSphereSectionProjector – sphere-section projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbSphereProjector &gt; SbSphereSectionProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbSphereSectionProjector.h&gt;</code></pre><p>Methods from class SbSphereSectionProjector:</p><pre><code>SbSphereSectionProjector(float edgeTol = .9, SbBool orientToEye = TRUE)
SbSphereSectionProjector(const SbSphere &amp;sph, float edgeTol = .9, SbBool orientToEye = TRUE)
~SbSphereSectionProjector()
void setTolerance(float edgeTol)
float getTolerance() const
void setRadialFactor(float radialFactor = 0.0)
float getRadialFactor() const
SbBool isWithinTolerance(const SbVec3f &amp;point)</code></pre><p>Methods from class SbSphereProjector:</p><p>SbVec3f projectAndGetRotation(const SbVec2f &amp;point, SbRotation &amp;rot) virtual SbRotation getRotation(const SbVec3f &amp;point1, const SbVec3f &amp;point2) void setSphere(const SbSphere &amp;sph) const SbSphere &amp; getSphere() const void setOrientToEye(SbBool orientToEye) SbBool isOrientToEye() const void setFront(SbBool isFront) SbBool isFront() const SbBool isPointInFront(const SbVec3f &amp;point) const</p><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbSphereSectionProjector</b> projects a window space point (usually based on the mouse location) onto the section of a sphere that has been sliced by a plane. Two projected points can produce a rotation about the sphere's center. The tolerance slice can be specified as a fraction of the radius of the sphere. The projection point will not extend beyond the sliced portion of the sphere.</p>
<p>Incremental changes (delta rotation) can be computed during interactive sessions. Sphere projectors are typically used to write interactive 3D manipulators and viewers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbSphereSectionProjector</b><b>(float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> <b>	</b><b></b><b>SbSphereSectionProjector</b><b>(const SbSphere &amp;sph, float edgeTol = .9, SbBool orientToEye = TRUE)</b> <br/> <br/> Constructors. The first uses a default sphere centered at the origin with radius 1.0; the sphere is supplied in the second. The position of the plane which slices the sphere into a section is specified as a fraction of the sphere radius with the parameter <b>edgeTol</b>. A tolerance value of 1.0 positions the plane down the center of the sphere. A tolerance value of 0.5 defines the longitudinal plane halfway between the center and the outside edge of the sphere. The default value is .9, so that almost half the sphere is in front of the plane. The <b>orientToEye</b> parameter determines whether the plane is perpendicular to the eye, or perpendicular to the sphere's Z axis. Setting that parameter to TRUE (the default) specifies that the plane be perpendicular to the eye, which is most often the desired behavior.</p>
<p>The default view volume is undefined, and the working space is identity.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SbSphereSectionProjector</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setTolerance</b><b>(float edgeTol)</b> <br/> <br/> <b>float	</b><b></b><b>getTolerance</b><b>() const</b> <br/> <br/> Set and get the edge tolerance as a fraction of the radius of the sphere. If this is 1.0, the projector is a hemisphere. If this is .1, the projector is a slice of the sphere with radius .1*radius. Default is .9.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setRadialFactor</b><b>(float radialFactor = 0.0)</b> <br/> <br/> <b>float	</b><b></b><b>getRadialFactor</b><b>() const</b> <br/> <br/> Set and get the radial rotation factor. When the mouse is dragged off the edge of the sphere, the mouse motion can be classified as either tangential (moving in a circle around the sphere) or radial (moving toward or away from the center). The tangential motion will always map to a rotation around the center, (like the hands of a clock). The radial motion, by default, has no effect. But if you set the <b>radialFactor</b> to be &gt; 0.0, this motion will make the sphere rotate as if the mouse is pulling the top of the sphere out toward the mouse. If <b>radialFactor</b> = 1.0, then pulling has a `normal' feel (that is, the mouse motion causes the same amount of rotation as if you had rotated by hitting the actual surface of the sphere). Default is 0.0</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isWithinTolerance</b><b>(const SbVec3f &amp;point)</b> <br/> <br/> Find whether this point on the sphere or tolerance plane is within tolerance.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderSectionProjector, SbCylinderPlaneProjector, SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereSheetProjector</b></p>
