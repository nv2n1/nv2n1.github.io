---
title: "label(3)"
name: "label"
section: "3"
letter: "l"
url: "/docs/linux/man/3-label/"
description: "label – Create and manipulate 'label' non-interactive text or image widgets"
---

<p>label – Create and manipulate 'label' non-interactive text or image widgets</p> <h2>SYNOPSIS</h2>
<pre><code>label pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-activebackground	-disabledforeground	-padx</b>
<b>-activeforeground	-font	-pady</b>
<b>-anchor	-foreground	-relief</b>
<b>-background	-highlightbackground	-takefocus</b>
<b>-bitmap	-highlightcolor	-text</b>
<b>-borderwidth	-highlightthickness	-textvariable</b>
<b>-compound	-image	-underline</b>
<b>-cursor	-justify	-wraplength</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies a desired height for the label. If an image or bitmap is being displayed in the label then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in lines of text. If this option is not specified, the label's desired height is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Specifies one of three states for the label: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In normal state the button is displayed using the <b>-foreground</b> and <b>-background</b> options. In active state the label is displayed using the <b>-activeforeground</b> and <b>-activebackground</b> options. In the disabled state the <b>-disabledforeground</b> and <b>-background</b> options determine how the button is displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies a desired width for the label. If an image or bitmap is being displayed in the label then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in characters. If this option is not specified, the label's desired width is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>label</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a label widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the label such as its colors, font, text, and initial relief. The <b>label</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist.</p>
<p>A label is a widget that displays a textual string, bitmap or image. If text is displayed, it must all be in a single font, but it can occupy multiple lines on the screen (if it contains newlines or if wrapping occurs because of the <b>-wraplength</b> option) and one of the characters may optionally be underlined using the <b>-underline</b> option. The label can be manipulated in a few simple ways, such as changing its relief or text, using the commands described below.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>label</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre><p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for label widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>label</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>label</b> command.</dd>
</dl> <h2>BINDINGS</h2>
<p>When a new label is created, it has no default event bindings: labels are not intended to be interactive.</p> <h2>EXAMPLE</h2> <pre># Make the widgets
<b>label</b> .t -text &quot;This widget is at the top&quot;    -bg red
<b>label</b> .b -text &quot;This widget is at the bottom&quot; -bg green
<b>label</b> .l -text &quot;Left\nHand\nSide&quot;
<b>label</b> .r -text &quot;Right\nHand\nSide&quot;
text .mid
.mid insert end &quot;This layout is like Java's BorderLayout&quot;
# Lay them out
pack .t   -side top    -fill x
pack .b   -side bottom -fill x
pack .l   -side left   -fill y
pack .r   -side right  -fill y
pack .mid -expand 1    -fill both</pre> <h2>SEE ALSO</h2>
<p>labelframe(3tk), button(3tk), ttk::label(3tk)</p> <h2>KEYWORDS</h2>
<p>label, widget</p>
