---
title: "tk_restackwindow(3)"
name: "tk_restackwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_restackwindow/"
description: "Tk_RestackWindow – Change a window's position in the stacking order"
---

<p>Tk_RestackWindow – Change a window's position in the stacking order</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_RestackWindow(tkwin, aboveBelow, other)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window to restack.</dd> 
<dt>int <i>aboveBelow</i> (in)</dt> 
<dd>Indicates new position of <i>tkwin</i> relative to <i>other</i>; must be <b>Above</b> or <b>Below</b>.</dd> 
<dt>Tk_Window <i>other</i> (in)</dt> 
<dd><i>Tkwin</i> will be repositioned just above or below this window. Must be a sibling of <i>tkwin</i> or a descendant of a sibling. If NULL then <i>tkwin</i> is restacked above or below all siblings.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_RestackWindow</b> changes the stacking order of <i>window</i> relative to its siblings. If <i>other</i> is specified as NULL then <i>window</i> is repositioned at the top or bottom of its stacking order, depending on whether <i>aboveBelow</i> is <b>Above</b> or <b>Below</b>. If <i>other</i> has a non-NULL value then <i>window</i> is repositioned just above or below <i>other</i>.</p>
<p>The <i>aboveBelow</i> argument must have one of the symbolic values <b>Above</b> or <b>Below</b>. Both of these values are defined by the include file &lt;X11/Xlib.h&gt;.</p> <h2>KEYWORDS</h2>
<p>above, below, obscure, stacking order</p>
