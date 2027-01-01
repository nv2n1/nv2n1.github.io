---
title: "SbPList(3)"
name: "sbplist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sbplist/"
description: "SbPList – list of generic (void *) pointers"
---

<p>SbPList – list of generic (void *) pointers</p> <h2>INHERITS FROM</h2>
<p>SbPList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SbPList.h&gt;</code></pre><p>Methods from class SbPList:</p><p>SbPList() SbPList(const SbPList &amp;pl) SbPList(int initSize) ~SbPList() void append(void * ptr) int find(const void *ptr) const void insert(void *ptr, int addBefore) void remove(int which) int getLength() const void truncate(int start) void copy(const SbPList &amp;pl) SbPList &amp; operator =(const SbPList &amp;pl) void *&amp; operator [](int i) const int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This class manages a dynamic list of generic <b>void *</b> pointers. This class allows random access, insertion, and removal.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SbPList</b><b>()</b> <br/> <br/> <b>	</b><b></b><b>SbPList</b><b>(const SbPList &amp;pl)</b> <br/> <br/> <b>	</b><b></b><b>SbPList</b><b>(int initSize)</b> <br/> <br/> <b>	</b><b></b><b>~SbPList</b><b>()</b> <br/> <br/> Constructors and destructor. <b>initSize</b> specifies an initial size for the list, which is useful as an optimization if you can estimate the length of the list before you construct it. If another <b>SbPList</b> is given, it returns a copy of that list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(void * ptr)</b> <br/> <br/> Adds given pointer to end of list.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>find</b><b>(const void *ptr) const</b> <br/> <br/> Returns index of given pointer in list, or -1 if not found.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(void *ptr, int addBefore)</b> <br/> <br/> Inserts given pointer in list before pointer with given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>remove</b><b>(int which)</b> <br/> <br/> Removes pointer with given index.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>getLength</b><b>() const</b> <br/> <br/> Returns number of pointers in list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>truncate</b><b>(int start)</b> <br/> <br/> Removes all pointers after one with given index, inclusive.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>copy</b><b>(const SbPList &amp;pl)</b> <br/> <br/> Copy a list.</p>
<p> <br/> <br/> <b>SbPList &amp;	</b><b></b><b>operator =</b><b>(const SbPList &amp;pl)</b> <br/> <br/> Assignment operator; copies list into this list.</p>
<p> <br/> <br/> <b>void *&amp;	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Returns pointer with given index.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>operator ==</b><b>(const SbPList &amp;pl) const</b> <br/> <br/> <b>int	</b><b></b><b>operator !=</b><b>(const SbPList &amp;pl) const</b> <br/> <br/> Equality and inequality operators.</p>
