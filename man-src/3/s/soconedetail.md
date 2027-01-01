---
title: "SoConeDetail(3)"
name: "soconedetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soconedetail/"
description: "SoConeDetail – stores detail information about the SoCone node"
---

<p>SoConeDetail – stores detail information about the SoCone node</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoConeDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoConeDetail.h&gt;</code></pre><p>Methods from class SoConeDetail:</p><pre><code>SoConeDetail()
virtual ~SoConeDetail()
int getPart() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a point on a cone. It contains the part of the cone that was hit (sides or bottom).</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoConeDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoConeDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getPart</b><b>() const</b> <br/> <br/> Returns the part in the detail. The returned value is one of the <b>SoCone</b> part flags.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoCone, SoDetail, SoPickedPoint, SoPrimitiveVertex</b></p>
