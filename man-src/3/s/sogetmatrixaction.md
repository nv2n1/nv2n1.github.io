---
title: "SoGetMatrixAction(3)"
name: "sogetmatrixaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sogetmatrixaction/"
description: "SoGetMatrixAction – computes transformation matrix for subgraph"
---

<p>SoGetMatrixAction – computes transformation matrix for subgraph</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoGetMatrixAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoGetMatrixAction.h&gt;</code></pre><p>Methods from class SoGetMatrixAction:</p><pre><code>SoGetMatrixAction(const SbViewportRegion &amp;newRegion)
void setViewportRegion(const SbViewportRegion &amp;newRegion)
const SbViewportRegion &amp; getViewportRegion() const
SbMatrix &amp; getMatrix()
SbMatrix &amp; getInverse()
SbMatrix &amp; getTextureMatrix()
SbMatrix &amp; getTextureInverse()</code></pre><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This action computes transformation matrices for a given subgraph. It computes the cumulative transformation matrix and its inverse, along with a cumulative texture transformation matrix and its inverse.</p>
<p>This action is unlike most others in that it does not traverse downwards from groups. When applied to a node, it computes the matrix for just that node. (This makes sense for transformation nodes, but not for others, really.) It is much more useful when applied to a path. When applied to a path, it gathers the transformation info for all nodes in the path and those that affect nodes in the path, but it stops when it hits the last node in the path; it does not traverse downwards from it as other actions (such as rendering) do. This behavior makes the most sense for this action.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoGetMatrixAction</b><b>(const SbViewportRegion &amp;newRegion)</b> <br/> <br/> Constructor takes viewport region to use for picking. Even though the matrix computation may not involve a window per se, some nodes need this information to determine their placement.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setViewportRegion</b><b>(const SbViewportRegion &amp;newRegion)</b> <br/> <br/> <b>const SbViewportRegion &amp;	</b><b></b><b>getViewportRegion</b><b>() const</b> <br/> <br/> Sets/returns current viewport region to use for action.</p>
<p> <br/> <br/> <b>SbMatrix &amp;	</b><b></b><b>getMatrix</b><b>()</b> <br/> <br/> <b>SbMatrix &amp;	</b><b></b><b>getInverse</b><b>()</b> <br/> <br/> Returns cumulative transformation matrix and its inverse. Warning: the matrices returned by these routines should not be changed (unless you are implementing your own transformation nodes).</p>
<p> <br/> <br/> <b>SbMatrix &amp;	</b><b></b><b>getTextureMatrix</b><b>()</b> <br/> <br/> <b>SbMatrix &amp;	</b><b></b><b>getTextureInverse</b><b>()</b> <br/> <br/> Returns cumulative texture transformation matrix and its inverse. Warning: the matrices returned by these routines should not be changed (unless you are implementing your own transformation nodes).</p>
 <h2>SEE ALSO</h2>
<p><b>SoGetBoundingBoxAction</b></p>
