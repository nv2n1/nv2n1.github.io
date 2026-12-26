---
title: "xcb_client_message_event_t(3)"
name: "xcb_client_message_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_client_message_event_t/"
description: "xcb_client_message_event_t – NOT YET DOCUMENTED"
---

<p>xcb_client_message_event_t – NOT YET DOCUMENTED</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_client_message_event_t {
    uint8_t                   response_type;
    uint8_t                   format;
    uint16_t                  sequence;
    xcb_window_t              window;
    xcb_atom_t                type;
    xcb_client_message_data_t data;
} xcb_client_message_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_CLIENT_MESSAGE</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies how to interpret <i>data</i>. Can be either 8, 16 or 32.</dd> 
<dt><i>window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>type</i></dt> 
<dd>An atom which indicates how the data should be interpreted by the receiving client.</dd> 
<dt><i>data</i></dt> 
<dd>The data itself (20 bytes max).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This event represents a ClientMessage, sent by another X11 client. An example is a client sending the <i>_NET_WM_STATE</i> ClientMessage to the root window to indicate the fullscreen window state, effectively requesting that the window manager puts it into fullscreen mode.</p> <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3), <b><a href="/docs/linux/man/3-xcb_send_event/">xcb_send_event</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
