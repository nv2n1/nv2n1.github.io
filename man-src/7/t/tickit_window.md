---
title: "tickit_window(7)"
name: "tickit_window"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tickit_window/"
description: "TickitWindow – a window for drawing operations and input"
---

<p>TickitWindow – a window for drawing operations and input</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef struct TickitWindow;</code></pre><h2>DESCRIPTION</h2>
<p>A <b>TickitWindow</b> instance represents a rectangular region of the screen. Windows are constructed as sub-divisions of existing windows, ultimately coming from a special &quot;root window&quot; is that represents the entire area of the terminal. Each window allows drawing to its region of the screen by responding to an event that signifies damage to that area that needs to be repainted, and has other events that represent user input.</p>
<p>A window occupies a given size and position within its parent (apart from the root window, which occupies the entire terminal). Conceptually a window can be placed outside of the bounds of its parent, though any drawing output is clipped to the parent (and its parent, hierarchially, all the way to the root). A window may be hidden, at which point none of its output affects the screen, nor will it receive input events.</p>
<p>The child windows of a given parent form an ordered list, the order of which can be modified. Drawing operations on a window only take effect if there are no higher siblings that would obscure it. The stacking order also affects the way that windows receive mouse events, with higher-level window shielding lower ones from receiving an event at a given cell.</p>
<p>Each window tracks whether a single child window has the &quot;input focus&quot;; this is the child window that will be informed of keyboard input events. The innermost window following the focus chain gets the first chance to react to the event, followed by successively outer ones if it remains unhandled.</p>
<p>Newly-exposed areas of windows are tracked by the root window, ready to be rendered by expose events. The root window itself will expose new areas caused by terminal resizes, and the entire root window is entirely exposed initially, to allow the application to run its initial rendering on startup. Each window stores a <b>TickitPen</b> instance that can be used to apply a default style to any rendering operations that take place within it or its children.</p> <h2>FUNCTIONS</h2>
<p>A new top-level <b>TickitWindow</b> instance to represent the entire terminal is created by calling <b>tickit_get_rootwin</b>(3) on the toplevel <b>Tickit</b> instance, further sub-divided into regions using <b>tickit_window_new</b>(3). A window instance stores a reference count to make it easier for applications to manage the lifetime of windows. A new window starts with a count of one, and it can be adjusted using <b>tickit_window_ref</b>(3) and <b>tickit_window_unref</b>(3). When the count reaches zero the instance is destroyed. A window can also be immediately removed from its parent with <b>tickit_window_close</b>(3).</p>
<p>The ancestry of a window can be queried using <b>tickit_window_parent</b>(3) and <b>tickit_window_root</b>(3). The stored child windows can be queried by using <b>tickit_window_children</b>(3) and <b>tickit_window_get_children</b>(3). The backing terminal can be queried with <b>tickit_window_get_term</b>(3).</p>
<p>The stacking order of a window among its siblings can be controlled using <b>tickit_window_raise</b>(3), <b>tickit_window_raise_to_front</b>(3), <b>tickit_window_lower</b>(3) and <b>tickit_window_lower_to_back</b>(3). Its visibility can be controlled using <b>tickit_window_show</b>(3) and <b>tickit_window_hide</b>(3), and queried using <b>tickit_window_is_visible</b>(3).</p>
<p>The position of a window within its parent can be queried using <b>tickit_window_get_geometry</b>(3) and within the terminal as a whole using <b>tickit_window_get_abs_geometry</b>(3). It can be resized using <b>tickit_window_resize</b>(3), moved using <b>tickit_window_reposition</b>(3), or both using <b>tickit_window_set_geometry</b>(3).</p>
<p>A window can be given the input focus using <b>tickit_window_take_focus</b>(3), and can be queried to see if it has the focus using <b>tickit_window_is_focused</b>(3). Windows normally only invoke focus events about themselves, but can be made to invoke events about children windows as well by using <b>tickit_window_set_focus_child_notify</b>(3). When a window has the input focus, the properties of the terminal cursor can be set using <b>tickit_window_set_cursor_position</b>(3), <b>tickit_window_set_cursor_visible</b>(3) and <b>tickit_window_set_cursor_shape</b>(3).</p>
<p>The <b>TickitPen</b> instance associated with each window for drawing purposes can be obtained using <b>tickit_window_get_pen</b>(3), and replaced using <b>tickit_window_set_pen</b>(3). This pen is used during expose events, which can be requested using <b>tickit_window_expose</b>(3). Pending expose events and other activity are performed by calling <b>tickit_window_flush</b>(3) on the root window instance.</p>
<p>While most drawing operations are performed in a deferred manner using expose events, scrolling of the terminal content can be directly requested using <b>tickit_window_scrollrect</b>(3), <b>tickit_window_scroll</b>(3) or <b>tickit_window_scroll_with_children</b>(3).</p> <h2>EVENTS</h2>
<p>A window instance stores a list of event handlers. Each event handler is associated with one event type and stores a function pointer, and an arbitrary pointer containing user data. Event handlers may be installed using <b>tickit_window_bind_event</b>(3) and removed using <b>tickit_window_unbind_event_id</b>(3).</p>
<p>The event types recognised are:</p>
<dl> 
<dt><b>TICKIT_WINDOW_ON_DESTROY</b></dt> 
<dd>The window instance is being destroyed.</dd> 
<dt><b>TICKIT_WINDOW_ON_KEY</b></dt> 
<dd>A key has been pressed on the keyboard while this window has input focus (or is set to steal input). <i>info</i> will point to a structure defined the same as the <b>TICKIT_EV_KEY</b> event described in <b>tickit_term</b>(7).</dd> 
<dt><b>TICKIT_WINDOW_ON_MOUSE</b></dt> 
<dd>A mouse button has been pressed or released, the mouse cursor moved while dragging a button, or the wheel has been scrolled while the cursor is within the bounds of this window (or the window is set to steal input), or certain kinds of mouse dragging behaviour have happened. <p><i>info</i> will point to a structure defined the same as the <b>TICKIT_EV_MOUSE</b> event described in <b>tickit_term</b>(7), except that the position given by the <i>line</i> and <i>col</i> fields will be relative to the window, rather than the terminal as a whole.</p> <p>In addition to the basic mouse events found at the terminal layer, there are a few additional kinds of events that occur during mouse dragging. These give information about mouse drag motions within a window or between different windows.</p> </dd>
</dl> <dl> 
<dt><b>TICKIT_MOUSEEV_DRAG_START</b></dt> 
<dd>A dragging motion has started. This event is delivered just before the <b>TICKIT_MOUSEEV_DRAG</b> event, and gives the original position of the mouse before it started dragging (i.e. the position of the press event).</dd> 
<dt><b>TICKIT_MOUSEEV_DRAG_OUTSIDE</b></dt> 
<dd>A dragging motion that was started within this window has now moved outside it. In this case, the position given by the event will be somewhere outside the bounds of the window it is delivered to. This event is delivered directly to the source window; i.e. the window that handled the <b>TICKIT_MOUSEEV_DRAG_START</b> event.</dd> 
<dt><b>TICKIT_MOUSEEV_DRAG_DROP</b></dt> 
<dd>A dragging motion has stopped by the mouse button being released. This event is delivered normally at the position of the mouse cursor.</dd> 
<dt><b>TICKIT_MOUSEEV_DRAG_STOP</b></dt> 
<dd>A dragging motion has stopped by the mouse button being released. This event is delivered directly to the source window; i.e. the window that handled the <b>TICKIT_MOUSEEV_DRAG_START</b> event. If that is a different window than the one that received the <b>TICKIT_MOUSEEV_DRAG_STOP</b> event then the position may be outside the bounds of the window.</dd>
</dl> <dl> 
<dt><b>TICKIT_WINDOW_ON_GEOMCHANGE</b></dt> 
<dd>At least one of the fields of the window geometry have been changed, meaning it now occupies a different area of the screen. <i>info</i> will point to a structure defined as:  <pre><b>typedef struct {</b>
<b>    TickitRect </b><i>rect</i><b>;</b>
<b>    TickitRect </b><i>oldrect</i><b>;</b>
<b>} </b><i>TickitGeomchangeEventInfo</i><b>;</b>
    </pre> </dd>
<dd><i>rect</i> gives the new geometry of the window relative to its parent, and <i>oldrect</i> gives the previous geometry.</dd></dl>
<dl> 
<dt><b>TICKIT_WINDOW_ON_EXPOSE</b></dt> 
<dd>An area of the window needs to be re-rendered because it has now been freshly exposed; either because of stacking or visibility changes of this or sibling windows, a cascaded expose event on its parent, or due to a call to <b>tickit_window_expose</b>(). <i>info</i> will point to a structure defined as:  <pre><b>typedef struct {</b>
<b>    TickitRect </b><i>rect</i><b>;</b>
<b>    TickitRenderBuffer *</b><i>rb</i><b>;</b>
<b>} </b><i>TickitExposeEventInfo</i><b>;</b>
    </pre> </dd>
<dd><i>rect</i> gives the region of the window that needs to be redrawn. This will always be inside the window's bounds. If multiple pending regions need to be exposed, they are output in non-overlapping segments. The handling function or functions should then use the <b>TickitRenderBuffer</b> instance given by the <i>rb</i> field to draw the required contents of the window to. This instance will already be set up with the appropriate drawing pen, clipping rectangle and hole regions to account for the window hierarchy.</dd></dl>
<dl> 
<dt><b>TICKIT_WINDOW_ON_FOCUS</b></dt> 
<dd>This window has either gained or lost the input focus, or a child of it has an this window is set to also notify on that case by using <b>tickit_window_set_focus_child_notify</b>(). <i>info</i> will point to a structure defined as:  <pre><b>typedef struct {</b>
<b>    TickitFocusEventType </b><i>type</i><b>;</b>
<b>    TickitWindow *</b><i>win</i><b>;</b>
<b>} </b><i>TickitFocusEventInfo</i><b>;</b>
    </pre> </dd>
<dd><i>type</i> takes onw of the values <b>TICKIT_FOCUSEV_IN</b> or <b>TICKIT_FOCUSEV_OUT</b>. <i>win</i> will normally be the window that is invoking the event, except for the case of notifications about child windows, where it will indicate which child has changed focus. When a focus change happens, the window losing focus receives its <b>TICKIT_FOCUSEV_OUT</b> event before the window gaining it receives its <b>TICKIT_FOCUSEV_IN</b>.</dd></dl> <h2>CONTROLS</h2>
<p>A window instance has a number of runtime-configuration control options that affect its behaviour. These can be set using <b>tickit_window_setctl_int</b>(3), and queried using <b>tickit_window_getctl_int</b>(3). The individual controls have human-readable string names that can be obtained by <b>tickit_windowctl_name</b>(3) and searched by name using <b>tickit_windowctl_lookup</b>(3). The type of a control option can be queried using <b>tickit_windowctl_type</b>(3).</p>
<p>The options are given in an enumeration called <b>TickitWindowCtl</b>. The following control values are recognised: <br/>
</p>
<dl> 
<dt><b>TICKIT_WINCTL_CURSORBLINK (bool)</b></dt> 
<dd>The value is a boolean indicating whether the terminal text cursor should blink while this window has the input focus.</dd> 
<dt><b>TICKIT_WINCTL_CURSORSHAPE (int)</b></dt> 
<dd>The value is an integer from the <b>TickitCursorShape</b> enumeration indicating what shape the terminal's text cursor should be while this window has the input focus. Values are:</dd>
</dl> <dl> 
<dt><b>TICKIT_CURSORSHAPE_BLOCK</b></dt> 
<dd>A solid block filling the entire cell.</dd> 
<dt><b>TICKIT_CURSORSHAPE_UNDER</b></dt> 
<dd>An underline below the character.</dd> 
<dt><b>TICKIT_CURSORSHAPE_LEFT_BAR</b></dt> 
<dd>A vertical bar to the left of the character.</dd>
</dl> <dl> 
<dt><b>TICKIT_WINCTL_CURSORVIS (bool)</b></dt> 
<dd>The value is a boolean indicating whether the terminal text cursor should be visible while this window has the input focus.</dd> 
<dt><b>TICKIT_WINCTL_FOCUS_CHILD_NOTIFY (bool)</b></dt> 
<dd>The value is a boolean indicating whether the window will receive <b>TICKIT_EV_FOCUS</b> events when its child windows change focus states (when true), or whether the only focus events it will receive are ones relating to itself directly (when false).</dd> 
<dt><b>TICKIT_WINCTL_STEAL_INPUT (bool)</b></dt> 
<dd>The value is a boolean indicating whether the window will receive all key events on its parent first, while it is the front-most child of its parent, even before the sibling that actually has input focus receives them. Additionally, the window will receive all mouse events, even those outside of its geometry. This option is useful when implementing popup windows such as menu bars.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7), <b>tickit_term</b>(7), <b>tickit_renderbuffer</b>(7), <b>tickit_rect</b>(7)</p>
