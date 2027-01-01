---
title: "SoLineDetail(3)"
name: "solinedetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-solinedetail/"
description: "SoLineDetail – stores detail information about vertex-based shapes made of line segments"
---

<p>SoLineDetail – stores detail information about vertex-based shapes made of line segments</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoLineDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoLineDetail.h&gt;</code></pre><p>Methods from class SoLineDetail:</p><pre><code>SoLineDetail()
virtual ~SoLineDetail()
const SoPointDetail * getPoint0() const
const SoPointDetail * getPoint1() const
int32_t getLineIndex() const
int32_t getPartIndex() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a point on a line segment in a vertex-based shape made of line segments. The information includes the points at the ends of the segment, and the index of the segment within the shape.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoLineDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoLineDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>const SoPointDetail *	</b><b></b><b>getPoint0</b><b>() const</b> <br/> <br/> <b>const SoPointDetail *	</b><b></b><b>getPoint1</b><b>() const</b> <br/> <br/> These return information about the two points forming the end vertices of the line segment, represented as an <b>SoPointDetail</b>.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getLineIndex</b><b>() const</b> <br/> <br/> Returns the index of the line the segment is part of within a shape, such as the third line within an <b>SoLineSet</b>.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getPartIndex</b><b>() const</b> <br/> <br/> Returns the index of the part containing the line segment within the shape. Usually, the part index is the same as the line segment index, such as the fifth segment overall within an <b>SoLineSet</b>.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDetail, SoPickedPoint, SoPrimitiveVertex, SoVertexShape</b></p>
