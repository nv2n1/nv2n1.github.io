---
title: "SoFaceDetail(3)"
name: "sofacedetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofacedetail/"
description: "SoFaceDetail – stores detail information about vertex-based shapes made of faces"
---

<p>SoFaceDetail – stores detail information about vertex-based shapes made of faces</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoFaceDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoFaceDetail.h&gt;</code></pre><p>Methods from class SoFaceDetail:</p><pre><code>SoFaceDetail()
virtual ~SoFaceDetail()
long getNumPoints() const
const SoPointDetail * getPoint(int i) const
int32_t getFaceIndex() const
int32_t getPartIndex() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a point on a face in a vertex-based shape made of faces. The information includes the number of points in the face, the points forming the vertices of the face, and the index of the face within the shape.</p>
<p>Note that when an <b>SoFaceDetail</b> is returned from picking (in an <b>SoPickedPoint</b>), it will contain details for all points defining the face that was intersected. However, when an <b>SoFaceDetail</b> is created for a triangle produced during primitive generation (in an <b>SoPrimitiveVertex</b>), it will contain details for only the three vertices of the triangle.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoFaceDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoFaceDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>long	</b><b></b><b>getNumPoints</b><b>() const</b> <br/> <br/> Returns the number of points in the face.</p>
<p> <br/> <br/> <b>const SoPointDetail *	</b><b></b><b>getPoint</b><b>(int i) const</b> <br/> <br/> Returns information about the point forming the <b>i</b>'th vertex of the face, represented as an <b>SoPointDetail</b>.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getFaceIndex</b><b>() const</b> <br/> <br/> Returns the index of the face within the shape.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getPartIndex</b><b>() const</b> <br/> <br/> Returns the index of the part containing the face within the shape.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDetail, SoPickedPoint, SoPrimitiveVertex, SoVertexShape</b></p>
