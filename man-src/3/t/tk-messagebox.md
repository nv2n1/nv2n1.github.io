---
title: "Tk::messageBox(3)"
name: "tk-messagebox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-messagebox/"
description: "Tk::messageBox – pop up a message window and wait for user response."
---

<p>Tk::messageBox – pop up a message window and wait for user response.</p> <h2>SYNOPSIS</h2>
<pre><code>$response = $widget-&gt;messageBox(-option =&gt; value, ... );</code></pre><h2>DESCRIPTION</h2>
<p>This method uses Tk::Dialog to quickly create several common dialog boxes. A dialog widget consists of a message, an icon and a set of buttons (see the <i>-type</i> option). After the message window is popped up, <b>messageBox</b> waits for the user to select one of the buttons and return the button text (note that it's best to check the returned value in a case insensitive manner). NOTE: unlike <b>Tk::Dialog</b> which creates its widget once and can be used many times, the <b>messageBox</b> window is created every time it's used.</p>
<p>The following option/value pairs are supported:</p>
<dl> 
<dt><b>-default</b></dt> 
<dd>The case-sensitive symbolic name of the default button for this message window ('Ok', 'Cancel' and so on). See <b>-type</b> for a list of the symbolic names. If the message box has just one button it will automatically be made the default, otherwise if this option is not specified, there won't be any default button.</dd> 
<dt><b>-icon</b></dt> 
<dd>Specifies an icon to display. On X11 any of the builtin Tk bitmaps can specified. On Windows only <b>error</b>, <b>info</b>, <b>question</b> or <b>warning</b> are supported.</dd> 
<dt><b>-message</b></dt> 
<dd>Specifies the message to display.</dd> 
<dt><b>-title</b></dt> 
<dd>Specifies a string to display as the title.</dd> 
<dt><b>-type</b></dt> 
<dd>Specifies a predefined set of buttons to be displayed. The following values are possible: 'AbortRetryIgnore', 'Ok', 'OkCancel', 'RetryCancel', 'YesNo' or 'YesNoCancel'.</dd>
</dl> <h2>EXAMPLE</h2>
<p><i>$response</i><i></i> = <i></i><i>$mw</i><i></i>-&gt;<b>messageBox</b>(-icon =&gt; 'question', -message =&gt; 'Hello World!', -title =&gt; 'My title', -type =&gt; 'AbortRetryIgnore', -default =&gt; 'Retry');</p> <h2>AUTHOR</h2>
<p>Stephen.O.Lidie@Lehigh.EDU. 98/05/25</p>
