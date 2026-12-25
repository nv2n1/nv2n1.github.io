---
title: "tk_clearselection(3)"
name: "tk_clearselection"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_clearselection/"
description: "Tk_ClearSelection – Deselect a selection"
---

<p>Tk_ClearSelection – Deselect a selection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_ClearSelection(tkwin, selection)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>The selection will be cleared from the display containing this window.</dd> 
<dt>Atom <i>selection</i> (in)</dt> 
<dd>The name of selection to be cleared.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_ClearSelection</b> cancels the selection specified by the atom <i>selection</i> for the display containing <i>tkwin</i>. The selection need not be in <i>tkwin</i> itself or even in <i>tkwin</i>'s application. If there is a window anywhere on <i>tkwin</i>'s display that owns <i>selection</i>, the window will be notified and the selection will be cleared. If there is no owner for <i>selection</i> on the display, then the procedure has no effect.</p> <h2>KEYWORDS</h2>
<p>clear, selection</p>
