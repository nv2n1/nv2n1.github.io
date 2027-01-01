---
title: "SoPickedPointList(3)"
name: "sopickedpointlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sopickedpointlist/"
description: "SoPickedPointList – maintains a list of pointers to SoPickedPoint instances"
---

<p>SoPickedPointList – maintains a list of pointers to <b>SoPickedPoint</b> instances</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoPickedPointList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoPickedPointList:</p><pre><code>SoPickedPointList()
SoPickedPointList(int size)
SoPickedPointList(const SoPickedPointList &amp;l)
~SoPickedPointList()
void append(SoPickedPoint *ptr)
void insert(SoPickedPoint *ptr, int addBefore)
void truncate(int start)
SoPickedPoint * operator [](int i) const
void set(int i, SoPickedPoint *pickedPoint)</code></pre><p>Methods from class SbPList:</p><p>int find(const void *ptr) const void remove(int which) int getLength() const void copy(const SbPList &amp;pl) SbPList &amp; operator =(const SbPList &amp;pl) int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SbPList</b> holds lists of pointers to instances of classes derived from <b>SoPickedPoint</b>. It is used primarily to return information from picking with the <b>SoRayPickAction</b> class.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoPickedPointList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPickedPointList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoPickedPointList</b><b>(const SoPickedPointList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoPickedPointList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoPickedPoint *ptr)</b> <br/> <br/> Adds a pointer to the end of the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoPickedPoint *ptr, int addBefore)</b> <br/> <br/> Inserts given pointer in list before pointer with given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>truncate</b><b>(int start)</b> <br/> <br/> Removes all pointers after one with given index, inclusive, deleting all instances removed from the list.</p>
<p> <br/> <br/> <b>SoPickedPoint *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set</b><b>(int i, SoPickedPoint *pickedPoint)</b> <br/> <br/> Sets an element of a list.</p>
 <h2>SEE ALSO</h2>
<p><b>SoPickedPoint, SoRayPickAction</b></p>
