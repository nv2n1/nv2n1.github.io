---
title: "xcb_mapping_notify_event_t(3)"
name: "xcb_mapping_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_mapping_notify_event_t/"
description: "xcb_mapping_notify_event_t – keyboard mapping changed"
---

<p>xcb_mapping_notify_event_t – keyboard mapping changed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_mapping_notify_event_t {
    uint8_t       response_type;
    uint8_t       pad0;
    uint16_t      sequence;
    uint8_t       request;
    xcb_keycode_t first_keycode;
    uint8_t       count;
    uint8_t       pad1;
} xcb_mapping_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_MAPPING_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>request</i></dt> 
 
<dt><i>first_keycode</i></dt> 
<dd>The first number in the range of the altered mapping.</dd> 
<dt><i>count</i></dt> 
<dd>The number of keycodes altered.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
