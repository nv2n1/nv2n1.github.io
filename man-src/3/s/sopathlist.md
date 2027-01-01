---
title: "SoPathList(3)"
name: "sopathlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopathlist/"
description: "SoPathList – maintains a list of pointers to paths"
---

<p>SoPathList – maintains a list of pointers to paths</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoBaseList &gt; SoPathList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoPathList:</p><pre><code>SoPathList()
SoPathList(int size)
SoPathList(const SoPathList &amp;l)
~SoPathList()
void append(SoPath *path)
SoPath * operator [](int i) const
SoPathList &amp; operator =(const SoPathList &amp;l)
int findPath(const SoPath &amp;path)
void sort()
void uniquify()</code></pre><p>Methods from class SoBaseList:</p><pre><code>void insert(SoBase *ptr, int addBefore)
void remove(int which)
void truncate(int start)
void copy(const SoBaseList &amp;l)
void set(int i, SoBase *ptr)
void addReferences(SbBool flag)</code></pre><p>Methods from class SbPList:</p><p>int find(const void *ptr) const int getLength() const int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SoBaseList</b> holds lists of pointers to <b>SoPath</b>s. It updates reference counts to paths in the list whenever adding or removing pointers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoPathList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPathList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPathList</b><b>(const SoPathList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoPathList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoPath *path)</b> <br/> <br/> Adds a path to the end of the list.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
<p> <br/> <br/> <b>SoPathList &amp;	</b><b></b><b>operator =</b><b>(const SoPathList &amp;l)</b> <br/> <br/> Copies a list, keeping all reference counts correct.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>findPath</b><b>(const SoPath &amp;path)</b> <br/> <br/> Returns the index of the matching path in the list, or -1 if not found.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>sort</b><b>()</b> <br/> <br/> Sorts list in place based on (1) increasing address of head node, then (2) increasing indices of children.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>uniquify</b><b>()</b> <br/> <br/> Given a sorted list, removes any path that (1) is a duplicate, or (2) goes through a node that is the tail of another path.</p>
 <h2>SEE ALSO</h2>
<p><b>SoPath</b></p>
