---
title: "SoNodeList(3)"
name: "sonodelist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sonodelist/"
description: "SoNodeList – maintains a list of pointers to nodes"
---

<p>SoNodeList – maintains a list of pointers to nodes</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoBaseList &gt; SoNodeList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoNodeList:</p><pre><code>SoNodeList()
SoNodeList(int size)
SoNodeList(const SoNodeList &amp;l)
~SoNodeList()
void append(SoNode *node)
SoNode * operator [](int i) const
SoNodeList &amp; operator =(const SoNodeList &amp;l)</code></pre><p>Methods from class SoBaseList:</p><pre><code>void insert(SoBase *ptr, int addBefore)
void remove(int which)
void truncate(int start)
void copy(const SoBaseList &amp;l)
void set(int i, SoBase *ptr)
void addReferences(SbBool flag)</code></pre><p>Methods from class SbPList:</p><p>int find(const void *ptr) const int getLength() const int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SoBaseList</b> holds lists of pointers to <b>SoNode</b>s. It updates reference counts to nodes in the list whenever adding or removing pointers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoNodeList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoNodeList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoNodeList</b><b>(const SoNodeList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoNodeList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoNode *node)</b> <br/> <br/> Adds a pointer to the end of the list.</p>
<p> <br/> <br/> <b>SoNode *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
<p> <br/> <br/> <b>SoNodeList &amp;	</b><b></b><b>operator =</b><b>(const SoNodeList &amp;l)</b> <br/> <br/> Copies a list, keeping all reference counts correct.</p>
 <h2>SEE ALSO</h2>
<p><b>SoNode</b></p>
