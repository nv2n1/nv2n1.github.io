---
title: "xmcreatemainwindow(3)"
name: "xmcreatemainwindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcreatemainwindow/"
description: "XmCreateMainWindow – The MainWindow widget creation function \"XmCreateMainWindow\" \"creation functions\" \"XmCreateMainWindow\""
---

<p><b>XmCreateMainWindow</b> – The MainWindow widget creation function &quot;XmCreateMainWindow&quot; &quot;creation functions&quot; &quot;XmCreateMainWindow&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MainW.h&gt;
Widget XmCreateMainWindow(
Widget parent,
String name,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCreateMainWindow</b> creates an instance of a MainWindow widget and returns the associated widget ID.</p>
<dl> 
<dt><i>parent</i></dt> 
<dd>Specifies the parent widget ID</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the created widget</dd> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of MainWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the MainWindow widget ID.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p>
