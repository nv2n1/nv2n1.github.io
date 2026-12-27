---
title: "xcb_xkb_list_components_compat_maps_iterator(3)"
name: "xcb_xkb_list_components_compat_maps_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_list_components_compat_maps_iterator/"
description: "xcb_xkb_list_components -"
---

<p>xcb_xkb_list_components -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xkb_list_components_cookie_t xcb_xkb_list_components(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, uint16_t maxNames);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xkb_list_components_reply_t {
    uint8_t  response_type;
    uint8_t  deviceID;
    uint16_t sequence;
    uint32_t length;
    uint16_t nKeymaps;
    uint16_t nKeycodes;
    uint16_t nTypes;
    uint16_t nCompatMaps;
    uint16_t nSymbols;
    uint16_t nGeometries;
    uint16_t extra;
    uint8_t  pad0[10];
} xcb_xkb_list_components_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xkb_list_components_reply_t *xcb_xkb_list_components_reply(xcb_connection_t *conn, xcb_xkb_list_components_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>int xcb_xkb_list_components_keymaps_length(const xcb_xkb_list_components_reply_t *reply);
xcb_xkb_listing_iterator_t xcb_xkb_list_components_keymaps_iterator(const xcb_xkb_list_components_reply_t *reply);
int xcb_xkb_list_components_keycodes_length(const xcb_xkb_list_components_reply_t *reply);
xcb_xkb_listing_iterator_t xcb_xkb_list_components_keycodes_iterator(const xcb_xkb_list_components_reply_t *reply);
int xcb_xkb_list_components_types_length(const xcb_xkb_list_components_reply_t *reply);
xcb_xkb_listing_iterator_t xcb_xkb_list_components_types_iterator(const xcb_xkb_list_components_reply_t *reply);
int xcb_xkb_list_components_compat_maps_length(const xcb_xkb_list_components_reply_t *reply);
xcb_xkb_listing_iterator_t xcb_xkb_list_components_compat_maps_iterator(const xcb_xkb_list_components_reply_t *reply);
int xcb_xkb_list_components_symbols_length(const xcb_xkb_list_components_reply_t *reply);
xcb_xkb_listing_iterator_t xcb_xkb_list_components_symbols_iterator(const xcb_xkb_list_components_reply_t *reply);
int xcb_xkb_list_components_geometries_length(const xcb_xkb_list_components_reply_t *reply);
xcb_xkb_listing_iterator_t xcb_xkb_list_components_geometries_iterator(const xcb_xkb_list_components_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>maxNames</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XKB_LIST_COMPONENTS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>deviceID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeymaps</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeycodes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nTypes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nCompatMaps</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nSymbols</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nGeometries</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>extra</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xkb_list_components_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xkb_list_components_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xkb_list_components_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
