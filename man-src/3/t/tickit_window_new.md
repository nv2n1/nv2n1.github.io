---
title: "tickit_window_new(3)"
name: "tickit_window_new"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_window_new/"
description: "tickit_window_new – create a new sub-window"
---

<p>tickit_window_new – create a new sub-window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitWindow *tickit_window_new(TickitWindow *parent, TickitRect rect,
         TickitWindowFlags flags);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_window_new</b>() creates a new sub-window as a child of the given parent, using the given rectangle as its initial geometry relative to its parent. The <i>flags</i> argument is a bitmask of flags influencing the initial behaviour of the child window. <br/>
</p>
<dl> 
<dt><b>TICKIT_WINDOW_HIDDEN</b></dt> 
<dd>The new child window will be created in the hidden state initially. No pending expose event will occur because of it. It can later be shown by calling <b>tickit_window_show</b>(3).</dd> 
<dt><b>TICKIT_WINDOW_LOWEST</b></dt> 
<dd>Normally the most recently-added child window is ordered at the top of the list in its parent, making it appear front-most in the display. This flag causes it to be added at the bottom of the list, appearing lowest-most instead.</dd> 
<dt><b>TICKIT_WINDOW_ROOT_PARENT</b></dt> 
<dd>The new child window will have the root window of the window tree as its parent, instead of the given window. The position will be automatically adjusted so that the new window still appears at the given geometry position relative to the window passed as the <i>parent</i> argument.</dd> 
<dt><b>TICKIT_WINDOW_STEAL_INPUT</b></dt> 
<dd>The new child window will initially be set to steal input events; see <b>tickit_window_set_steal_input</b>(3).</dd>
<dd>This flag is not useful when combined with <b>TICKIT_WINDOW_LOWEST</b>, as the input-stealing behaviour only applies while the window is front-most within its parent.</dd></dl>
<dl> 
<dt><b>TICKIT_WINDOW_POPUP</b></dt> 
<dd>A convenient shortcut to specifying both <b>TICKIT_WINDOW_ROOT_PARENT</b> and <b>TICKIT_WINDOW_STEAL_INPUT</b> flags. This is useful for implementing popup dialog windows, menus, and other such UI behaviours.</dd>
</dl>
<p>The reference count of a newly-constructed window instance will be one. This can be incremented or decremented using <b>tickit_window_ref</b>(3) and <b>tickit_window_unref</b>(3). When its reference count reaches zero it is destroyed.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_window_new</b>() returns a pointer to the new instance.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window_new_root</b>(3), <b>tickit_window_bind_event</b>(3), <b>tickit_window_expose</b>(3), <b>tickit_window_close</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>
