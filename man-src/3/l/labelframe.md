---
title: "labelframe(3)"
name: "labelframe"
section: "3"
letter: "l"
url: "/docs/linux/man/3-labelframe/"
description: "labelframe – Create and manipulate 'labelframe' labelled container widgets"
---

<p>labelframe – Create and manipulate 'labelframe' labelled container widgets</p> <h2>SYNOPSIS</h2>
<pre><code>labelframe pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-borderwidth	-highlightbackground	-pady</b>
<b>-cursor	-highlightcolor	-relief</b>
<b>-font	-highlightthickness	-takefocus</b>
<b>-foreground	-padx	-text</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-background</b>
Database Name:	<b>background</b>
Database Class:	<b>Background</b></pre>
<dl> 
 
<dd>This option is the same as the standard <b>-background</b> option except that its value may also be specified as an empty string. In this case, the widget will display no background or border, and no colors will be consumed from its colormap for its background and border.</dd>
</dl>

<pre>Command-Line Name:	<b>-class</b>
Database Name:	<b>class</b>
Database Class:	<b>Class</b></pre>
<dl> 
 
<dd>Specifies a class for the window. This class will be used when querying the option database for the window's other options, and it will also be used later for other purposes such as bindings. The <b>-class</b> option may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-colormap</b>
Database Name:	<b>colormap</b>
Database Class:	<b>Colormap</b></pre>
<dl> 
 
<dd>Specifies a colormap to use for the window. The value may be either <b>new</b>, in which case a new colormap is created for the window and its children, or the name of another window (which must be on the same screen and have the same visual as <i>pathName</i>), in which case the new window will use the colormap from the specified window. If the <b>-colormap</b> option is not specified, the new window uses the same colormap as its parent. This option may not be changed with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies the desired height for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl>

<pre>Command-Line Name:	<b>-labelanchor</b>
Database Name:	<b>labelAnchor</b>
Database Class:	<b>LabelAnchor</b></pre>
<dl> 
 
<dd>Specifies where to place the label. A label is only displayed if the <b>-text</b> option is not the empty string. Valid values for this option are (listing them clockwise) <b>nw</b>, <b>n</b>, <b>ne</b>, <b>en</b>, <b>e</b>, <b>es</b>, <b>se</b>, <b>s</b>,<b>sw</b>, <b>ws</b>, <b>w</b> and <b>wn</b>. The default value is <b>nw</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-labelwidget</b>
Database Name:	<b>labelWidget</b>
Database Class:	<b>LabelWidget</b></pre>
<dl> 
 
<dd>Specifies a widget to use as label. This overrides any <b>-text</b> option. The widget must exist before being used as <b>-labelwidget</b> and if it is not a descendant of this window, it will be raised above it in the stacking order.</dd>
</dl>

<pre>Command-Line Name:	<b>-visual</b>
Database Name:	<b>visual</b>
Database Class:	<b>Visual</b></pre>
<dl> 
 
<dd>Specifies visual information for the new window in any of the forms accepted by <b>Tk_GetVisual</b>. If this option is not specified, the new window will use the same visual as its parent. The <b>-visual</b> option may not be modified with the <b>configure</b> widget command.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies the desired width for the window in any of the forms acceptable to <b>Tk_GetPixels</b>. If this option is less than or equal to zero then the window will not request any size at all.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>labelframe</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a labelframe widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the labelframe such as its background color and relief. The <b>labelframe</b> command returns the path name of the new window.</p>
<p>A labelframe is a simple widget. Its primary purpose is to act as a spacer or container for complex window layouts. It has the features of a <b>frame</b> plus the ability to display a label.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>labelframe</b> command creates a new Tcl command whose name is the same as the path name of the labelframe's window. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre><p><i>PathName</i> is the name of the command, which is the same as the labelframe widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for frame widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>labelframe</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>labelframe</b> command.</dd>
</dl> <h2>BINDINGS</h2>
<p>When a new labelframe is created, it has no default event bindings: labelframes are not intended to be interactive.</p> <h2>EXAMPLE</h2>
<p>This shows how to build part of a GUI for a hamburger vendor. The <b>labelframe</b> widgets are used to organize the available choices by the kinds of things that the choices are being made over.</p>
 <pre>grid [<b>labelframe</b> .burger -text &quot;Burger&quot;] \
     [<b>labelframe</b> .bun    -text &quot;Bun&quot;] -sticky news
grid [<b>labelframe</b> .cheese -text &quot;Cheese Option&quot;] \
     [<b>labelframe</b> .pickle -text &quot;Pickle Option&quot;] -sticky news
foreach {type name val} {
    burger Beef    beef
    burger Lamb    lamb
    burger Vegetarian beans
    bun    Plain   white
    bun    Sesame  seeds
    bun    Wholemeal brown
    cheese None    none
    cheese Cheddar cheddar
    cheese Edam    edam
    cheese Brie    brie
    cheese Gruy\u00e8re gruyere
    cheese &quot;Monterey Jack&quot; jack
    pickle None    none
    pickle Gherkins gherkins
    pickle Onions  onion
    pickle Chili   chili
} {
    set w [radiobutton .$type.$val -text $name -anchor w \
            -variable $type -value $val]
    pack $w -side top -fill x
}
set burger beef
set bun    white
set cheese none
set pickle none</pre> <h2>SEE ALSO</h2>
<p>frame(3tk), label(3tk), ttk::labelframe(3tk)</p> <h2>KEYWORDS</h2>
<p>labelframe, widget</p>
