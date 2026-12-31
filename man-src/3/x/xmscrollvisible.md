---
title: "xmscrollvisible(3)"
name: "xmscrollvisible"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmscrollvisible/"
description: "XmScrollVisible – A ScrolledWindow function that makes an invisible descendant of a ScrolledWindow work area visible \"XmScrollVisible\" \"Scrolled Window functions\" \"XmScrollVisible\""
---

<p><b>XmScrollVisible</b> – A ScrolledWindow function that makes an invisible <br/> descendant of a ScrolledWindow work area visible &quot;XmScrollVisible&quot; &quot;Scrolled Window functions&quot; &quot;XmScrollVisible&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/ScrolledW.h&gt;
void XmScrollVisible(
Widget scrollw_widget,
Widget widget,
Dimension left_right_margin,
Dimension top_bottom_margin);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmScrollVisible</b> makes an obscured or partially obscured widget or gadget descendant of a ScrolledWindow work area visible. The function repositions the work area and sets the specified margins between the widget and the nearest viewport boundary. The widget's location relative to the viewport determines whether one or both of the margins must be adjusted. This function requires that the <b>XmNscrollingPolicy</b> of the ScrolledWindow widget be set to <b>XmAUTOMATIC</b>.</p>
<dl> 
<dt><i>scrollw_widget</i></dt> 
<dd>Specifies the ID of the ScrolledWindow widget whose work area window contains an obscured descendant.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies the ID of the widget to be made visible.</dd> 
<dt><i>left_right_margin</i></dt> 
<dd>Specifies the margin to establish between the left or right edge of the widget and the associated edge of the viewport. This margin is established only if the widget must be moved horizontally to make it visible.</dd> 
<dt><i>top_bottom_margin</i></dt> 
<dd>Specifies the margin to establish between the top or bottom edge of the widget and the associated edge of the viewport. This margin is established only if the widget must be moved vertically to make it visible.</dd>
</dl>
<p>For a complete definition of ScrolledWindow and its associated resources, see <b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3)</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmscrolledwindow/">XmScrolledWindow</a></b>(3).</p>
