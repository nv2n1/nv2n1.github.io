---
title: "tk_messageBox(3)"
name: "tk_messagebox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_messagebox/"
description: "tk_messageBox – pops up a message window and waits for user response."
---

<p>tk_messageBox – pops up a message window and waits for user response.</p> <h2>SYNOPSIS</h2>
<p>tk_messageBox ?option value ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This procedure creates and displays a message window with an application-specified message, an icon and a set of buttons. Each of the buttons in the message window is identified by a unique symbolic name (see the <b>-type</b> options). After the message window is popped up, <b>tk_messageBox</b> waits for the user to select one of the buttons. Then it returns the symbolic name of the selected button.</p>
<p>The following option-value pairs are supported:</p>
<dl> 
<dt><b>-command</b> <i>string</i></dt> 
<dd>Specifies the prefix of a Tcl command to invoke when the user closes the dialog. The actual command consists of <i>string</i> followed by a space and the name of the button clicked by the user to close the dialog. This is only available on macOS.</dd> 
<dt><b>-default</b> <i>name</i></dt> 
<dd><i>Name</i> gives the symbolic name of the default button for this message window ( “ok”, “cancel”, and so on). See <b>-type</b> for a list of the symbolic names. If this option is not specified, the first button in the dialog will be made the default.</dd> 
<dt><b>-detail</b> <i>string</i></dt> 
<dd>Specifies an auxiliary message to the main message given by the <b>-message</b> option. The message detail will be presented beneath the main message and, where supported by the OS, in a less emphasized font than the main message.</dd> 
<dt><b>-icon</b> <i>iconImage</i></dt> 
<dd>Specifies an icon to display. <i>IconImage</i> must be one of the following: <b>error</b>, <b>info</b>, <b>question</b> or <b>warning</b>. If this option is not specified, then the info icon will be displayed.</dd> 
<dt><b>-message</b> <i>string</i></dt> 
<dd>Specifies the message to display in this message box. The default value is an empty string.</dd> 
<dt><b>-parent</b> <i>window</i></dt> 
<dd>Makes <i>window</i> the logical parent of the message box. The message box is displayed on top of its parent window.</dd> 
<dt><b>-title</b> <i>titleString</i></dt> 
<dd>Specifies a string to display as the title of the message box. The default value is an empty string.</dd> 
<dt><b>-type</b> <i>predefinedType</i></dt> 
<dd>Arranges for a predefined set of buttons to be displayed. The following values are possible for <i>predefinedType</i>:</dd>
</dl> <dl> 
<dt><b>abortretryignore</b></dt> 
<dd>Displays three buttons whose symbolic names are <b>abort</b>, <b>retry</b> and <b>ignore</b>.</dd> 
<dt><b>ok</b></dt> 
<dd>Displays one button whose symbolic name is <b>ok</b>. This is the default.</dd> 
<dt><b>okcancel</b></dt> 
<dd>Displays two buttons whose symbolic names are <b>ok</b> and <b>cancel</b>.</dd> 
<dt><b>retrycancel</b></dt> 
<dd>Displays two buttons whose symbolic names are <b>retry</b> and <b>cancel</b>.</dd> 
<dt><b>yesno</b></dt> 
<dd>Displays two buttons whose symbolic names are <b>yes</b> and <b>no</b>.</dd> 
<dt><b>yesnocancel</b></dt> 
<dd>Displays three buttons whose symbolic names are <b>yes</b>, <b>no</b> and <b>cancel</b>.</dd>
</dl> <h2>EXAMPLE</h2> <pre>set answer [<b>tk_messageBox</b> -message &quot;Really quit?&quot; \
        -icon question -type yesno \
        -detail &quot;Select \&quot;Yes\&quot; to make the application exit&quot;]
switch -- $answer {
    yes exit
    no {<b>tk_messageBox</b> -message &quot;I know you like this application!&quot; \
            -type ok}
}</pre> <h2>KEYWORDS</h2>
<p>message box</p>
