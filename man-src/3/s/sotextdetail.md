---
title: "SoTextDetail(3)"
name: "sotextdetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotextdetail/"
description: "SoTextDetail – stores detail information about a text node"
---

<p>SoTextDetail – stores detail information about a text node</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoTextDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoTextDetail.h&gt;</code></pre><p>Methods from class SoTextDetail:</p><pre><code>SoTextDetail()
virtual ~SoTextDetail()
int32_t getStringIndex() const
int32_t getCharacterIndex() const
SoText3::Part getPart() const
SbBox3f getBoundingBox() const
SbXfBox3f getXfBoundingBox() const
static SoType getClassTypeId()</code></pre><p>Methods from class SoDetail:</p><p>SoDetail * copy() const virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a point on a text shape (<b>SoText2</b> or <b>SoText3</b>). It contains the part of the text, string, and character that were hit or generated.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTextDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoTextDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getStringIndex</b><b>() const</b> <br/> <br/> Returns the index of the relevant string within a multiple-value <b>string</b> field of a text node.</p>
<p> <br/> <br/> <b>int32_t	</b><b></b><b>getCharacterIndex</b><b>() const</b> <br/> <br/> Returns the index of the relevant character within the string. For example, if the character of detail was the &quot;u&quot; within &quot;Splurmph&quot;, the character index would be 3.</p>
<p> <br/> <br/> <b>SoText3::Part	</b><b></b><b>getPart</b><b>() const</b> <br/> <br/> For <b>SoText3</b>, this returns which part was picked or generated.</p>
<p> <br/> <br/> <b>SbBox3f	</b><b></b><b>getBoundingBox</b><b>() const</b> <br/> <br/> <b>SbXfBox3f	</b><b></b><b>getXfBoundingBox</b><b>() const</b> <br/> <br/> When the detail is returned from picking, these return the object-space bounding box of the character that was intersected. Otherwise, they return an empty box. The second method returns an <b>SbXfBox3f</b> instead of a <b>SbBox3f</b>. These methods are implemented only for 3D text.</p>
<p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns type identifier for this class.</p>
 <h2>SEE ALSO</h2>
<p><b>SoText2, SoText3, SoDetail, SoPickedPoint, SoPrimitiveVertex</b></p>
