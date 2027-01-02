---
title: "SoTypeList(3)"
name: "sotypelist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sotypelist/"
description: "SoTypeList – maintains a list of SoTypes"
---

<p>SoTypeList – maintains a list of <b>SoTypes</b></p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoTypeList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoTypeList:</p><p>SoTypeList() SoTypeList(int size) SoTypeList(const SoTypeList &amp;l) ~SoTypeList() void append(SoType type) void insert(SoType *type, int addBefore) void set(int i, SoType *type) int find(SoType typeId) const SoType operator [](int i) const</p><p>Methods from class SbPList:</p><p>void remove(int which) int getLength() const void truncate(int start) void copy(const SbPList &amp;pl) SbPList &amp; operator =(const SbPList &amp;pl) int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SbPList</b> holds lists of <b>SoType</b> type identifiers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoTypeList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoTypeList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> types.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoTypeList</b><b>(const SoTypeList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoTypeList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoType type)</b> <br/> <br/> Adds a type to the end of the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoType *type, int addBefore)</b> <br/> <br/> Inserts given type in list before type with given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set</b><b>(int i, SoType *type)</b> <br/> <br/> Sets an element of a list.</p>
<p> <br/> <br/> <b>int	</b><b></b><b>find</b><b>(SoType typeId) const</b> <br/> <br/> Returns index of given type in list, or -1 if not found.</p>
<p> <br/> <br/> <b>SoType	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
 <h2>SEE ALSO</h2>
<p><b>SoType</b></p>
