---
title: "SoBaseList(3)"
name: "sobaselist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sobaselist/"
description: "SoBaseList – maintains a list of pointers to instances of the SoBase classes"
---

<p>SoBaseList – maintains a list of pointers to instances of the <b>SoBase</b> classes</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoBaseList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoBaseList:</p><pre><code>SoBaseList()
SoBaseList(int size)
SoBaseList(const SoBaseList &amp;l)
~SoBaseList()
void append(SoBase *ptr)
void insert(SoBase *ptr, int addBefore)
void remove(int which)
void truncate(int start)
void copy(const SoBaseList &amp;l)
SoBaseList &amp; operator =(const SoBaseList &amp;l)
SoBase * operator [](int i) const
void set(int i, SoBase *ptr)
void addReferences(SbBool flag)</code></pre><p>Methods from class SbPList:</p><p>int find(const void *ptr) const int getLength() const int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SbPList</b> holds lists of pointers to instances of classes derived from <b>SoBase</b> (an abstract class). A flag indicates whether adding an instance pointer to the list should add a reference to the instance. If this flag is TRUE, then adding and removing pointers from the list updates reference counts in the corresponding instances.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoBaseList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoBaseList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoBaseList</b><b>(const SoBaseList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoBaseList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoBase *ptr)</b> <br/> <br/> Adds a pointer to the end of the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoBase *ptr, int addBefore)</b> <br/> <br/> Inserts given pointer in list before pointer with given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>remove</b><b>(int which)</b> <br/> <br/> Removes pointer with given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>truncate</b><b>(int start)</b> <br/> <br/> Removes all pointers after one with given index, inclusive.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(const SoBaseList &amp;l)</b> <br/> <br/> Copies a list, keeping all reference counts correct.</p>
<p> <br/> <br/> <b>SoBaseList &amp;	</b><b></b><b>operator =</b><b>(const SoBaseList &amp;l)</b> <br/> <br/> Copies a list, keeping all reference counts correct.</p>
<p> <br/> <br/> <b>SoBase *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set</b><b>(int i, SoBase *ptr)</b> <br/> <br/> Sets an element of a list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>addReferences</b><b>(SbBool flag)</b> <br/> <br/> Indicates whether to call <b>ref()</b> and <b>unref()</b> for bases in the list when adding/removing them. The default value is TRUE.</p>
 <h2>SEE ALSO</h2>
<p><b>SoBase, SoNodeList, SoPathList</b></p>
