---
title: "SoDetailList(3)"
name: "sodetaillist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sodetaillist/"
description: "SoDetailList – maintains a list of instances of details"
---

<p>SoDetailList – maintains a list of instances of details</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoDetailList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoDetailList:</p><pre><code>SoDetailList()
SoDetailList(int size)
SoDetailList(const SoDetailList &amp;l)
~SoDetailList()
void append(SoDetail *detail)
void insert(SoDetail *detail, int addBefore)
void truncate(int start)
void copy(const SoDetailList &amp;l)
SoDetailList &amp; operator =(const SoDetailList &amp;l)
SoDetail * operator [](int i) const
void set(int i, SoDetail *detail)</code></pre><p>Methods from class SbPList:</p><p>int find(const void *ptr) const void remove(int which) int getLength() const int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SbPList</b> holds lists of instances of classes derived from <b>SoDetail</b>.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoDetailList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoDetailList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoDetailList</b><b>(const SoDetailList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoDetailList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoDetail *detail)</b> <br/> <br/> Adds a detail to the end of the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoDetail *detail, int addBefore)</b> <br/> <br/> Inserts given detail in list before detail with given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>truncate</b><b>(int start)</b> <br/> <br/> Removes all details after one with given index, inclusive. Removed detail instances are deleted.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(const SoDetailList &amp;l)</b> <br/> <br/> Copies a list, making a copy of each detail instance in the list.</p>
<p> <br/> <br/> <b>SoDetailList &amp;	</b><b></b><b>operator =</b><b>(const SoDetailList &amp;l)</b> <br/> <br/> Copies a list, making a copy of each detail instance in the list.</p>
<p> <br/> <br/> <b>SoDetail *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set</b><b>(int i, SoDetail *detail)</b> <br/> <br/> Sets an element of a list, deleting the old entry first.</p>
 <h2>SEE ALSO</h2>
<p><b>SoDetail</b></p>
