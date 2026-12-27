---
title: "xcb_xfixes_selection_notify_event_t(3)"
name: "xcb_xfixes_selection_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xfixes_selection_notify_event_t/"
description: "xcb_xfixes_selection_notify_event_t -"
---

<p>xcb_xfixes_selection_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xfixes.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xfixes_selection_notify_event_t {
    uint8_t         response_type;
    uint8_t         subtype;
    uint16_t        sequence;
    xcb_window_t    window;
    xcb_window_t    owner;
    xcb_atom_t      selection;
    xcb_timestamp_t timestamp;
    xcb_timestamp_t selection_timestamp;
    uint8_t         pad0[8];
} xcb_xfixes_selection_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XFIXES_SELECTION_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>subtype</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>owner</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>selection</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>selection_timestamp</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xfixes.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
