---
title: "xmmainwindowsep2(3)"
name: "xmmainwindowsep2"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmainwindowsep2/"
description: "XmMainWindowSep2 – A MainWindow function that returns the widget ID of the second Separator widget \"XmMainWindowSep2\" \"MainWindow functions\" \"XmMainWindowSep2\""
---

<p><b>XmMainWindowSep2</b> – A MainWindow function that returns the widget ID of the second Separator widget &quot;XmMainWindowSep2&quot; &quot;MainWindow functions&quot; &quot;XmMainWindowSep2&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MainW.h&gt;
Widget XmMainWindowSep2(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMainWindowSep2</b> returns the widget ID of the second Separator in the MainWindow. The second Separator is located between the Command widget and the ScrolledWindow. This Separator is visible only when <b>XmNshowSeparator</b> is True.</p>
<p><b>NOTE:</b> <b>XmMainWindowSep2</b> is obsolete and exists for compatibility with previous releases. Use <b>XtNameToWidget</b> instead. Pass a MainWindow variable as the first argument to <b>XtNameToWidget</b> and pass <b>Separator2</b> as the second argument.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the MainWindow widget ID</dd>
</dl>
<p>For a complete definition of MainWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the second Separator.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p>
