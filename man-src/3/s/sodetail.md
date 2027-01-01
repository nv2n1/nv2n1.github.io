---
title: "SoDetail(3)"
name: "sodetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodetail/"
description: "SoDetail – base class for describing detail information about a shape node"
---

<p>SoDetail – base class for describing detail information about a shape node</p> <h2>INHERITS FROM</h2>
<p>SoDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoDetail.h&gt;</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const static SoType getClassTypeId() virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p><b>SoDetail</b> is the abstract base class for all detail classes. A detail contains shape-specific information about a particular shape during picking and primitive generation. Subclasses store information based on the particular type of shape.</p> <h2>METHODS</h2><p><b>SoDetail *	</b><b></b><b>copy</b><b>() const</b> <br/> <br/> Returns an instance that is a copy of this instance. The caller is responsible for deleting the copy when it is no longer needed.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
<p> <br/> <br/> <b>virtual SoType	</b><b></b><b>getTypeId</b><b>() const</b> <br/> <br/> Returns the type identifier for a specific instance.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>isOfType</b><b>(SoType type) const</b> <br/> <br/> Returns TRUE if this object is of the type specified in <b>type</b> or is derived from that type. Otherwise, it returns FALSE.</p>
 <h2>SEE ALSO</h2>
<p><b>SoConeDetail, SoCubeDetail, SoCylinderDetail, SoDetailList, SoFaceDetail, SoLineDetail, SoNodeKitDetail, SoPickedPoint, SoPointDetail, SoPrimitiveVertex, SoTextDetail</b></p>
