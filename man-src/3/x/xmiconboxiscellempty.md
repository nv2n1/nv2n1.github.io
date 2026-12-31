---
title: "xmiconboxiscellempty(3)"
name: "xmiconboxiscellempty"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmiconboxiscellempty/"
description: "XmIconBoxIsCellEmpty – A function that determines whether a cell in the IconBox is empty \"XmIconBoxIsCellEmpty\" \"IconBox functions\" \"XmIconBoxIsCellEmpty\""
---

<p><b>XmIconBoxIsCellEmpty</b> – A function that determines whether a cell in the IconBox is empty &quot;XmIconBoxIsCellEmpty&quot; &quot;IconBox functions&quot; &quot;XmIconBoxIsCellEmpty&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/IconBox.h&gt;
Boolean   XmIconBoxIsCellEmpty(
Position  cell_x,
Position  cell_y,
Widget    ignore);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmIconBoxIsCellEmpty</b> returns <b>True</b> if specified cell contains no child and <b>False</b> otherwise.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the IconBox widget ID</dd> 
<dt><i>cell_x</i></dt> 
<dd>Specifies the X location of the cell to check</dd> 
<dt><i>cell_y</i></dt> 
<dd>Specifies the Y location of the cell to check</dd> 
<dt><i>ignore</i></dt> 
<dd>If the widget ID specified by <b>ignore</b> is present in the specified cell, it will be ignored and the function will return <b>True</b></dd>
</dl> <h2>RETURN</h2>
<p>Returns <b>True</b> if the specified cell contains no child, and <b>False</b> otherwide.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmiconbox/">XmIconBox</a></b>(3).</p>
