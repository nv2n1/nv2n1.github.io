---
title: "iwidgets_panedwindow(3)"
name: "iwidgets_panedwindow"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_panedwindow/"
description: "iwidgets::panedwindow – Create and manipulate a paned window widget"
---

<p>iwidgets::panedwindow – Create and manipulate a paned window widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::panedwindow pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Panedwindow</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the overall height of the paned window in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10 pixels.</dd>
</dl>

<pre>Name:	<b>orient</b>
Class:	<b>Orient</b>
Command-Line Switch:	<b>-orient</b></pre>
<dl> 
 
<dd>Specifies the orientation of the separators: <b>vertical</b> or <b>horizontal</b>. The default is horizontal.</dd>
</dl>

<pre>Name:	<b>sashBorderWidth</b>
Class:	<b>BorderWidth</b>
Command-Line Switch:	<b>-sashborderwidth</b></pre>
<dl> 
 
<dd>Specifies a value indicating the width of the 3-D border to draw around the outside of the sash in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 2 pixels.</dd>
</dl>

<pre>Name:	<b>sashCursor</b>
Class:	<b>Cursor</b>
Command-Line Switch:	<b>-sashcursor</b></pre>
<dl> 
 
<dd>Specifies the type of cursor to be displayed in the sash. The default is crosshair.</dd>
</dl>

<pre>Name:	<b>sashHeight</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-sashheight</b></pre>
<dl> 
 
<dd>Specifies the height of the sash in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10 pixels.</dd>
</dl>

<pre>Name:	<b>sashIndent</b>
Class:	<b>SashIndent</b>
Command-Line Switch 	<b>sashindent</b></pre>
<dl> 
 
<dd>Specifies the placement of the sash along the panes in any of the forms acceptable to <b>Tk_GetPixels</b>. A positive value causes the sash to be offset from the near (left/top) side of the pane, and a negative value causes the sash to be offset from the far (right/bottom) side. If the offset is greater than the width, then the sash is placed flush against the side. The default is -10 pixels.</dd>
</dl>

<pre>Name:	<b>sashWidth</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-sashwidth</b></pre>
<dl> 
 
<dd>Specifies the width of the sash in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10 pixels.</dd>
</dl>

<pre>Name:	<b>showHandle</b>
Class:	<b>ShowHandle</b>
Command-Line Switch:	<b>-showhandle</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the sashes on the window panes. The default is 1, and valid options are 0 and 1.</dd>
</dl>

<pre>Name:	<b>thickness</b>
Class:	<b>Thickness</b>
Command-Line Switch:	<b>-thickness</b></pre>
<dl> 
 
<dd>Specifies the thickness of the separators in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 3 pixels.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the overall width of the paned window in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10 pixels.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::panedwindow</b> command creates a multiple paned window widget capable of orienting the panes either vertically or horizontally. Each pane is itself a frame acting as a child site for other widgets. The border separating each pane contains a sash which allows user positioning of the panes relative to one another.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::panedwindow</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</p>
<p>Many of the widget commands for the <b>panedwindow</b> take as one argument an indicator of which pane of the paned window to operate on. These indicators are called <i>indexes</i> and allow reference and manipulation of panes regardless of their current map state. Paned window indexes may be specified in any of the following forms:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the pane numerically, where 0 corresponds to the nearest (top/left-most) pane of the paned window.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the farthest (bottom/right-most) pane of the paned window.</dd> 
<dt><i>pattern</i></dt> 
<dd>If the index doesn't satisfy one of the above forms then this form is used. <i>Pattern</i> is pattern-matched against the tag of each pane in the panedwindow, in order from left/top to right/left, until a matching entry is found. The rules of <b>Tcl_StringMatch</b> are used.  </dd>
</dl> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>add</b> <i>tag</i> ?<i>option value option value</i>?</dt> 
<dd>Adds a new pane to the paned window on the far side (right/bottom). The following options may be specified:</dd>
</dl> <dl> 
<dt><b>-margin</b> <i>value</i></dt> 
<dd>Specifies the border distance between the pane and pane contents is any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 8 pixels.</dd> 
<dt><b>-minimum</b> <i>value</i></dt> 
<dd>Specifies the minimum size that a pane's contents may reach not inclusive of twice the margin in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10 pixels. <p>The <b>add</b> method returns the path name of the pane.</p> </dd>
</dl> <dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::panedwindow</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b> ?<i>index</i>?</dt> 
<dd>Returns a list of the child site path names or a specific child site given an index. The list is constructed from the near side (left/top) to the far side (right/bottom).</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::panedwindow</b> command.</dd> 
<dt><i>pathName </i><b>delete</b> <i>index</i></dt> 
<dd>Deletes a specified pane given an <i>index</i>.</dd> 
<dt><i>pathName </i><b>fraction</b> <i>percentage</i> <i>percentage</i> ?<i>percentage percentage ...</i>?</dt> 
<dd>Sets the visible percentage of the panes. Specifies a set of percentages which are applied to the visible panes from the near side (left/top). The number of percentages must be equal to the current number of visible (mapped) panes and add up to 100.</dd> 
<dt><i>pathName </i><b>hide</b> <i>index</i></dt> 
<dd>Changes the visiblity of the specified pane, allowing a previously displayed pane to be visually removed rather than deleted.</dd> 
<dt><i>pathName </i><b>index</b> <i>index</i></dt> 
<dd>Returns the numerical index corresponding to index.</dd> 
<dt><i>pathName </i><b>insert </b><i>index</i> <i>tag</i> ?<i>option value option value ...</i>?</dt> 
<dd>Same as the <b>add</b> command except that it inserts the new pane just before the one given by <i>index</i>, instead of appending to the end of the panedwindow. The <i>option</i>, and <i>value</i> arguments have the same interpretation as for the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>paneconfigure</b> <i>index</i> ?<i>options</i>?</dt> 
<dd>This command is similar to the <b>configure</b> command, except that it applies to the options for an individual pane, whereas <b>configure</b> applies to the options for the paned window as a whole. <i>Options</i> may have any of the values accepted by the <b>add</b> widget command. If <i>options</i> are specified, options are modified as indicated in the command and the command returns an empty string. If no <i>options</i> are specified, returns a list describing the current options for entry <i>index</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list).</dd> 
<dt><i>pathName </i><b>reset</b></dt> 
<dd>Redisplays the pane window using default percentages.</dd> 
<dt><i>pathName </i><b>show</b> <i>index</i></dt> 
<dd>Changes the visiblity of the specified pane, allowing a previously hidden pane to be displayed.  </dd>
</dl> <h2>NOTES</h2>
<dl> 
 
<dd>Dynamic changing of the margin and or minimum options to values which make the current configuration invalid will block subsequent sash movement until the fractions are modified via the fraction method. For example a panedwindow is created with three panes and the minimum and margin options are at their default settings. Next the user moves the sashes to compact the panes to one side. Now, if the minimum is increased on the most compressed pane via the paneconfigure method to a large enough value, then sash movement is blocked until the fractions are adjusted. This situation is unusual and under normal operation of the panedwindow, this problem will never occur.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::panedwindow .pw -width 300 -height 300 
 .pw add top
 .pw add middle -margin 10
 .pw add bottom -margin 10 -minimum 10
 pack .pw -fill both -expand yes
 foreach pane [.pw childSite] {
    button $pane.b -text $pane -relief raised -borderwidth 2
    pack $pane.b -fill both -expand yes
 }
 .pw fraction 50 30 20
 .pw paneconfigure 0 -minimum 20
 .pw paneconfigure bottom -margin 15</pre>  <h2>ACKNOWLEDGEMENTS:</h2>
<p>Jay Schmidgall</p>
<dl> 
 
<dd>1994 - Base logic posted to comp.lang.tcl</dd>
</dl>
<p>Joe Hidebrand &lt;hildjj@fuentez.com&gt;</p>
<dl> 
 
<dd>07/25/94 - Posted first multipane version to comp.lang.tcl</dd> 
 
<dd>07/28/94 - Added support for vertical panes</dd>
</dl>
<p>Ken Copeland &lt;ken@hilco.com&gt;</p>
<dl> 
 
<dd>09/28/95 - Smoothed out the sash movement and added squeezable panes.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>panedwindow, widget</p>
