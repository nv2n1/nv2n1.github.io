---
title: "xmmainwindowsetareas(3)"
name: "xmmainwindowsetareas"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmmainwindowsetareas/"
description: "XmMainWindowSetAreas – A MainWindow function that identifies manageable children for each area \"XmMainWindowSetAreas\" \"MainWindow functions\" \"XmMainWindowSetAreas\""
---

<p><b>XmMainWindowSetAreas</b> – A MainWindow function that identifies manageable children for each area &quot;XmMainWindowSetAreas&quot; &quot;MainWindow functions&quot; &quot;XmMainWindowSetAreas&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/MainW.h&gt;
void XmMainWindowSetAreas(
Widget widget,
Widget menu_bar,
Widget command_window,
Widget horizontal_scrollbar,
Widget vertical_scrollbar,
Widget work_region);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmMainWindowSetAreas</b> identifies which of the valid children for each area (such as the MenuBar and work region) are to be actively managed by MainWindow. This function also sets up or adds the MenuBar, work window, command window, and ScrollBar widgets to the application's main window widget.</p>
<p>Each area is optional; therefore, the user can pass NULL to one or more of the following arguments. The window manager provides the title bar.</p>
<p><b>NOTE:</b> <b>XmMainWindowSetAreas</b> is obsolete and exists for compatibility with previous releases. The information previously returned by this function can now be obtained through a call to <b>XtGetValues</b> on the <b>XmNscrolledWindowChildType</b> resource.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the MainWindow widget ID.</dd> 
<dt><i>menu_bar</i></dt> 
<dd>Specifies the widget ID for the MenuBar to be associated with the MainWindow widget. Set this ID only after creating an instance of the MainWindow widget. The attribute name associated with this argument is <b>XmNmenuBar</b>.</dd> 
<dt><i>command_window</i></dt> 
<dd>Specifies the widget ID for the command window to be associated with the MainWindow widget. Set this ID only after creating an instance of the MainWindow widget. The attribute name associated with this argument is <b>XmNcommandWindow</b>.</dd> 
<dt><i>horizontal_scrollbar</i></dt> 
<dd>Specifies the ScrollBar widget ID for the horizontal ScrollBar to be associated with the MainWindow widget. Set this ID only after creating an instance of the MainWindow widget. The attribute name associated with this argument is <b>XmNhorizontalScrollBar</b>.</dd> 
<dt><i>vertical_scrollbar</i></dt> 
<dd>Specifies the ScrollBar widget ID for the vertical ScrollBar to be associated with the MainWindow widget. Set this ID only after creating an instance of the MainWindow widget. The attribute name associated with this argument is <b>XmNverticalScrollBar</b>.</dd> 
<dt><i>work_region</i></dt> 
<dd>Specifies the widget ID for the work window to be associated with the MainWindow widget. Set this ID only after creating an instance of the MainWindow widget. The attribute name associated with this argument is <b>XmNworkWindow</b>.</dd>
</dl>
<p>For a complete definition of MainWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmmainwindow/">XmMainWindow</a></b>(3).</p>
