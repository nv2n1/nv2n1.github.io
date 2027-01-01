---
title: "SoCylinderDetail(3)"
name: "socylinderdetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socylinderdetail/"
description: "SoCylinderDetail – stores detail information about the SoCylinder node"
---

<p>SoCylinderDetail – stores detail information about the SoCylinder node</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoCylinderDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoCylinderDetail.h&gt;</code></pre><p>Methods from class SoCylinderDetail:</p><pre><code>SoCylinderDetail()
virtual ~SoCylinderDetail()
int getPart() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a point on a cylinder. It contains the part of the cylinder that was hit (sides, top, or bottom).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoCylinderDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoCylinderDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getPart</b><b>() const</b> <br/> <br/> Returns the part in the detail. The returned value is one of the <b>SoCylinder</b> part flags.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoCylinder, SoDetail, SoPickedPoint, SoPrimitiveVertex</b></p>
