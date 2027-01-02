---
title: "iwidgets_scrolledframe(3)"
name: "iwidgets_scrolledframe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_scrolledframe/"
description: "iwidgets::scrolledframe – Create and manipulate scrolled frame widgets"
---

<p>iwidgets::scrolledframe – Create and manipulate scrolled frame widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::scrolledframe pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Scrolledwidget &lt;- iwidgets::Scrolledframe</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background        borderWidth        cursor</b>
<b>font              foreground        highlightColor     highlightThickness</b>
<b>relief            selectBackground  selectBorderWidth  selectForeground</b>	</pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; manual entry for details on the associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>LabelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>	<b>labelMargin</b>
<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the scrolled frame widget in any of the forms acceptable to <b>Tk_GetPixels</b>. The default height is 100 pixels.</dd>
</dl>

<pre>Name:	<b>hscrollMode</b>
Class:	<b>ScrollMode</b>
Command-Line Switch:	<b>-hscrollmode</b></pre>
<dl> 
 
<dd>Specifies the the display mode to be used for the horizontal scrollbar: <b>static</b>, <b>dynamic</b>, or <b>none</b>. In static mode, the scroll bar is displayed at all times. Dynamic mode displays the scroll bar as required, and none disables the scroll bar display. The default is static.</dd>
</dl>

<pre>Name:	<b>sbWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-sbwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default width is 15 pixels.</dd>
</dl>

<pre>Name:	<b>scrollMargin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-scrollmargin</b></pre>
<dl> 
 
<dd>Specifies the distance between the frame and scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>vscrollMode</b>
Class:	<b>ScrollMode</b>
Command-Line Switch:	<b>-vscrollmode</b></pre>
<dl> 
 
<dd>Specifies the the display mode to be used for the vertical scrollbar: <b>static</b>, <b>dynamic</b>, or <b>none</b>. In static mode, the scroll bar is displayed at all times. Dynamic mode displays the scroll bar as required, and none disables the scroll bar display. The default is static.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the scrolled frame widget in any of the forms acceptable to <b>Tk_GetPixels</b>. The default height is 100 pixels.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>scrolledframe</b> combines the functionallity of scrolling with that of a typical frame widget to implement a clipable viewing area whose visible region may be modified with the scroll bars. This enables the contruction of visually larger areas than which could normally be displayed, containing a heterogenous mix of other widgets. Options exist which allow full control over which scrollbars are displayed and the method, i.e. statically or dynamically. The frame itself may be accessed by the <b>childsite</b> method and then filled with other widget combinations.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::scrolledframe</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scrolledframe widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>xview</b>	<b>yview</b></pre>
<p>See the &quot;canvas&quot; manual entry for details on the associated methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledframe</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Return the path name of the child site.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledframe</b> command.</dd> 
<dt><i>pathName </i><b>justify </b><i>direction</i></dt> 
<dd>Justifies the frame contents via the scroll bars in one of four directions: <b>left</b>, <b>right</b>, <b>top</b>, or <b>bottom</b>.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>horizsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizsb component is the horizontal scroll bar. See the &quot;ScrollBar&quot; widget manual entry for details on the horizsb component item.</dd>
</dl>

<pre>Name:	<b>vertsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertsb component is the vertical scroll bar. See the &quot;ScrollBar&quot; widget manual entry for details on the vertsb component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::scrolledframe .sf -width 150 -height 180 \
  -labelon yes -labeltext scrolledframe
set cs [.sf childsite]
pack [button $cs.b1 -text Hello] -pady 10
pack [button $cs.b2 -text World] -pady 10
pack [button $cs.b3 -text &quot;This is a test&quot;] -pady 10
pack [button $cs.b4 -text &quot;This is a really big button&quot;] -pady 10
pack [button $cs.b5 -text &quot;This is another really big button&quot;] -pady 10
pack [button $cs.b6 -text &quot;This is the last really big button&quot;] -pady 10
pack .sf -expand yes -fill both -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<dl> 
<dt>Mark L. Ulferts</dt> 
 
<dt>Sue Yockey</dt> 

</dl> <h2>KEYWORDS</h2>
<p>scrolledframe, frame, widget</p>
