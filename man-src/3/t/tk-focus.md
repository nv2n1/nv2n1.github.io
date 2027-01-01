---
title: "Tk::focus(3)"
name: "tk-focus"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-focus/"
description: "Tk::focus – Manage the input focus"
---

<p>Tk::focus – Manage the input focus</p> <h2>SYNOPSIS</h2>
<p>$widget-&gt;focus</p><p>$widget-&gt;focusOption</p><p>$widget-&gt;focusNext</p><p>$widget-&gt;focusPrev</p><p>$widget-&gt;focusFollowsMouse</p><h2>DESCRIPTION</h2>
<p>The <b>focus</b> methods are used to manage the Tk input focus. At any given time, one window on each display is designated as the <i>focus window</i>; any key press or key release events for the display are sent to that window. It is normally up to the window manager to redirect the focus among the top-level windows of a display. For example, some window managers automatically set the input focus to a top-level window whenever the mouse enters it; others redirect the input focus only when the user clicks on a window. Usually the window manager will set the focus only to top-level windows, leaving it up to the application to redirect the focus among the children of the top-level.</p>
<p>Tk remembers one focus window for each top-level (the most recent descendant of that top-level to receive the focus); when the window manager gives the focus to a top-level, Tk automatically redirects it to the remembered window. Within a top-level Tk uses an <i>explicit</i> focus model by default. Moving the mouse within a top-level does not normally change the focus; the focus changes only when a widget decides explicitly to claim the focus (e.g., because of a button click), or when the user types a key such as Tab that moves the focus.</p>
<p>The method <b>focusFollowsMouse</b> may be invoked to create an <i>implicit</i> focus model: it reconfigures Tk so that the focus is set to a window whenever the mouse enters it. The methods <b>focusNext</b> and <b>focusPrev</b> implement a focus order among the windows of a top-level; they are used in the default bindings for Tab and Shift-Tab, among other things.</p>
<p>The <b>focus</b> methods can take any of the following forms:</p>
<dl> 
<dt><i>$widget</i><i></i>-&gt;<b>focusCurrent</b></dt> 
<dd>Returns the focus window on the display containing the <i>$widget</i><i></i>, or an empty string if no window in this application has the focus on that display.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>focus</b></dt> 
<dd>If the application currently has the input focus on <i>$widget</i><i></i>'s display, this command resets the input focus for <i></i><i>$widget</i><i></i>'s display to <i></i><i>$widget</i><i></i> and returns an empty string. If the application doesn't currently have the input focus on <i></i><i>$widget</i><i></i>'s display, <i></i><i>$widget</i><i></i> will be remembered as the focus for its top-level; the next time the focus arrives at the top-level, Tk will redirect it to <i></i><i>$widget</i><i></i>.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>focusForce</b></dt> 
<dd>Sets the focus of <i>$widget</i><i></i>'s display to <i></i><i>$widget</i><i></i>, even if the application doesn't currently have the input focus for the display. This command should be used sparingly, if at all. In normal usage, an application should not claim the focus for itself; instead, it should wait for the window manager to give it the focus.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>focusLastfor</b></dt> 
<dd>Returns the name of the most recent window to have the input focus among all the windows in the same top-level as <i>$widget</i><i></i>. If no window in that top-level has ever had the input focus, or if the most recent focus window has been deleted, then the top-level is returned. The return value is the window that will receive the input focus the next time the window manager gives the focus to the top-level.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>focusNext</b></dt> 
 
<dt><i>$widget</i><i></i>-&gt;<b>focusPrev</b></dt> 
<dd><b>focusNext</b> is a utility method used for keyboard traversal, but can be useful in other contexts. It sets the focus to the ``next'' window after <i>$widget</i><i></i> in focus order. The focus order is determined by the stacking order of windows and the structure of the window hierarchy. Among siblings, the focus order is the same as the stacking order, with the lowest window being first. If a window has children, the window is visited first, followed by its children (recursively), followed by its next sibling. Top-level windows other than <i></i><i>$widget</i><i></i> are skipped, so that <b>focusNext</b> never returns a window in a different top-level from <i></i><i>$widget</i><i></i>. <p>After computing the next window, <b>focusNext</b> examines the window's <b>-takefocus</b> option to see whether it should be skipped. If so, <b>focusNext</b> continues on to the next window in the focus order, until it eventually finds a window that will accept the focus or returns back to <i>$widget</i><i></i>.</p> <p><b>focusPrev</b> is similar to <b>focusNext</b> except that it sets the focus to the window just before <i>$widget</i><i></i> in the focus order.</p> </dd> 
<dt><i>$widget</i><i></i>-&gt;<b>focusFollowsMouse</b></dt> 
<dd><b>focusFollowsMouse</b> changes the focus model for the application to an implicit one where the window under the mouse gets the focus. After this procedure is called, whenever the mouse enters a window Tk will automatically give it the input focus. The <b>focus</b> command may be used to move the focus to a window other than the one under the mouse, but as soon as the mouse moves into a new window the focus will jump to that window. Note: at present there is no built-in support for returning the application to an explicit focus model; to do this you'll have to write a script that deletes the bindings created by <b>focusFollowsMouse</b>.</dd>
</dl> <h2>QUIRKS</h2>
<p>When an internal window receives the input focus, Tk doesn't actually set the X focus to that window; as far as X is concerned, the focus will stay on the top-level window containing the window with the focus. However, Tk generates FocusIn and FocusOut events just as if the X focus were on the internal window. This approach gets around a number of problems that would occur if the X focus were actually moved; the fact that the X focus is on the top-level is invisible unless you use C code to query the X server directly.</p> <h2>CAVEATS</h2>
<p>Note that for the <b>Canvas</b> widget, the call to <b>focus</b> has to be fully qualified. This is because there is already a focus method for the <b>Canvas</b> widget, which sets the focus on individual canvas tags.</p>
<p>    <i>$canvas</i><i></i>-&gt;<b>Tk::focus</b></p> <h2>KEYWORDS</h2>
<p>events, focus, keyboard, top-level, window manager</p>
