---
title: "focus(3)"
name: "focus"
section: "3"
letter: "f"
url: "/docs/linux/man/3-focus/"
description: "focus – Manage the input focus"
---

<p>focus – Manage the input focus</p> <h2>SYNOPSIS</h2>
<pre><code>focus
focus window
focus option ?arg arg ...?
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>focus</b> command is used to manage the Tk input focus. At any given time, one window on each display is designated as the <i>focus window</i>; any key press or key release events for the display are sent to that window. It is normally up to the window manager to redirect the focus among the top-level windows of a display. For example, some window managers automatically set the input focus to a top-level window whenever the mouse enters it; others redirect the input focus only when the user clicks on a window. Usually the window manager will set the focus only to top-level windows, leaving it up to the application to redirect the focus among the children of the top-level.</p>
<p>Tk remembers one focus window for each top-level (the most recent descendant of that top-level to receive the focus); when the window manager gives the focus to a top-level, Tk automatically redirects it to the remembered window. Within a top-level Tk uses an <i>explicit</i> focus model by default. Moving the mouse within a top-level does not normally change the focus; the focus changes only when a widget decides explicitly to claim the focus (e.g., because of a button click), or when the user types a key such as Tab that moves the focus.</p>
<p>The Tcl procedure <b>tk_focusFollowsMouse</b> may be invoked to create an <i>implicit</i> focus model: it reconfigures Tk so that the focus is set to a window whenever the mouse enters it. The Tcl procedures <b>tk_focusNext</b> and <b>tk_focusPrev</b> implement a focus order among the windows of a top-level; they are used in the default bindings for Tab and Shift-Tab, among other things.</p>
<p>The <b>focus</b> command can take any of the following forms:</p>
<dl> 
<dt><b>focus</b></dt> 
<dd>Returns the path name of the focus window on the display containing the application's main window, or an empty string if no window in this application has the focus on that display. Note: it is better to specify the display explicitly using <b>-displayof</b> (see below) so that the code will work in applications using multiple displays.</dd> 
<dt><b>focus </b><i>window</i></dt> 
<dd>If the application currently has the input focus on <i>window</i>'s display, this command resets the input focus for <i>window</i>'s display to <i>window</i> and returns an empty string. If the application does not currently have the input focus on <i>window</i>'s display, <i>window</i> will be remembered as the focus for its top-level; the next time the focus arrives at the top-level, Tk will redirect it to <i>window</i>. If <i>window</i> is an empty string then the command does nothing.</dd> 
<dt><b>focus -displayof</b> <i>window</i></dt> 
<dd>Returns the name of the focus window on the display containing <i>window</i>. If the focus window for <i>window</i>'s display is not in this application, the return value is an empty string.</dd> 
<dt><b>focus -force </b><i>window</i></dt> 
<dd>Sets the focus of <i>window</i>'s display to <i>window</i>, even if the application does not currently have the input focus for the display. This command should be used sparingly, if at all. In normal usage, an application should not claim the focus for itself; instead, it should wait for the window manager to give it the focus. If <i>window</i> is an empty string then the command does nothing.</dd> 
<dt><b>focus -lastfor</b> <i>window</i></dt> 
<dd>Returns the name of the most recent window to have the input focus among all the windows in the same top-level as <i>window</i>. If no window in that top-level has ever had the input focus, or if the most recent focus window has been deleted, then the name of the top-level is returned. The return value is the window that will receive the input focus the next time the window manager gives the focus to the top-level.</dd>
</dl> <h2>QUIRKS</h2>
<p>When an internal window receives the input focus, Tk does not actually set the X focus to that window; as far as X is concerned, the focus will stay on the top-level window containing the window with the focus. However, Tk generates FocusIn and FocusOut events just as if the X focus were on the internal window. This approach gets around a number of problems that would occur if the X focus were actually moved; the fact that the X focus is on the top-level is invisible unless you use C code to query the X server directly.</p> <h2>EXAMPLE</h2>
<p>To make a window that only participates in the focus traversal ring when a variable is set, add the following bindings to the widgets <i>before</i> and <i>after</i> it in that focus ring:</p> <pre>button .before -text &quot;Before&quot;
button .middle -text &quot;Middle&quot;
button .after  -text &quot;After&quot;
checkbutton .flag -variable traverseToMiddle -takefocus 0
pack .flag -side left
pack .before .middle .after
bind .before &lt;Tab&gt; {
   if {!$traverseToMiddle} {
      <b>focus</b> .after
      break
   }
}
bind .after &lt;Shift-Tab&gt; {
   if {!$traverseToMiddle} {
      <b>focus</b> .before
      break
   }
}
<b>focus</b> .before</pre> <h2>KEYWORDS</h2>
<p>events, focus, keyboard, top-level, window manager</p>
