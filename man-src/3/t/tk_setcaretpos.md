---
title: "tk_setcaretpos(3)"
name: "tk_setcaretpos"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_setcaretpos/"
description: "Tk_SetCaretPos – set the display caret location"
---

<p>Tk_SetCaretPos – set the display caret location</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
int
Tk_SetCaretPos(tkwin, x, y, height)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Token for window.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>Window-relative x coordinate.</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>Window-relative y coordinate.</dd> 
<dt>int <i>h</i> (in)</dt> 
<dd>Height of the caret in the window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tk_SetCaretPos</b> sets the caret location for the display of the specified Tk_Window <i>tkwin</i>. The caret is the per-display cursor location used for indicating global focus (e.g. to comply with Microsoft Accessibility guidelines), as well as for location of the over-the-spot XIM (X Input Methods) or Windows IME windows.</p> <h2>KEYWORDS</h2>
<p>caret, cursor</p>
