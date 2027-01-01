---
title: "SoEngineOutputList(3)"
name: "soengineoutputlist"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soengineoutputlist/"
description: "SoEngineOutputList – maintains a list of pointers to engine outputs"
---

<p>SoEngineOutputList – maintains a list of pointers to engine outputs</p> <h2>INHERITS FROM</h2>
<p>SbPList &gt; SoEngineOutputList</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/SoLists.h&gt;</code></pre><p>Methods from class SoEngineOutputList:</p><p>SoEngineOutputList() SoEngineOutputList(int size) SoEngineOutputList(const SoEngineOutputList &amp;l) ~SoEngineOutputList() void append(SoEngineOutput *engineOutput) void insert(SoEngineOutput *engineOutput, int addBefore) void set(int i, SoEngineOutput *engineOutput) SoEngineOutput * operator [](int i) const</p><p>Methods from class SbPList:</p><p>int find(const void *ptr) const void remove(int which) int getLength() const void truncate(int start) void copy(const SbPList &amp;pl) SbPList &amp; operator =(const SbPList &amp;pl) int operator ==(const SbPList &amp;pl) const int operator !=(const SbPList &amp;pl) const</p><h2>DESCRIPTION</h2>
<p>This subclass of <b>SbPlist</b> holds lists of pointers to <b>SoEngineOutput</b>s. It updates reference counts to engine outputs in the list whenever adding or removing pointers.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoEngineOutputList</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoEngineOutputList</b><b>(int size)</b> <br/> <br/> Constructor that pre-allocates storage for <b>size</b> pointers.</p>
<p> <br/> <br/> <b>	</b><b></b><b>SoEngineOutputList</b><b>(const SoEngineOutputList &amp;l)</b> <br/> <br/> Constructor that copies the contents of another list.</p>
<p> <br/> <br/> <b>	</b><b></b><b>~SoEngineOutputList</b><b>()</b> <br/> <br/> Destructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>append</b><b>(SoEngineOutput *engineOutput)</b> <br/> <br/> Adds an engine output to the end of the list.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>insert</b><b>(SoEngineOutput *engineOutput, int addBefore)</b> <br/> <br/> Inserts the given engine output in the list before the element of the given index.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>set</b><b>(int i, SoEngineOutput *engineOutput)</b> <br/> <br/> Sets an element of a list.</p>
<p> <br/> <br/> <b>SoEngineOutput *	</b><b></b><b>operator []</b><b>(int i) const</b> <br/> <br/> Accesses an element of a list.</p>
 <h2>SEE ALSO</h2>
<p><b>SoEngineOutput</b></p>
