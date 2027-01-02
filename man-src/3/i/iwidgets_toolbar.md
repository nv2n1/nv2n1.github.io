---
title: "iwidgets_toolbar(3)"
name: "iwidgets_toolbar"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_toolbar/"
description: "iwidgets::toolbar – Create and manipulate a tool bar"
---

<p><b>iwidgets::toolbar</b> - Create and manipulate a tool bar</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::toolbar pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Toolbar</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground     activeForeground    background  borderWidth</b>
<b>cursor               disabledForeground  font        foreground</b>
<b>highlightBackground  highlightColor      highlightThickness</b>
<b>insertBackground     insertForeground    orient      selectBackground</b>
<b>selectBorderWidth    selectForeground    state       troughColor</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options. For widgets added to the toolbar, these options will be propogated if the widget supports the option. For example, all widgets that support a font option will be changed if the the toolbar's font option is configured.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>balloonBackground</b>
Class:	<b>BalloonBackground</b>
Command-Line Switch:	<b>-ballooonbackground</b></pre>
<dl> 
 
<dd>Specifies the background color of the balloon help displayed at the bottom center of a widget on the toolbar that has a non empty string for its balloonStr option. The default color is yellow.</dd>
</dl>

<pre>Name:	<b>balloonDelay1</b>
Class:	<b>BalloonDelay1</b>
Command-Line Switch:	<b>-balloondelay1</b></pre>
<dl> 
 
<dd>Specifies the length of time (in milliseconds) to wait before initially posting a balloon help hint window. This delay is in effect whenever 1) the mouse leaves the toolbar, or 2) a toolbar item is selected with the mouse button.</dd>
</dl>

<pre>Name:	<b>balloonDelay2</b>
Class:	<b>BalloonDelay2</b>
Command-Line Switch:	<b>-balloondelay2</b></pre>
<dl> 
 
<dd>Specifies the length of time (in milliseconds) to wait before continuing to post balloon help hint windows. This delay is in effect after the first time a balloon hint window is activated. It remains in effect until 1) the mouse leaves the toolbar, or 2) a toolbar item is selected with the mouse button.</dd>
</dl>

<pre>Name:	<b>balloonFont</b>
Class:	<b>BalloonFont</b>
Command-Line Switch:	<b>-balloonfont</b></pre>
<dl> 
 
<dd>Specifies the font of the balloon help text displayed at the bottom center of a widget on the toolbar that has a non empty string for its balloonStr option. The default font is 6x10.</dd>
</dl>

<pre>Name:	<b>balloonForeground</b>
Class:	<b>BalloonForeground</b>
Command-Line Switch:	<b>-ballooonforeground</b></pre>
<dl> 
 
<dd>Specifies the foreground color of the balloon help displayed at the bottom center of a widget on the toolbar that has a non empty string for its balloonStr option. The default color is black.</dd>
</dl>

<pre>Name:	<b>helpVariable</b>
Class:	<b>HelpVariable</b>
Command-Line Switch:	<b>-helpvariable</b></pre>
<dl> 
 
<dd>Specifies the global variable to update whenever the mouse is in motion over a toolbar widget. This global variable is updated with the current value of the active widget's helpStr. Other widgets can &quot;watch&quot; this variable with the trace command, or as is the case with entry or label widgets, they can set their textVariable to the same global variable. This allows for a simple implementation of a help status bar. Whenever the mouse leaves a menu entry, the helpVariable is set to the empty string {}.</dd>
</dl>

<pre>Name:	<b>orient</b>
Class:	<b>Orient</b>
Command-Line Switch:	<b>-orient</b></pre>
<dl> 
 
<dd>Specifies the orientation of the toolbar. Must be either horizontal or vertical.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::toolbar</b> command creates a new window (given by the pathName argument) and makes it into a <b>toolbar</b> widget. Additional options, described above may be specified on the command line or in the option database to configure aspects of the toolbar such as its colors, font, and orientation. The <b>iwidgets::toolbar</b> command returns its pathName argument. At the time this command is invoked, there must not exist a window named pathName, but pathName's parent must exist.</p>
<p>A <b>toolbar</b> is a widget that displays a collection of widgets arranged either in a row or a column (depending on the value of the -orient option). This collection of widgets is usually for user convenience to give access to a set of commands or settings. Any widget may be placed on a toolbar. However, command or value-oriented widgets (such as button, radiobutton, etc.) are usually the most useful kind of widgets to appear on a toolbar.</p>
<p>In addition, the toolbar adds two new options to all widgets that are added to it. These are the <b>helpStr</b> and <b>balloonStr</b> options. See the discussion for the widget command add below.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<p>The iwidgets::toolbar command creates a new Tcl command whose name is pathName. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName</i> <i>option</i> <i>?arg arg ...?</i></pre> <p>Option and args determine the exact behavior of the command.</p>
<p>Many of the widget commands for a toolbar take as one argument an indicator of which widget item of the toolbar to operate on. The indicator is called an <b>index</b> and may be specified in any of the following forms:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the widget numerically, where 0 corresponds to the first widget in the notebook, 1 to the second, and so on. (For horizontal, 0 is the leftmost; for vertical, 0 is the topmost).</dd> 
<dt><b>end</b></dt> 
<dd>Specifes the last widget in the toolbar's index. If the toolbar is empty this will return -1.</dd> 
<dt><b>last</b></dt> 
<dd>Same as end.</dd> 
<dt><i>pattern</i></dt> 
<dd>If the index doesn't satisfy any of the above forms, then this form is used. Pattern is pattern-matched against the widgetName of each widget in the toolbar, in order from the first to the last widget, until a matching entry is found. An exact match must occur.</dd>
</dl>
<p>The following commands are possible for toolbar widgets:</p>
<dl> 
<dt><i>pathName</i> <b>add</b> <i>widgetCommand</i> <i>widgetName</i> <i>?option value?</i></dt> 
<dd>Adds a widget with the command widgetCommand whose name is widgetName to the toolbar. If widgetCommand is radiobutton or checkbutton, its packing is slightly padded to match the geometry of button widgets. In addition, the indicatorOn option is false by default and the selectColor is that of the toolbar background by default. This allows Radiobutton and Checkbutton widgets to be added as icons by simply setting their bitmap or image options. If additional arguments are present, they are the set of available options that the widget type of <i>widgetCommand</i> supports. In addition they may also be one of the following options:</dd>
</dl> <dl> 
<dt><b>-helpstr</b> <i>value</i></dt> 
<dd>Specifes the help string to associate with the widget. When the mouse moves over the widget, the variable denoted by <b>helpVariable</b> is set to <b>helpStr</b>. Another widget can bind to the helpVariable and thus track status help.</dd> 
<dt><b>-balloonstr</b> <i>value</i></dt> 
<dd>Specifes the string to display in a balloon window for this widget. A balloon window is a small popup window centered at the bottom of the widget. Usually the <b>balloonStr</b> value is the name of the item on the toolbar. It is sometimes known as a hint window.</dd>
<dd>When the mouse moves into an item on the toolbar, a timer is set based on the value of <b>balloonDelay1</b>. If the mouse stays inside the item for <b>balloonDelay1</b>, the balloon window will pop up displaying the <b>balloonStr</b> value. Once the balloon window is posted, a new timer based on <b>balloonDelay2</b> is set. This is typically a shorter timer. If the mouse is moved to another item, the window is unposted and a new window will be posted over the item if the shorter delay time is satisfied.</dd> 
 
<dd>While the balloon window is posted, it can also be unposted if the item is selected. In this case the timer is reset to <b>balloonDelay1</b>. Whenever the mouse leaves the toolbar, the timer is also reset to <b>balloonDelay1</b>.</dd> 
 
<dd>This window posting/unposting model is the same model used in the Windows95 environment.</dd></dl> <dl> 
<dt><i>pathName</i> <b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i> <i>value</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for pathName (see Tk_ConfigureInfo for information on the format of this list). If <i>option</i> is specified with no value, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no option is specified). If one or more option-value pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string.</dd> 
<dt><i>pathName</i> <b>delete</b> <i>index</i> ?<i>index2</i>?</dt> 
<dd>This command deletes all items between <i>index</i> and <i>index2</i> inclusive. If <i>index2</i> is omitted then it defaults to <i>index</i>. Returns an empty string.</dd> 
<dt><i>pathName</i> <b>index</b> <i>index</i></dt> 
<dd>Returns the widget's numerical index for the entry corresponding to <i>index</i>. If <i>index</i> is not found, -1 is returned.</dd> 
<dt><i>pathName</i> <b>insert</b> <i>beforeIndex</i> <i>widgetCommand</i> <i>widgetName</i> <i>?option value?</i></dt> 
 
<dt>Insert a new item named <i>widgetName</i> with the</dt> 
<dd>command <i>widgetCommand</i> before the item specified by <i>beforeIndex</i>. If <i>widgetCommand</i> is <b>radiobutton</b> or <b>checkbutton</b>, its packing is slightly padded to match the geometry of button widgets. In addition, the <b>indicatorOn</b> option is <b>false</b> by default and the <b>selectColor</b> is that of the toolbar background by default. This allows <b>Radiobutton</b> and <b>Checkbutton</b> widgets to be added as icons by simply setting their <b>bitmap</b> or <b>image</b> options. The set of available options is the same as specified in the <b>ad</b> command.</dd> 
<dt><i>pathName</i> <b>itemcget</b> <i>index</i> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> for index. The item type of <i>index</i> determines the valid available options.</dd> 
<dt><i>pathName</i> <b>itemconfigure</b> <i>index</i> <i>?option value?</i></dt> 
<dd>Query or modify the configuration options of the widget of the toolbar specified by <i>index</i>. If no option is specified, returns a list describing all of the available options for <i>index</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no value, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no option is specified). If one or more option-value pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. The item type of <i>index</i> determines the valid available options. The set of available options is the same as specified in the <b>ad</b> command.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::toolbar .tb -helpvariable statusVar
 .tb add button item1 \
    -helpstr &quot;Save It&quot; -bitmap @./icons/Tool_32_box.xbm \
    -balloonstr &quot;Save&quot; -command {puts 1}
 .tb add button item2 \
    -helpstr &quot;Save It&quot; -bitmap @./icons/Tool_32_brush.xbm \
    -balloonstr &quot;Save&quot; -command {puts 1}
 .tb add button item3 \
    -helpstr &quot;Save It&quot; -bitmap @./icons/Tool_32_cut.xbm \
    -balloonstr &quot;Save&quot; -command {puts 1}
 .tb add button item4 \
    -helpstr &quot;Save It&quot; -bitmap @./icons/Tool_32_draw.xbm \
    -balloonstr &quot;Save&quot; -command {puts 1}
 .tb add button item5 \
    -bitmap @./icons/Tool_32_erase.xbm -helpstr &quot;Play It&quot; \
    -command {puts 2}
 .tb add frame filler \
    -borderwidth 1 -width 10 -height 10
 .tb add radiobutton item6 \
    -bitmap @./icons/Tool_32_oval.xbm -command {puts 4} \
    -variable result -value OPEN -helpstr &quot;Radio Button # 1&quot; \
    -balloonstr &quot;Radio&quot;
 .tb add radiobutton item7 \
    -bitmap @./icons/Tool_32_line.xbm -command {puts 5} \
    -variable result -value CLOSED
 .tb add checkbutton item8 \
    -bitmap @./icons/Tool_32_text.xbm -command {puts 6} \
    -variable checkit -onvalue yes -offvalue no    
 .tb add checkbutton check2 \
    -bitmap @./icons/Tool_32_points.xbm -command {puts 7} \
     -variable checkit2 -onvalue yes -offvalue no    
 pack .tb -side top -anchor nw</pre>  <h2>AUTHOR</h2>
<p>Bill Scott</p> <h2>KEYWORDS</h2>
<p>toolbar, button, radiobutton, checkbutton, iwidgets, widget</p>
