---
title: "button(3)"
name: "button"
section: "3"
letter: "b"
url: "/docs/linux/man/3-button/"
description: "button – Create and manipulate 'button' action widgets"
---

<p>button – Create and manipulate 'button' action widgets</p> <h2>SYNOPSIS</h2>
<pre><code>button pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-activebackground	-font	-relief</b>
<b>-activeforeground	-foreground	-repeatdelay</b>
<b>-anchor	-highlightbackground	-repeatinterval</b>
<b>-background	-highlightcolor	-takefocus</b>
<b>-bitmap	-highlightthickness	-text</b>
<b>-borderwidth	-image	-textvariable</b>
<b>-compound	-justify	-underline</b>
<b>-cursor	-padx	-wraplength</b>
<b>-disabledforeground	-pady</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-command</b>
Database Name:	<b>command</b>
Database Class:	<b>Command</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to associate with the button. This command is typically invoked when mouse button 1 is released over the button window.</dd>
</dl>

<pre>Command-Line Name:	<b>-default</b>
Database Name:	<b>default</b>
Database Class:	<b>Default</b></pre>
<dl> 
 
<dd>Specifies one of three states for the default ring: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In active state, the button is drawn with the platform specific appearance for a default button. In normal state, the button is drawn with the platform specific appearance for a non-default button, leaving enough space to draw the default button appearance. The normal and active states will result in buttons of the same size. In disabled state, the button is drawn with the non-default button appearance without leaving space for the default appearance. The disabled state may result in a smaller button than the active state.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies a desired height for the button. If an image or bitmap is being displayed in the button then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in lines of text. If this option is not specified, the button's desired height is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl>

<pre>Command-Line Name:	<b>-overrelief</b>
Database Name:	<b>overRelief</b>
Database Class:	<b>OverRelief</b></pre>
<dl> 
 
<dd>Specifies an alternative relief for the button, to be used when the mouse cursor is over the widget. This option can be used to make toolbar buttons, by configuring <b>-relief flat -overrelief</b> <b>raised</b>. If the value of this option is the empty string, then no alternative relief is used when the mouse cursor is over the button. The empty string is the default value.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Specifies one of three states for the button: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In normal state the button is displayed using the <b>-foreground</b> and <b>-background</b> options. The active state is typically used when the pointer is over the button. In active state the button is displayed using the <b>-activeforeground</b> and <b>-activebackground</b> options. Disabled state means that the button should be insensitive: the default bindings will refuse to activate the widget and will ignore mouse button presses. In this state the <b>-disabledforeground</b> and <b>-background</b> options determine how the button is displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies a desired width for the button. If an image or bitmap is being displayed in the button then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>). For a text button (no image or with <b>-compound none</b>) then the width specifies how much space in characters to allocate for the text label. If the width is negative then this specifies a minimum width. If this option is not specified, the button's desired width is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>button</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a button widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the button such as its colors, font, text, and initial relief. The <b>button</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist.</p>
<p>A button is a widget that displays a textual string, bitmap or image. If text is displayed, it must all be in a single font, but it can occupy multiple lines on the screen (if it contains newlines or if wrapping occurs because of the <b>-wraplength</b> option) and one of the characters may optionally be underlined using the <b>-underline</b> option. It can display itself in either of three different ways, according to the <b>-state</b> option; it can be made to appear raised, sunken, or flat; and it can be made to flash. When a user invokes the button (by pressing mouse button 1 with the cursor over the button), then the Tcl command specified in the <b>-command</b> option is invoked.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>button</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg ...</i>?</pre><p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for button widgets:</p><dl> 
<dt><i>pathName </i><b>cget</b><i> option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>button</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>button</b> command.</dd> 
<dt><i>pathName </i><b>flash</b></dt> 
<dd>Flash the button. This is accomplished by redisplaying the button several times, alternating between the configured activebackground and background colors. At the end of the flash the button is left in the same normal/active state as when the command was invoked. This command is ignored if the button's state is <b>disabled</b>.</dd> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Invoke the Tcl command associated with the button, if there is one. The return value is the return value from the Tcl command, or an empty string if there is no command associated with the button. This command is ignored if the button's state is <b>disabled</b>.</dd>
</dl> <h2>DEFAULT BINDINGS</h2>
<p>Tk automatically creates class bindings for buttons that give them default behavior:</p>
<dl> 
<dt>[1]</dt> 
<dd>A button activates whenever the mouse passes over it and deactivates whenever the mouse leaves the button. Under Windows, this binding is only active when mouse button 1 has been pressed over the button.</dd> 
<dt>[2]</dt> 
<dd>A button's relief is changed to sunken whenever mouse button 1 is pressed over the button, and the relief is restored to its original value when button 1 is later released.</dd> 
<dt>[3]</dt> 
<dd>If mouse button 1 is pressed over a button and later released over the button, the button is invoked. However, if the mouse is not over the button when button 1 is released, then no invocation occurs.</dd> 
<dt>[4]</dt> 
<dd>When a button has the input focus, the space key causes the button to be invoked.</dd>
</dl>
<p>If the button's state is <b>disabled</b> then none of the above actions occur: the button is completely non-responsive.</p>
<p>The behavior of buttons can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> <h2>PLATFORM NOTES</h2>
<p>On Aqua/macOS, some configuration options are ignored for the purpose of drawing of the widget because they would otherwise conflict with platform guidelines. The <b>configure</b> and <b>cget</b> subcommands can still manipulate the values, but do not cause any variation to the look of the widget. The options affected notably include <b>-background</b> and <b>-relief</b>.</p> <h2>EXAMPLES</h2>
<p>This is the classic Tk “Hello, World!” demonstration:</p>
 <pre><b>button</b> .b -text &quot;Hello, World!&quot; -command exit
pack .b</pre> <p>This example demonstrates how to handle button accelerators:</p>
 <pre><b>button</b> .b1 -text Hello -underline 0
<b>button</b> .b2 -text World -underline 0
bind . &lt;Key-h&gt; {.b1 flash; .b1 invoke}
bind . &lt;Key-w&gt; {.b2 flash; .b2 invoke}
pack .b1 .b2</pre> <h2>SEE ALSO</h2>
<p>ttk::button(3tk)</p> <h2>KEYWORDS</h2>
<p>button, widget</p>
