---
title: "xcb_send_event_checked(3)"
name: "xcb_send_event_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_send_event_checked/"
description: "xcb_send_event – send an event"
---

<p>xcb_send_event – send an event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_send_event(xcb_connection_t *conn, uint8_t propagate, xcb_window_t destination, uint32_t event_mask, const char *event);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>propagate</i></dt> 
<dd>If <i>propagate</i> is true and no clients have selected any event on <i>destination</i>, the destination is replaced with the closest ancestor of <i>destination</i> for which some client has selected a type in <i>event_mask</i> and for which no intervening window has that type in its do-not-propagate-mask. If no such window exists or if the window is an ancestor of the focus window and <i>InputFocus</i> was originally specified as the destination, the event is not sent to any clients. Otherwise, the event is reported to every client selecting on the final destination any of the types specified in <i>event_mask</i>.</dd> 
<dt><i>destination</i></dt> 
<dd>The window to send this event to. Every client which selects any event within <i>event_mask</i> on <i>destination</i> will get the event. <p>The special value <i>XCB_SEND_EVENT_DEST_POINTER_WINDOW</i> refers to the window that contains the mouse pointer.</p> <p>The special value <i>XCB_SEND_EVENT_DEST_ITEM_FOCUS</i> refers to the window which has the keyboard focus.</p> </dd> 
<dt><i>event_mask</i></dt> 
<dd>Event_mask for determining which clients should receive the specified event. See <i>destination</i> and <i>propagate</i>.</dd> 
<dt><i>event</i></dt> 
<dd>The event to send to the specified <i>destination</i>.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Identifies the <i>destination</i> window, determines which clients should receive the specified event and ignores any active grabs.</p>
<p>The <i>event</i> must be one of the core events or an event defined by an extension, so that the X server can correctly byte-swap the contents as necessary. The contents of <i>event</i> are otherwise unaltered and unchecked except for the <i>send_event</i> field which is forced to 'true'.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_send_event_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>The given <i>event</i> is neither a core event nor an event defined by an extension.</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified <i>destination</i> window does not exist.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>/*
 * Tell the given window that it was configured to a size of 800x600 pixels.
 *
 */
void my_example(xcb_connection_t *conn, xcb_window_t window) {
    /* Every X11 event is 32 bytes long. Therefore, XCB will copy 32 bytes.
     * In order to properly initialize these bytes, we allocate 32 bytes even
     * though we only need less for an xcb_configure_notify_event_t */
    xcb_configure_notify_event_t *event = calloc(32, 1);
    event-&gt;event = window;
    event-&gt;window = window;
    event-&gt;response_type = XCB_CONFIGURE_NOTIFY;
    event-&gt;x = 0;
    event-&gt;y = 0;
    event-&gt;width = 800;
    event-&gt;height = 600;
    event-&gt;border_width = 0;
    event-&gt;above_sibling = XCB_NONE;
    event-&gt;override_redirect = false;
    xcb_send_event(conn, false, window, XCB_EVENT_MASK_STRUCTURE_NOTIFY,
                   (char*)event);
    xcb_flush(conn);
    free(event);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb-examples/">xcb-examples</a></b>(3), <b><a href="/docs/linux/man/3-xcb_configure_notify_event_t/">xcb_configure_notify_event_t</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
