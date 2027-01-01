---
title: "SbLineProjector(3)"
name: "sblineprojector"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sblineprojector/"
description: "SbLineProjector – line projector"
---

<p>SbLineProjector – line projector</p> <h2>INHERITS FROM</h2>
<p>SbProjector &gt; SbLineProjector</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/projectors/SbLineProjector.h&gt;</code></pre><p>Methods from class SbLineProjector:</p><pre><code>SbLineProjector()
~SbLineProjector()
void setLine(const SbLine &amp;line)
const SbLine &amp; getLine() const
virtual SbVec3f getVector(const SbVec2f &amp;mousePosition1, const SbVec2f &amp;mousePosition2)
virtual SbVec3f getVector(const SbVec2f &amp;mousePosition)
void setStartPosition(const SbVec2f &amp;mousePosition)
void setStartPosition(const SbVec3f &amp;point)</code></pre><p>Methods from class SbProjector:</p><p>virtual SbVec3f project(const SbVec2f &amp;point) virtual void setViewVolume(const SbViewVolume &amp;vol) const SbViewVolume &amp; getViewVolume() const virtual void setWorkingSpace(const SbMatrix &amp;space) const SbMatrix &amp; getWorkingSpace() const virtual SbProjector * copy() const</p><h2>DESCRIPTION</h2>
<p><b>SbLineProjector</b> projects a 2D point, typically the location of the cursor, onto a 3D line.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbLineProjector</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>~SbLineProjector</b><b>()</b> <br/> <br/> Constructor and destructor. The default line passes through the origin and is aligned with the Y axis.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setLine</b><b>(const SbLine &amp;line)</b> <br/> <br/> <b>const SbLine &amp;	</b><b></b><b>getLine</b><b>() const</b> <br/> <br/> Set and get the line on which to project 2D points.</p>
<p> <br/> <br/> <b>virtual SbVec3f	</b><b></b><b>getVector</b><b>(const SbVec2f &amp;mousePosition1, const SbVec2f &amp;mousePosition2)</b> <br/> <br/> Get a vector on this line given two normalized mouse points.</p>
<p> <br/> <br/> <b>virtual SbVec3f	</b><b></b><b>getVector</b><b>(const SbVec2f &amp;mousePosition)</b> <br/> <br/> Get a vector given the current mouse point. Uses the last point on this projector from the previous call to <b>getVector()</b> or <b>setStartPostion()</b>. Do not use this if the working space transform is changing since the new point will be in a different space than the old one.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setStartPosition</b><b>(const SbVec2f &amp;mousePosition)</b> <br/> <br/> Set the initial position from a mouse position.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setStartPosition</b><b>(const SbVec3f &amp;point)</b> <br/> <br/> Set the initial position from a point on the projector.</p>
 <h2>SEE ALSO</h2>
<p><b>SbCylinderProjector, SbCylinderPlaneProjector, SbCylinderSectionProjector, SbCylinderSheetProjector, SbPlaneProjector, SbSpherePlaneProjector, SbSphereProjector, SbSphereSectionProjector, SbSphereSheetProjector</b></p>
