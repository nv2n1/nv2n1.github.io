---
title: "SoFieldList(3)"
name: "sofieldlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sofieldlist/"
description: "SoFieldList – maintains a list of pointers to fields"
---

<p>SoFieldList – maintains a list of pointers to fields</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoFieldList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoFieldList:</p><pre><code>SoFieldList()
SoFieldList(int size)
SoFieldList(const SoFieldList &amp;l)
~SoFieldList()
void append(SoField *ptr)
void insert(SoField *ptr, int addBefore)
SoField * operator [](int i) const
void set(int i, SoField *field)</code></pre><p>Methods from class SbPList:</p><p>int find(const void *ptr) const void remove(int which) int getLength() const void truncate(int start) void copy(const SbPList &amp;pl) SbPList &amp; operator =(const SbPList &amp;pl) int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SbPList</b> holds lists of pointers to instances of classes derived from <b>SoField</b>.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoFieldList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoFieldList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoFieldList</b><b>(const SoFieldList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoFieldList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoField *ptr)</b> <br/> <br/> Adds a pointer to the end of the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoField *ptr, int addBefore)</b> <br/> <br/> Inserts given pointer in list before pointer with given index.</p>
<p> <br/> <br/> <b>SoField *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set</b><b>(int i, SoField *field)</b> <br/> <br/> Sets an element of a list.</p>
 <h2>SEE ALSO</h2>
<p><b>SoField</b></p>
