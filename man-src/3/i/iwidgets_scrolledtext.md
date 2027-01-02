---
title: "iwidgets_scrolledtext(3)"
name: "iwidgets_scrolledtext"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_scrolledtext/"
description: "iwidgets::scrolledtext – Create and manipulate a scrolled text widget"
---

<p>iwidgets::scrolledtext – Create and manipulate a scrolled text widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::scrolledtext pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Scrolledwidget &lt;- iwidgets::Scrolledtext</p> <h2>STANDARD OPTIONS</h2>
<pre><b>activeBackground</b>	<b>background</b>	<b>borderWidth</b>	<b>cursor</b>
<b>exportSelection</b>		<b>foreground</b>	<b>highlightColor</b>
<b>highlightThickness</b>	<b>insertBackground</b>
<b>insertBorderWidth</b>	<b>insertOffTime</b>	<b>insertOnTime</b>
<b>insertWidth</b>		<b>padX</b>	<b>padY</b>
<b>relief</b>		<b>selectBackground</b>
<b>selectBorderWidth</b>	<b>selectForeground</b>
<b>setGrid</b> </pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget manual entry for details on the above associated options.</p>

<pre><b>spacing1</b>	<b>spacing2</b>	<b>spacing3</b>	<b>state</b>
<b>tabs</b>	<b>wrap</b></pre>
<p>See the &quot;text&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>disabledForeground</b>	<b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>
<b>labelMargin</b>	<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b>
<b>state</b>	<b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the scrolled text as an entire unit. The value may be specified in any of the forms acceptable to <b>Tk_GetPixels</b>. Any additional space needed to display the other components such as labels, margins, and scrollbars force the text to be compressed. A value of zero along with the same value for the width causes the value given for the visibleitems option to be applied which administers geometry constraints in a different manner. The default height is zero.</dd>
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
 
<dd>Specifies the width of the scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>.</dd>
</dl>

<pre>Name:	<b>scrollMargin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-scrollmargin</b></pre>
<dl> 
 
<dd>Specifies the distance between the text area and scrollbar in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>textBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-textbackground</b></pre>
<dl> 
 
<dd>Specifies the background color for the text area in any of the forms acceptable to <b>Tk_GetColor</b>.</dd>
</dl>

<pre>Name:	<b>textFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-textfont</b></pre>
<dl> 
 
<dd>Specifies the font to be used in the scrolled text area.</dd>
</dl>

<pre>Name:	<b>visibleitems</b>
Class:	<b>VisibleItems</b>
Command-Line Switch:	<b>-visibleitems</b></pre>
<dl> 
 
<dd>Specifies the widthxheight in characters and lines for the text. This option is only administered if the width and height options are both set to zero, otherwise they take precedence. The default value is 80x24. With the visibleitems option engaged, geometry constraints are maintained only on the text. The size of the other components such as labels, margins, and scroll bars, are additive and independent, effecting the overall size of the scrolled text. In contrast, should the width and height options have non zero values, they are applied to the scrolled text as a whole. The text is compressed or expanded to maintain the geometry constraints.</dd>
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
 
<dd>Specifies the width of the scrolled text as an entire unit. The value may be specified in any of the forms acceptable to <b>Tk_GetPixels</b>. Any additional space needed to display the other components such as labels, margins, and scrollbars force the text to be compressed. A value of zero along with the same value for the height causes the value given for the visibleitems option to be applied which administers geometry constraints in a different manner. The default width is zero.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::scrolledtext</b> command creates a scrolled text widget with additional options to manage the scrollbars. This includes options to control the method in which the scrollbars are displayed, i.e. statically or dynamically. Options also exist for adding a label to the scrolled text area and controlling its position. Import/export of methods are provided for file I/O.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::scrolledtext</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scrolledtext widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>bbox</b>	<b>compare</b>	<b>debug</b>	<b>delete</b>	
<b>dlineinfo</b>	<b>get</b>	<b>image</b>	<b>index</b>
<b>insert</b>	<b>mark</b>	<b>scan</b>	<b>search</b>
<b>see</b>	<b>tag</b>	<b>window</b>	<b>xview</b>
<b>yview</b></pre>
<p>See the &quot;text&quot; manual entry for details on the standard methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledtext</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Returns the child site widget path name.</dd> 
<dt><i>pathName </i><b>clear</b></dt> 
<dd>Clear the text area of all characters.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledtext</b> command.</dd> 
<dt><i>pathName </i><b>import</b> <i>filename</i> ?<i>index</i>?</dt> 
<dd>Load the text from a file into the text area at the <i>index</i>. The <i>filename</i> must exist.</dd> 
<dt><i>pathName </i><b>export</b> <i>filename</i></dt> 
<dd>Write text to a file. If <i>filename</i> exists then contents are replaced with text widget contents.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>text</b>
Class:	<b>Text</b></pre>
<dl> 
 
<dd>The text component is the text widget. See the &quot;text&quot; widget manual entry for details on the text component item.</dd>
</dl>

<pre>Name:	<b>horizsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizsb component is the horizontal scroll bar. See the &quot;scrollbar&quot; widget manual entry for details on the horizsb component item.</dd>
</dl>

<pre>Name:	<b>vertsb</b>
Class:	<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertsb component is the vertical scroll bar. See the &quot;scrollbar&quot; widget manual entry for details on the vertsb component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 option add *textBackground white
 iwidgets::scrolledtext .st -hscrollmode dynamic -labeltext &quot;Password File&quot;
 pack .st -padx 10 -pady 10 -fill both -expand yes
 .st import /etc/passwd</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>scrolledtext, text, widget</p>
