---
title: "xmmainwindowsep3(3)"
name: "xmmainwindowsep3"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmainwindowsep3/"
description: "XmMainWindowSep3 – A MainWindow function that returns the widget ID of the third Separator widget \"XmMainWindowSep3\" \"MainWindow functions\" \"XmMainWindowSep3\""
---

<p><b>XmMainWindowSep3</b> – A MainWindow function that returns the widget ID of the third Separator widget &quot;XmMainWindowSep3&quot; &quot;MainWindow functions&quot; &quot;XmMainWindowSep3&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MainW.h&gt;
Widget XmMainWindowSep3(
Widget widget);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMainWindowSep3</b> returns the widget ID of the third Separator in the MainWindow. The third Separator is located between the message window and the widget above it. This Separator is visible only when <b>XmNshowSeparator</b> is True.</p>
<p><b>NOTE:</b> <b>XmMainWindowSep3</b> is obsolete and exists for compatibility with previous releases. Use <b>XtNameToWidget</b> instead. Pass a MainWindow variable as the first argument to <b>XtNameToWidget</b> and pass <b>Separator3</b> as the second argument.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the MainWindow widget ID</dd>
</dl>
<p>For a complete definition of MainWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the widget ID of the third Separator.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p>
