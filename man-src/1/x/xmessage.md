---

title: "xmessage(1)"
name: "xmessage"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmessage/"
description: "xmessage – display a message or query in a window (X-based /bin/echo)"
---

<p>xmessage – display a message or query in a window (X-based /bin/echo)</p> <h2>SYNOPSIS</h2>
<pre><code>xmessage [ -buttons
    label1[:value1],label2[:value2], ... ] [
    options ] -file filename
  
  xmessage [ -buttons
    label1[:value1],label2[:value2], ... ] [
    options ] message ...
  
  xmessage [ -help | -version ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xmessage</i> program displays a window containing a message from the command line, a file, or standard input. Along the lower edge of the message is row of buttons; clicking the left mouse button on any of these buttons will cause <i>xmessage</i> to exit. Which button was pressed is returned in the exit status and, optionally, by writing the label of the button to standard output.</p>
<p>The program is typically used by shell scripts to display information to the user or to ask the user to make a choice.</p>
<p>Unless a size is specified, <i>xmessage</i> sizes itself to fit the message, up to a maximum size. If the message is too big for the window, <i>xmessage</i> will display scroll bars.</p> <h2>OPTIONS</h2>
<p>These are the command line options that <i>xmessage</i> understands, in addition to the standard ones listed in <b><a href="/docs/linux/man/7-x/">X</a></b>(7).</p>
<dl> 
<dt><b>-buttons <i>button,button,...</i></b></dt> 
<dd>This option will cause <i>xmessage</i> to create one button for each comma-separated <i>button</i> argument. The corresponding resource is <b>buttons</b>. Each <i>button</i> consists of a label optionally followed by a colon and an exit value. The label is the name of the Command button widget created and will be the default text displayed to the user. Since this is the name of the widget it may be used to change any of the resources associated with that button. The exit value will be returned by <i>xmessage</i> if that button is selected. The default exit value is 100 plus the button number. Buttons are numbered from the left starting with one. The default string if no <b>-buttons</b> option is given is <b>okay:0</b>.</dd> 
<dt><b>-default <i>label</i></b></dt> 
<dd>Defines the button with a matching <i>label</i> to be the default. If not specified there is no default. The corresponding resource is <b>defaultButton</b>. Pressing Return anywhere in the <i>xmessage</i> window will activate the default button. The default button has a wider border than the others.</dd> 
<dt><b>-file <i>filename</i></b></dt> 
<dd>File to display. The corresponding resource is <b>file</b>. A <i>filename</i> of `<b>-</b>' reads from standard input. If this option is not supplied, <i>xmessage</i> will display all non-option arguments in the style of <i>echo</i>. Either <b>-file</b> or a message on the command line should be provided, but not both.</dd> 
<dt><b>-print</b></dt> 
<dd>This will cause the program to write the label of the button pressed to standard output. Equivalent to setting the <b>printValue</b> resource to TRUE. This is one way to get feedback as to which button was pressed.</dd> 
<dt><b>-center</b></dt> 
<dd>Pop up the window at the center of the screen. Equivalent to setting the <b>center</b> resource to TRUE.</dd> 
<dt><b>-nearmouse</b></dt> 
<dd>Pop up the window near the mouse cursor. Equivalent to setting the <b>nearMouse</b> resource to TRUE.</dd> 
<dt><b>-timeout <i>secs</i></b></dt> 
<dd>Exit with status 0 after <i>secs</i> seconds if the user has not clicked on a button yet. The corresponding resource is <b>timeout</b>.</dd> 
<dt><b>-help</b></dt> 
<dd>Print a usage message and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version info and exit.</dd>
</dl> <h2>WIDGET HIERARCHY</h2>
<p>Knowing the name and position in the hierarchy of each widget is useful when specifying resources for them. In the following chart, the class and name of each widget is given.</p>

<pre>Xmessage (xmessage)
	Form form
		Text message
		Command (label1)
		Command (label2)
		.
		.
		.</pre> <h2>RESOURCES</h2>
<p>The program has a few top-level application resources that allow customizations that are specific to <i>xmessage</i>.</p>
<dl> 
<dt><b>file</b></dt> 
<dd>A String specifying the file to display.</dd> 
<dt><b>buttons</b></dt> 
<dd>A String specifying the buttons to display. See the <b>-buttons</b> command-line option.</dd> 
<dt><b>defaultButton</b></dt> 
<dd>A String specifying a default button by label.</dd> 
<dt><b>printValue</b></dt> 
<dd>A Boolean value specifying whether the label of the button pressed to exit the program is written to standard output. The default is FALSE.</dd> 
<dt><b>center</b></dt> 
<dd>A Boolean value specifying whether to pop up the window at the center of the screen. The default is FALSE.</dd> 
<dt><b>nearMouse</b></dt> 
<dd>A Boolean value specifying whether to pop up the window near the mouse cursor. The default is FALSE.</dd> 
<dt><b>timeout</b></dt> 
<dd>The number of seconds after which to exit with status 0. The default is 0, which means never time out.</dd> 
<dt><b>maxHeight (<b>class</b><b> Maximum)</b></b></dt> 
<dd>The maximum height of the text part of the window in pixels, used if no size was specified in the geometry. The default is 0, which means use 70% of the height of the screen.</dd> 
<dt><b>maxWidth (<b>class</b><b> Maximum)</b></b></dt> 
<dd>The maximum width of the text part of the window in pixels, used if no size was specified in the geometry. The default is 0, which means use 70% of the width of the screen.</dd>
</dl> <h2>ACTIONS</h2>
<dl> 
<dt><b>exit(<i>value</i>)</b></dt> 
<dd>exit immediately with an exit status of <i>value</i> (default 0). This action can be used with translations to provide alternate ways of exiting <i>xmessage</i>.</dd> 
<dt><b>default-exit()</b></dt> 
<dd>exit immediately with the exit status specified by the default button. If there is no default button, this action has no effect.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>If it detects an error, <i>xmessage</i> returns 1, so this value should not be used with a button.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-x/">X</a></i>(7), <i><a href="/docs/linux/man/1-echo/">echo</a></i>(1), <i><a href="/docs/linux/man/1-cat/">cat</a></i>(1)</p> <h2>AUTHORS</h2>
<p>Chris Peterson, MIT Project Athena <br/> Stephen Gildea, X Consortium</p>
