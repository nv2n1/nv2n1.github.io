---
title: "SoPath(3)"
name: "sopath"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopath/"
description: "SoPath – path that points to a list of hierarchical nodes"
---

<p>SoPath – path that points to a list of hierarchical nodes</p> <h2>INHERITS FROM</h2>
<p>SoBase &gt; SoPath</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoPath.h&gt;</code></pre><p>Methods from class SoPath:</p><pre><code>SoPath()
SoPath(int approxLength)
SoPath(SoNode *node)
void setHead(SoNode *node)
void append(int childIndex)
void append(SoNode *childNode)
void append(const SoPath *fromPath)
void push(int childIndex)
void pop()
SoNode * getHead() const
SoNode * getTail() const
SoNode * getNode(int i) const
int getIndex(int i) const
SoNode * getNodeFromTail(int i) const
int getIndexFromTail(int i) const
int getLength() const
void truncate(int start)
SbBool containsNode(const SoNode *node) const
SbBool containsPath(const SoPath *path) const
int findFork(const SoPath *path) const
SoPath * copy(int startFromNodeIndex = 0, int numNodes = 0) const
friend int operator ==(const SoPath &amp;p1, const SoPath &amp;p2)
static SoPath * getByName(const SbName &amp;name)
static int getByName(const SbName &amp;name, SoPathList &amp;list)</code></pre><p>Methods from class SoBase:</p><p>void ref() void unref() const void unrefNoDelete() const void touch() static SoType getClassTypeId() virtual SoType getTypeId() const SbBool isOfType(SoType type) const virtual void setName(const SbName &amp;name) virtual SbName getName() const</p><h2>DESCRIPTION</h2>
<p>A path represents a scene graph or subgraph. It contains a list of pointers to nodes forming a chain from some root to some descendent. Each node in the chain is a child of the previous node. Paths are used to refer to some object in a scene graph precisely and unambiguously, even if there are many instances of the object. Therefore, paths are returned by both the <b>SoRayPickAction</b> and <b>SoSearchAction</b>.</p>
<p>When an action is applied to a path, only the nodes in the subgraph defined by the path are traversed. These include: the nodes in the path chain, all nodes (if any) below the last node in the path, and all nodes whose effects are inherited by any of these nodes.</p>
<p><b>SoPath</b> attempts to maintain consistency of paths even when the structure of the scene graph changes. For example, removing a child from its parent when both are in a path chain cuts the path chain at that point, leaving the top part intact. Removing the node to the left of a node in a path adjusts the index for that node. Replacing a child of a node when both the parent and the child are in the chain replaces the child in the chain with the new child, truncating the path below the new child.</p>
<p>Note that only public children of nodes are accessible from an <b>SoPath</b>. Nodes like node kits that limit access to their children may provide other ways to get more information, such as by using the <b>SoNodeKitPath</b> class.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoPath</b><b>()</b> <br/> <br/> Constructs an empty path.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPath</b><b>(int approxLength)</b> <br/> <br/> Constructs a path with a hint to length (number of nodes in chain).</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPath</b><b>(SoNode *node)</b> <br/> <br/> Constructs a path and sets the head node to the given node.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setHead</b><b>(SoNode *node)</b> <br/> <br/> Sets head node (first node in chain). The head node must be set before the <b>append()</b> or <b>push()</b> methods may be called.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(int childIndex)</b> <br/> <br/> Adds node to end of chain; the node is the <b>childIndex</b>'th child of the current tail node.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoNode *childNode)</b> <br/> <br/> Adds node to end of chain; uses the first occurrence of <b>childNode</b> as child of current tail node. If the path is empty, this is equivalent to <b>setHead(childNode)</b>.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(const SoPath *fromPath)</b> <br/> <br/> Adds all nodes in <b>fromPath</b>'s chain to end of chain; the head node of <b>fromPath</b> must be the same as or a child of the current tail node.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>push</b><b>(int childIndex)</b> <br/> <br/> <b>void	</b><b></b><b>pop</b><b>()</b> <br/> <br/> These allow a path to be treated as a stack; they push a node at the end of the chain and pop the last node off.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getHead</b><b>() const</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getTail</b><b>() const</b> <br/> <br/> These return the first and last nodes in a path chain.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getNode</b><b>(int i) const</b> <br/> <br/> <b>int	</b><b></b><b>getIndex</b><b>(int i) const</b> <br/> <br/> These return a pointer to the <b>i</b>'th node or the index of the <b>i</b>'th node (within its parent) in the chain. Calling <b>getNode(0)</b> is equivalent to calling <b>getHead()</b>.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>getNodeFromTail</b><b>(int i) const</b> <br/> <br/> <b>int	</b><b></b><b>getIndexFromTail</b><b>(int i) const</b> <br/> <br/> These return a pointer to the <b>i</b>'th node or the index of the <b>i</b>'th node (within its parent) in the chain, counting backward from the tail node. Passing 0 for <b>i</b> returns the tail node or its index.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getLength</b><b>() const</b> <br/> <br/> Returns length of path chain (number of nodes).</p>
<p> <br/> <br/> <b>void	</b><b></b><b>truncate</b><b>(int start)</b> <br/> <br/> Truncates the path chain, removing all nodes from index <b>start</b> on. Calling <b>truncate(0)</b> empties the path entirely.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>containsNode</b><b>(const SoNode *node) const</b> <br/> <br/> Returns TRUE if the node is found anywhere in the path chain.</p>
<p> <br/> <br/> <b>SbBool	</b><b></b><b>containsPath</b><b>(const SoPath *path) const</b> <br/> <br/> Returns TRUE if the nodes in the chain in the passed path are contained (in consecutive order) in this path chain.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>findFork</b><b>(const SoPath *path) const</b> <br/> <br/> If the two paths have different head nodes, this returns -1. Otherwise, it returns the path chain index of the last node (starting at the head) that is the same for both paths.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>copy</b><b>(int startFromNodeIndex = 0, int numNodes = 0) const</b> <br/> <br/> Creates and returns a new path that is a copy of some or all of this path. Copying starts at the given index (default is 0, which is the head node). A <b>numNodes</b> of 0 (the default) means copy all nodes from the starting index to the end. Returns NULL on error.</p>
<p> <br/> <br/> <b>friend int	</b><b></b><b>operator ==</b><b>(const SoPath &amp;p1, const SoPath &amp;p2)</b> <br/> <br/> Returns TRUE if all node pointers in the two path chains are identical.</p>
<p> <br/> <br/> <b>static SoPath *	</b><b></b><b>getByName</b><b>(const SbName &amp;name)</b> <br/> <br/> <b>static int	</b><b></b><b>getByName</b><b>(const SbName &amp;name, SoPathList &amp;list)</b> <br/> <br/> These methods lookup and return paths with a given name. Paths are named by calling their <b>setName()</b> method (defined by the <b>SoBase</b> class). The first form returns the last path that was given that name, either by <b>setName()</b> or by reading in a named path from a file. If there is no path with the given name, NULL will be returned. The second form appends all paths with the given name to the given path list and returns the number of paths that were added. If there are no paths with the given name, zero will be returned and nothing will be added to the list.</p>
 <h2>FILE FORMAT/DEFAULTS</h2>
<pre><b>SoPath {</b>
[head node]
[number of remaining indices]
[index]
...
[index]
}
</pre>
<p>Note that the indices in a written path are adjusted based on the nodes that are actually written to a file. Since nodes in the graph that have no effect on the path (such as some separator nodes) are not written, the siblings of such nodes must undergo index adjustment when written. The actual nodes in the graph remain unchanged.</p> <h2>SEE ALSO</h2>
<p><b>SoNode, SoRayPickAction, SoSearchAction, SoNodeKitPath</b></p>
