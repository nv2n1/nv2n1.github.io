---
title: "xcb_xkb_get_named_indicator_unchecked(3)"
name: "xcb_xkb_get_named_indicator_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_get_named_indicator_unchecked/"
description: "xcb_xkb_get_named_indicator -"
---

<p>xcb_xkb_get_named_indicator -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xkb_get_named_indicator_cookie_t xcb_xkb_get_named_indicator(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, xcb_xkb_led_class_spec_t ledClass, xcb_xkb_id_spec_t ledID, xcb_atom_t indicator);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xkb_get_named_indicator_reply_t {
    uint8_t    response_type;
    uint8_t    deviceID;
    uint16_t   sequence;
    uint32_t   length;
    xcb_atom_t indicator;
    uint8_t    found;
    uint8_t    on;
    uint8_t    realIndicator;
    uint8_t    ndx;
    uint8_t    map_flags;
    uint8_t    map_whichGroups;
    uint8_t    map_groups;
    uint8_t    map_whichMods;
    uint8_t    map_mods;
    uint8_t    map_realMods;
    uint16_t   map_vmod;
    uint32_t   map_ctrls;
    uint8_t    supported;
    uint8_t    pad0[3];
} xcb_xkb_get_named_indicator_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xkb_get_named_indicator_reply_t *xcb_xkb_get_named_indicator_reply(xcb_connection_t *conn, xcb_xkb_get_named_indicator_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ledClass</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ledID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>indicator</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XKB_GET_NAMED_INDICATOR</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>deviceID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>indicator</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>found</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>on</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>realIndicator</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ndx</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_flags</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_whichGroups</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_groups</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_whichMods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_mods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_realMods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_vmod</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_ctrls</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>supported</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xkb_get_named_indicator_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xkb_get_named_indicator_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xkb_get_named_indicator_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
