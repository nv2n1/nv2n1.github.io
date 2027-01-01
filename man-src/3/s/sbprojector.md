---
title: "SbProjector(3)"
name: "sbprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbprojector/"
description: "SbProjector – base class for representing projectors"
---

<p>SbProjector – base class for representing projectors</p> <h2>INHERITS FROM</h2>
<p>SbProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbProjector.h&gt;</code></pre><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbProjector</b> is the base class for all projector classes. Projector classes are used to convert from window space (usually based on the mouse location) into a 3D point. This is done by projecting the window coordinate as a 3D vector onto a geometric function in 3-space, and computing the intersection point. Most projectors actually compute incremental changes and produce incremental rotations and translation as needed. Projectors are used to write 3D interactive manipulators and viewers.</p> <h2>METHODS</h2><p><b>virtual SbVec3f	</b><b></b><b>project</b><b>(const SbVec2f &amp;point)</b> <br/> <br/> Apply the projector using the given point, returning the point in three dimensions that it projects to. The point should be normalized (lie in the range [0.0,1.0]), with (0,0) at the lower-left.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>setViewVolume</b><b>(const SbViewVolume &amp;vol)</b> <br/> <br/> <b>const SbViewVolume &amp;	</b><b></b><b>getViewVolume</b><b>() const</b> <br/> <br/> Set and get the view volume to use for the projection. This is typically supplied from <b>SoCamera::getViewVolume()</b>.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>setWorkingSpace</b><b>(const SbMatrix &amp;space)</b> <br/> <br/> <b>const SbMatrix &amp;	</b><b></b><b>getWorkingSpace</b><b>() const</b> <br/> <br/> Set and get the transform space to work in. This matrix should transform working space coordinates into world space. The default matrix is identity, meaning that the default working space is world space.</p>
<p> <br/> <br/> <b>virtual SbProjector *	</b><b></b><b>copy</b><b>() const</b> <br/> <br/> Creates and returns an exact copy of the projector.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderPlaneProjector, SbCylinderSectionProjector, SbCylinderSheetProjector, SbLineProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereProjector, SbSphereSectionProjector,</b> <b>SbSphereSheetProjector</b></p>
