---
title: "SoAction(3)"
name: "soaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soaction/"
description: "SoAction – abstract base class for all actions"
---

<p>SoAction – abstract base class for all actions</p> <h2>INHERITS FROM</h2>
<p>SoAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoAction.h&gt;</code></pre><p>Methods from class SoAction:</p><pre><code>virtual ~SoAction()
virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p><b>SoAction</b> is the abstract base class for all actions. Classes derived from <b>SoAction</b> define operations to be applied at each node encountered during traversal of a scene graph. The function that gets called to implement the action for a particular node type is determined by a lookup table in the global database.</p> <h2>METHODS</h2><p><b>virtual 	</b><b></b><b>~SoAction</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>virtual void	</b><b></b><b>apply</b><b>(SoNode *node)</b> <br/> <br/> <b>virtual void	</b><b></b><b>apply</b><b>(SoPath *path)</b> <br/> <br/> <b>virtual void	</b><b></b><b>apply</b><b>(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)</b> <br/> <br/> Initiates an action on the graph defined either by a node, path, or list of paths. TRUE can be passed for the <b>obeysRules</b> flag if the given path list has the following 4 properties:</p>
<pre>1 - All paths have the same head node
2 - Paths are sorted in traversal order
3 - If one path ends at node <i>A</i>, no other path
    continues through <i>A</i>
4 - No two paths are the same
</pre><p><br/>
These rules will be obeyed by path lists returned by picking and by searches for non-group nodes.</p><p> <br/> <br/> <b>static SoType	</b><b></b><b>getClassTypeId</b><b>()</b> <br/> <br/> Returns the type identifier for this class.</p>
<p> <br/> <br/> <b>virtual SoType	</b><b></b><b>getTypeId</b><b>()</b> <br/> <br/> Returns the type identifier for a specific instance.</p>
<p> <br/> <br/> <b>virtual SbBool	</b><b></b><b>isOfType</b><b>(SoType type)</b> <br/> <br/> Returns TRUE if this instance is of the type specified in <b>type</b> or is derived from that type. Otherwise, it returns FALSE. For example,</p>
<pre><b></b>
<b>actionPtr-&gt;isOfType(SoGetMatrixAction::getClassTypeId())</b>
<b></b></pre><p><br/>
returns TRUE if <b>actionPtr</b> is an instance of <b>SoGetMatrixAction</b> or one of its subclasses.</p><p> <br/> <br/> <b>virtual void	</b><b></b><b>invalidateState</b><b>()</b> <br/> <br/> Invalidates the current traversal state in the action, forcing it to be recreated when the action is next applied. This is typically unnecessary in most applications.</p>
 <h2>SEE ALSO</h2>
<p><b>SoNode, SoPath, SoPathList, SoCallbackAction, SoGLRenderAction, SoGetBoundingBoxAction, SoGetMatrixAction, SoHandleEventAction, SoPickAction, SoRayPickAction, SoSearchAction, SoWriteAction</b></p>
