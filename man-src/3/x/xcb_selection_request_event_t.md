---
title: "xcb_selection_request_event_t(3)"
name: "xcb_selection_request_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_selection_request_event_t/"
description: "xcb_selection_request_event_t -"
---

<p>xcb_selection_request_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_selection_request_event_t {
    uint8_t         response_type;
    uint8_t         pad0;
    uint16_t        sequence;
    xcb_timestamp_t time;
    xcb_window_t    owner;
    xcb_window_t    requestor;
    xcb_atom_t      selection;
    xcb_atom_t      target;
    xcb_atom_t      property;
} xcb_selection_request_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_SELECTION_REQUEST</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>owner</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>requestor</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>selection</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>target</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>property</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
