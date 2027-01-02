---
title: "iwidgets_scrolledcanvas(3)"
name: "iwidgets_scrolledcanvas"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_scrolledcanvas/"
description: "iwidgets::scrolledcanvas – Create and manipulate scrolled canvas widgets"
---

<p>iwidgets::scrolledcanvas – Create and manipulate scrolled canvas widgets</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::scrolledcanvas pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Scrolledwidget &lt;- iwidgets::Scrolledcanvas</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground    background         borderWidth       cursor</b>
<b>exportSelection     font               foreground        highlightColor</b>
<b>highlightThickness  insertBorderWidth  insertOffTime     insertOnTime</b>
<b>insertWidth         relief             selectBackground  selectBorderWidth</b>
<b>selectForeground</b>	</pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>closeEnough</b>	<b>confine</b>	<b>scrollRegion</b>	<b>xScrollIncrement</b>
<b>yScrollIncrement</b></pre>
<p>See the &quot;canvas&quot; widget manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>disabledForeground</b>	<b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>
<b>labelMargin</b>	<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>
<b>state</b>	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>autoMargin</b>
Class:	<b>AutoMargin</b>
Command-Line Switch:	<b>-automargin</b></pre>
<dl> 
 
<dd>Specifies the autoresize extra margin to reserve. This option is only effective with autoresize turned on. The default is 10.</dd>
</dl>

<pre>Name:	<b>autoResize</b>
Class:	<b>AutoResize</b>
Command-Line Switch:	<b>-autoresize</b></pre>
<dl> 
 
<dd>Automatically adjusts the scrolled region to be the bounding box covering all the items in the canvas following the execution of any method which creates or destroys items. Thus, as new items are added, the scrollbars adjust accordingly.</dd>
</dl>

<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the scrolled canvas widget in any of the forms acceptable to <b>Tk_GetPixels</b>. The default height is 30 pixels.</dd>
</dl>

<pre>Name:	<b>hscrollMode</b>
Class:	<b>ScrollMode</b>
Command-Line Switch:	<b>-hscrollmode</b></pre>
<dl> 
 
<dd>Specifies the the display mode to be used for the horizontal scrollbar: <b>static, dynamic,</b> or <b>none</b>. In static mode, the scroll bar is displayed at all times. Dynamic mode displays the scroll bar as required, and none disables the scroll bar display. The default is static.</dd>
</dl>

<pre>Name:	<b>sbWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-sbwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default width is 15 pixels..</dd>
</dl>

<pre>Name:	<b>scrollMargin</b>
Class:	<b>ScrollMargin</b>
Command-Line Switch:	<b>-scrollmargin</b></pre>
<dl> 
 
<dd>Specifies the distance between the canvas and scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>textBackground</b>
Class:	<b>Background</b>
Command-Line Switch <b>-textbackground</b></pre>
<dl> 
 
<dd>Specifies the background color for the canvas. This allows the background within the canvas to be different from the normal background color.</dd>
</dl>

<pre>Name:	<b>vscrollMode</b>
Class:	<b>ScrollMode</b>
Command-Line Switch:	<b>-vscrollmode</b></pre>
<dl> 
 
<dd>Specifies the the display mode to be used for the vertical scrollbar: <b>static, dynamic,</b> or <b>none</b>. In static mode, the scroll bar is displayed at all times. Dynamic mode displays the scroll bar as required, and none disables the scroll bar display. The default is static.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the scrolled canvas widget in any of the forms acceptable to <b>Tk_GetPixels</b>. The default height is 30 pixels.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::scrolledcanvas</b> command creates a scrolled canvas with additional options to manage horizontal and vertical scrollbars. This includes options to control which scrollbars are displayed and the method, i.e. statically or dynamically.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::scrolledcanvas</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scrolledcanvas widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>addtag</b>	<b>bbox</b>	<b>bind</b>	<b>canvasx</b>
<b>canvasy</b><b>	</b><b>coords</b>	<b>create</b>	<b>dchars</b>
<b>delete</b>	<b>dtag</b>	<b>find</b>	<b>focus</b>
<b>gettags</b>	<b>icursor</b>	<b>index</b>	<b>insert</b>
<b>itemconfigure</b>	<b>lower</b>	<b>move</b>	<b>postscript</b>
<b>raise</b>	<b>scale</b>	<b>scan</b>	<b>select</b>
<b>type</b>	<b>xview</b>	<b>yview</b></pre>
<p>See the &quot;canvas&quot; manual entry for details on the associated methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledcanvas</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Returns the child site widget path name.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledcanvas</b> command.</dd> 
<dt><i>pathName </i><b>justify </b><i>direction</i></dt> 
<dd>Justifies the canvas contents via the scroll bars in one of four directions: <b>left</b>, <b>right</b>, <b>top</b>, or <b>bottom</b>.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>canvas</b>
Class:	<b>Canvas</b></pre>
<dl> 
 
<dd>The canvas component is the canvas widget. See the &quot;canvas&quot; widget manual entry for details on the canvas component item.</dd>
</dl>

<pre>Name:	<b>horizsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizsb component is the horizontal scroll bar. See the &quot;ScrollBar&quot; widget manual entry for details on the horizsb component item.</dd>
</dl>

<pre>Name:	<b>vertsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertsb component is the vertical scroll bar. See the &quot;ScrollBar&quot; widget manual entry for details on the vertsb component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre>  package require Iwidgets 4.0
  iwidgets::scrolledcanvas .sc 
  .sc create rectangle 100 100 400 400 -fill red
  .sc create rectangle 300 300 600 600 -fill green
  .sc create rectangle 200 200 500 500 -fill blue
  pack .sc -padx 10 -pady 10 -fill both -expand yes</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>scrolledcanvas, canvas, widget</p>
