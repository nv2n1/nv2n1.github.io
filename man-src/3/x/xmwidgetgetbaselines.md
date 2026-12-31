---
title: "xmwidgetgetbaselines(3)"
name: "xmwidgetgetbaselines"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmwidgetgetbaselines/"
description: "XmWidgetGetBaselines – Retrieves baseline information for a widget \"XmWidgetGetBaselines\""
---

<p><b>XmWidgetGetBaselines</b> – Retrieves baseline information for a widget &quot;XmWidgetGetBaselines&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Boolean XmWidgetGetBaselines(
Widget widget,
Dimension **baselines,
int *line_count);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmWidgetGetBaselines</b> returns an array that contains one or more baseline values associated with the specified widget. The baseline of any given line of text is a vertical offset in pixels from the origin of the widget's bounding box to the given baseline.</p>
<dl> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget for which baseline values are requested</dd> 
<dt><i>baselines</i></dt> 
<dd>Returns an array that contains the value of each baseline of text in the widget. The function allocates space to hold the returned array. The application is responsible for managing the allocated space. The application can recover this allocated space by calling <b>XtFree</b>.</dd> 
<dt><i>line_count</i></dt> 
<dd>Returns the number of lines in the widget</dd>
</dl> <h2>RETURN</h2>
<p>Returns a Boolean value that indicates whether the widget contains a baseline. If the value is True, the function returns a value for each baseline of text. If it is False, the function was unable to return a baseline value.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmwidgetgetdisplayrect/">XmWidgetGetDisplayRect</a></b>(3).</p>
