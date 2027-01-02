---
title: "tickit(7)"
name: "tickit"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit/"
description: "tickit – Terminal Interface Construction KIT"
---

<p>tickit – Terminal Interface Construction KIT</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct Tickit;</code></pre><h2>DESCRIPTION</h2>
<p><i>tickit</i> is a library for building full-screen interactive programs that use a terminal interface. A program using this library would start by creating a toplevel <b>Tickit</b> instance, from which one or more divisions of the terminal area, called &quot;windows&quot; are created. These form a heirarchial tree that subdivides the content area into independent regions that can be managed by different parts of the program structure. Each window can react to input events such as keyboard or mouse interaction.</p>
<p>As well as creating the initial root window, the toplevel <b>Tickit</b> instance also performs a few other jobs for the containing program. It can act as a containing event loop for the program, performing IO multiplexing tasks both for <i>tickit</i>'s own needs and the needs of the program as a whole.</p> <h2>FUNCTIONS</h2>
<p>A new toplevel instance is created by using <b>tickit_build</b>(3), <b>tickit_new_stdio</b>(3) or <b>tickit_new_stdtty</b>(3). A toplevel instance stores a reference count to make it easier for applications to manage its lifetime. A new toplevel instance starts with a count of one, and it can be adjusted using <b>tickit_ref</b>(3) and <b>tickit_unref</b>(3). When the count reaches zero the instance is destroyed.</p>
<p>The toplevel instance manages a tree of <b>TickitWindow</b> instances. The root of this tree is obtained by <b>tickit_get_rootwin</b>(3) and thereafter can be divided further by other functions on the window, described more in <b>tickit_window</b>(7).</p>
<p>The <b>TickitTerm</b> instance behind the toplevel instance can be obtained by <b>tickit_get_term</b>(3), and is described more in <b>tickit_term</b>(7).</p>
<p>Event handling callback functions can be installed to be called at a later time, by using <b>tickit_watch_io</b>(3), <b>tickit_watch_timer_after_msec</b>(3), <b>tickit_watch_timer_after_tv</b>(3), <b>tickit_watch_later</b>(3), <b>tickit_watch_signal</b>(3) or <b>tickit_watch_process</b>(3). The main IO event loop is controlled using <b>tickit_run</b>(3) and <b>tickit_stop</b>(3).</p>
<p>The compile-time and run-time version of the library can be inspected using the macros and functions described in <b>tickit_version</b>(7).</p> <h2>TYPICAL STRUCTURE</h2>
<p>A typical program using this library would start by creating the toplevel instance, by calling <b>tickit_new_stdtty</b>(3), then obtain its root window on it by calling <b>tickit_get_rootwin</b>(3). This root window can then be sub-divided into regions of interest by calling <b>tickit_window_new</b>(3) to build a tree of windows. Window can then have some event handlers attached by calling <b>tickit_window_bind_event</b>(3) - each window will need to handle the <b>TICKIT_WINDOW_ON_EXPOSE</b> event, but might also wish to handle other kinds like geometry change for dynamic resizing, or keyboard or mouse to react to user input. Finally, once the initial window tree is created, the program would enter the main event loop by invoking <b>tickit_run</b>(3).</p> <h2>COMMON TYPES</h2>
<p>The <i>flags</i> argument to the various <b>tickit_..._bind_event</b>() functions should be zero, or a bitmask of the following constants.</p>

<pre><b>typedef enum {</b>
<b>  TICKIT_BIND_FIRST</b>,
<b>  TICKIT_BIND_UNBIND</b>,
<b>  TICKIT_BIND_DESTROY</b>,
<b>  TICKIT_BIND_ONESHOT</b>,
<b>} </b><i>TickitBindFlags</i><b>;</b>
</pre>

<p><b>TICKIT_BIND_FIRST</b> indicates that this handler should be inserted at the start of the list, rather than the default position at the end.</p>
<p><b>TICKIT_BIND_UNBIND</b> indicates that this handler should also be invoked at the time it is unbound, either due to a specific call to the <b>tickit_..._unbind_event</b>() function, or because the bound object is being destroyed.</p>
<p><b>TICKIT_BIND_DESTROY</b> indicates that this handler should also be invoked at the time that the bound object is being destroyed.</p>
<p><b>TICKIT_BIND_ONESHOT</b> indicates that the handler should be invoke at-most once, and unbound the first time it is invoked. When invoked it will receive both the <b>TICKIT_EV_FIRE</b> and <b>TICKIT_EV_UNBIND</b> flags at once.</p>
<p>Some API functions take or return the following enum type, to represent a tri-state extended boolean concept of true, false, or some third condition typically indicating a &quot;don't care&quot; or &quot;unknown&quot; state; the exact semantics will vary between specific uses and should be documented specifically.</p>

<pre><b>typedef enum {</b>
<b>  TICKIT_YES</b> = 1,
<b>  TICKIT_NO</b> = 0,
<b>  TICKIT_MAYBE</b> = -1<b>,</b>
<b>} </b><i>TickitMaybeBool</i><b>;</b>
</pre>
<p>The various <b>tickit_*ctl_type</b>() and <b>tickit_pen_attrtype</b>(3) functions return the following enum type, to indicate what type of value each individual control or attribute takes.</p>

<pre><b>typedef enum {</b>
<b>  TICKIT_TYPE_NONE</b>,
<b>  TICKIT_TYPE_BOOL</b>,
<b>  TICKIT_TYPE_INT</b>,
<b>  TICKIT_TYPE_COLOUR</b>,
<b>} </b><i>TickitType</i><b>;</b>
</pre> <h2>COMMON EVENTS</h2>
<p>Every object instance that supports events supports the following type of event, in addition to the specific ones listed for that kind of object:</p>
<dl> 
<dt><b>TICKIT_..._ON_DESTROY</b></dt> 
<dd>Invoked when the object instance is being destroyed. This will be the last time the application can use the stored <i>data</i> argument; it may perform any resource reclaiming operations that are required at this time.</dd>
</dl> <h2>EVENT FLAGS</h2>
<p>When an event handler function is invoked, it is passed a bitmask of flags to indicate the reason for its invocation.</p>

<pre><b>typedef enum {</b>
<b>  TICKIT_EV_FIRE</b>,
<b>  TICKIT_EV_UNBIND</b>,
<b>  TICKIT_EV_DESTROY</b>,
<b>} </b><i>TickitEventFlags</i><b>;</b>
</pre>
<dl> 
<dt><b>TICKIT_EV_FIRE</b></dt> 
<dd>This handler is being invoked because its associated event has occurred. The <i>info</i> pointer will point to a structure containing the relevant information.</dd> 
<dt><b>TICKIT_EV_UNBIND</b></dt> 
<dd>This handler is being invoked because it is being removed from the object. This will only be observed if it was bound with the <b>TICKIT_BIND_UNBIND</b> flag. The <i>info</i> pointer will be <b>NULL</b>.</dd> 
<dt><b>TICKIT_EV_DESTROY</b></dt> 
<dd>This handler is being invoked because the object instance itself is being destroyed. This will be observed if it was bound with the <b>TICKIT_BIND_DESTROY</b> flag, or because it is bound to the <b>TICKIT_..._ON_DESTROY</b> event. The <i>info</i> pointer will be <b>NULL</b>.</dd>
<dd>Any event handlers for this event will be invoked in reverse order; the newest is run first and the oldest last.</dd></dl> <h2>CONTROLS</h2>
<p>A toplevel instance has a number of runtime-configuration control options that affect its behaviour. These can be set using <b>tickit_setctl_int</b>(3), and queried using <b>tickit_getctl_int</b>(3). The individual controls have human-readable string names that can be obtained by <b>tickit_ctl_name</b>(3) and searched by name using <b>tickit_ctl_lookup</b>(3). The type of a control option can be queried using <b>tickit_ctl_type</b>(3).</p>
<p>The options are given in an enumeration called <b>TickitCtl</b>. The following control values are recognised: <br/>
</p>
<dl> 
<dt><b>TICKIT_CTL_USE_ALTSCREEN (bool)</b></dt> 
<dd>The value is a boolean indicating whether the instance will activate the terminal alternate screen buffer mode when started.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tickit_window</b>(7), <b>tickit_term</b>(7), <b>tickit_pen</b>(7), <b>tickit_rect</b>(7), <b>tickit_rectset</b>(7), <b>tickit_renderbuffer</b>(7), <b>tickit_string</b>(7), <b>tickit_utf8_count</b>(3), <b>tickit_version</b>(7)</p>
