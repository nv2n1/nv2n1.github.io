---
title: "SoNodeKitPath(3)"
name: "sonodekitpath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonodekitpath/"
description: "SoNodeKitPath – path that points to a list of hierarchical nodekits"
---

<p>SoNodeKitPath – path that points to a list of hierarchical nodekits</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoPath &gt; SoNodeKitPath</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoNodeKitPath.h&gt;</code></pre><p>Methods from class SoNodeKitPath:</p><pre><code>void append(SoBaseKit *childKit)
void append(const SoNodeKitPath *fromPath)
void pop()
SoNode * getTail() const
SoNode * getNode(int i) const
SoNode * getNodeFromTail(int i) const
int getLength() const
void truncate(int start)
SbBool containsNode(const SoNodeKit *nodeKit) const
int findFork(const SoNodeKitPath *path) const
friend int operator ==(const SoNodeKitPath &amp;p1, const SoNodeKitPath &amp;p2)</code></pre><p>Methods from class SoPath:</p><pre><code>void setHead(SoNode *node)
SoNode * getHead() const
SbBool containsPath(const SoPath *path) const
SoPath * copy(int startFromNodeIndex = 0, int numNodes = 0) const
static SoPath * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoPathList &amp;list)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() static SoType getClassTypeId() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p><b>SoNodeKitPath</b> is a subclass of <b>SoPath</b> that lets you look at nodekits below the top nodekit in the path. Since nodekits have hidden children, when you call <b>getTail()</b> on a regular path, it returns the top-most nodekit on the path. This occurs even though the path might contain extra internal information leading to a node far deeper in the scene graph. For example, when picking an object inside an <b>SoSceneKit</b>, the <i>regular</i> path would end at the scenekit. But a <i>nodekit</i> path would continue further down listing the other nodekits below it in the path.</p>
<p>Intermediary (private) nodes between nodekits are not included in the nodekit path.</p>
<p>Note that there is no constructor for an <b>SoNodeKitPath</b>, so you can not create one. Rather, you cast an <b>(SoPath *)</b> into an <b>(SoNodeKitPath *)</b>, which returns nodekit-style values from all the same questions as <b>SoPath</b>.</p>
<p>Also, some methods of <b>SoPath</b> may not be called on an <b>SoNodeKitPath</b>. Any methods which take a regular <b>SoNode</b> as an argument (except for <b>setHead()</b>) are not accessible, and replaced by methods that take an <b>SoBaseKit</b> as an argument instead. Methods which allow the programmer to refer to the child index of a node beneath its parent are also inaccessible; since a <b>SoNodeKitPath</b> only shows nodekits and hides any private parts, successive nodekits in the path may not actually be parent and child.</p> <h2>METHODS</h2><p><b>void	</b><b></b><b>append</b><b>(SoBaseKit *childKit)</b> <br/> <br/> Adds <b>childKit</b> to end of chain; uses first occurrence of <b>childKit</b> as a part within current last nodekit. If the path is empty, this is equivalent to <b>setHead(childKit)</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(const SoNodeKitPath *fromPath)</b> <br/> <br/> Adds all nodekits in <b>fromPath</b>'s chain to end of chain; the head node of <b>fromPath</b> must be the same as or a child of the current tail node.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>pop</b><b>()</b> <br/> <br/> Pops the last nodekit off the end of the path.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getTail</b><b>() const</b> <br/> <br/> Return the last nodekit in a path chain. Note that <b>getHead()</b> is not redefined from <b>SoPath</b>, since an <b>SoNodeKitPath</b> need not begin with a nodekit; the restriction is placed only on successive nodes on the path.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getNode</b><b>(int i) const</b> <br/> <br/> Returns a pointer to the <b>i</b>'th node in the nodekit path.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getNodeFromTail</b><b>(int i) const</b> <br/> <br/> Returns a pointer to the <b>i</b>'th nodekit in the chain, counting backward from the tail nodekit. Passing 0 for <b>i</b> returns the tail nodekit.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getLength</b><b>() const</b> <br/> <br/> Returns length of path chain (number of nodekits).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>truncate</b><b>(int start)</b> <br/> <br/> Truncates the path chain, removing all nodes from index <b>start</b> on. Calling <b>truncate(0)</b> empties the path entirely.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>containsNode</b><b>(const SoNodeKit *nodeKit) const</b> <br/> <br/> Returns TRUE if the passed nodekit is found anywhere in the path chain.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>findFork</b><b>(const SoNodeKitPath *path) const</b> <br/> <br/> If the two paths have different head nodes, this returns -1. Otherwise, it returns the path chain index of the last nodekit (starting at the head) that is the same for both paths.</p>
<p> <br/> <br/> <b>friend int	</b><b></b><b>operator ==</b><b>(const SoNodeKitPath &amp;p1, const SoNodeKitPath &amp;p2)</b> <br/> <br/> Returns TRUE if all node pointers in the two nodekit path chains are equal.</p>
 <h2>SEE ALSO</h2>
<p><b>SoBaseKit, SoPath, SoRayPickAction, SoSearchAction</b></p>
