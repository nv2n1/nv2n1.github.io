---
title: "xmmainwindowsep1(3)"
name: "xmmainwindowsep1"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmainwindowsep1/"
description: "XmMainWindowSep1 – A MainWindow function that returns the widget ID of the first Separator \"XmMainWindowSep1\" \"MainWindow functions\" \"XmMainWindowSep1\""
---

<p><b>XmMainWindowSep1</b> – A MainWindow function that returns the widget ID of the first Separator &quot;XmMainWindowSep1&quot; &quot;MainWindow functions&quot; &quot;XmMainWindowSep1&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MainW.h&gt;
Widget XmMainWindowSep1(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMainWindowSep1</b> returns the widget ID of the first Separator in the MainWindow. The first Separator is located between the MenuBar and the Command widget. This Separator is visible only when <b>XmNshowSeparator</b> is True.</p>
<p><b>NOTE:</b> <b>XmMainWindowSep1</b> is obsolete and exists for compatibility with previous releases. Use <b>XtNameToWidget</b> instead. Pass a MainWindow variable as the first argument to <b>XtNameToWidget</b> and pass <b>Separator1</b> as the second argument.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the MainWindow widget ID</dd>
</dl>
<p>For a complete definition of MainWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the first Separator.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p>
