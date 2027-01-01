---
title: "SoCubeDetail(3)"
name: "socubedetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-socubedetail/"
description: "SoCubeDetail – stores detail information about the SoCube node"
---

<p>SoCubeDetail – stores detail information about the SoCube node</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoCubeDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoCubeDetail.h&gt;</code></pre><p>Methods from class SoCubeDetail:</p><pre><code>SoCubeDetail()
virtual ~SoCubeDetail()
int getPart() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a point on a cube. It contains the part of the cube that was hit.</p>
<p>Part values are as follows:</p>
<pre>0	Front
1	Back
2	Left
3	Right
4	Top
5	Bottom
</pre> <h2>METHODS</h2><p><b>	</b><b></b><b>SoCubeDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoCubeDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getPart</b><b>() const</b> <br/> <br/> Returns the part in the detail.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoCube, SoDetail, SoPickedPoint, SoPrimitiveVertex</b></p>
