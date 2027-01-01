---
title: "SoNodeKitDetail(3)"
name: "sonodekitdetail"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonodekitdetail/"
description: "SoNodeKitDetail – stores detail information about a nodekit"
---

<p>SoNodeKitDetail – stores detail information about a nodekit</p> <h2>INHERITS FROM</h2>
<p>SoDetail &gt; SoNodeKitDetail</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/details/SoNodeKitDetail.h&gt;</code></pre><p>Methods from class SoNodeKitDetail:</p><p>SoNodeKitDetail() virtual ~SoNodeKitDetail() SoBaseKit * getNodeKit() const SoNode * getPart() const const SbName &amp; getPartName() const</p><p>Methods from class SoDetail:</p><p>SoDetail * copy() const static SoType getClassTypeId() virtual SoType getTypeId() const SbBool isOfType(SoType type) const</p><h2>DESCRIPTION</h2>
<p>This class contains detail information about a nodekit. This consists of a pointer to the nodekit, a pointer to the child part within the nodekit, and the name of the child part.</p>
<p>During a pick action, each nodekit along the picked path creates its own <b>SoNodeKitDetail</b>. Together, the full set of details gives you complete picture of the pickpath.</p>
<p>Since nodekits have hidden children (See the reference page for <b>SoBaseKit</b>), a regular <b>SoPath</b> ends at the topmost nodekit in the path. If you cast the pickpath from an <b>SoPath</b> pointer to an <b>SoNodeKitPath</b> pointer, you can then retrieve all nodekits along the path and examine their corresponding details.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoNodeKitDetail</b><b>()</b> <br/> <br/> <b>virtual 	</b><b></b><b>~SoNodeKitDetail</b><b>()</b> <br/> <br/> Constructor and destructor.</p>
<p> <br/> <br/> <b>SoBaseKit *	</b><b></b><b>getNodeKit</b><b>() const</b> <br/> <br/> Returns a pointer to the nodekit that created this detail.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getPart</b><b>() const</b> <br/> <br/> Returns a pointer to the part selected within the nodekit that created this detail.</p>
<p> <br/> <br/> <b>const SbName &amp;	</b><b></b><b>getPartName</b><b>() const</b> <br/> <br/> Returns the name of the part selected within the nodekit that created this detail. (See <b>SoRayPickAction</b> in the ACTIONS section of the <b>SoBaseKit</b> reference page for more information).</p>
 <h2>SEE ALSO</h2>
<p><b>SoBaseKit, SoNodeKitPath, SoDetail, SoPickedPoint</b></p>
