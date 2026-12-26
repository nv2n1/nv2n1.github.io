---
title: "xcb_get_window_attributes_unchecked(3)"
name: "xcb_get_window_attributes_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_window_attributes_unchecked/"
description: "xcb_get_window_attributes – Gets window attributes"
---

<p>xcb_get_window_attributes – Gets window attributes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_get_window_attributes_cookie_t xcb_get_window_attributes(xcb_connection_t *conn, xcb_window_t window);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_window_attributes_reply_t {
    uint8_t        response_type;
    uint8_t        backing_store;
    uint16_t       sequence;
    uint32_t       length;
    xcb_visualid_t visual;
    uint16_t       _class;
    uint8_t        bit_gravity;
    uint8_t        win_gravity;
    uint32_t       backing_planes;
    uint32_t       backing_pixel;
    uint8_t        save_under;
    uint8_t        map_is_installed;
    uint8_t        map_state;
    uint8_t        override_redirect;
    xcb_colormap_t colormap;
    uint32_t       all_event_masks;
    uint32_t       your_event_mask;
    uint16_t       do_not_propagate_mask;
    uint8_t        pad0[2];
} xcb_get_window_attributes_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_window_attributes_reply_t *xcb_get_window_attributes_reply(xcb_connection_t *conn, xcb_get_window_attributes_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>The window to get the attributes from.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_WINDOW_ATTRIBUTES</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>backing_store</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_BACKING_STORE_NOT_USEFUL</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_BACKING_STORE_WHEN_MAPPED</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_BACKING_STORE_ALWAYS</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>visual</i></dt> 
<dd>The associated visual structure of <i>window</i>.</dd> 
<dt><i>_class</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_WINDOW_CLASS_COPY_FROM_PARENT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_WINDOW_CLASS_INPUT_OUTPUT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_WINDOW_CLASS_INPUT_ONLY</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>bit_gravity</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_GRAVITY_BIT_FORGET</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_WIN_UNMAP</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_NORTH_WEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_NORTH</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_NORTH_EAST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_WEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_CENTER</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_EAST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_SOUTH_WEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_SOUTH</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_SOUTH_EAST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_STATIC</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>win_gravity</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_GRAVITY_BIT_FORGET</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_WIN_UNMAP</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_NORTH_WEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_NORTH</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_NORTH_EAST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_WEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_CENTER</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_EAST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_SOUTH_WEST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_SOUTH</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_SOUTH_EAST</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_GRAVITY_STATIC</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>backing_planes</i></dt> 
<dd>Planes to be preserved if possible.</dd> 
<dt><i>backing_pixel</i></dt> 
<dd>Value to be used when restoring planes.</dd> 
<dt><i>save_under</i></dt> 
<dd>Boolean, should bits under be saved?</dd> 
<dt><i>map_is_installed</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>map_state</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_MAP_STATE_UNMAPPED</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_MAP_STATE_UNVIEWABLE</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_MAP_STATE_VIEWABLE</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>override_redirect</i></dt> 
<dd>Window managers should ignore this window if <i>override_redirect</i> is 1.</dd> 
<dt><i>colormap</i></dt> 
<dd>Color map to be associated with window.</dd> 
<dt><i>all_event_masks</i></dt> 
<dd>Set of events all people have interest in.</dd> 
<dt><i>your_event_mask</i></dt> 
<dd>My event mask.</dd> 
<dt><i>do_not_propagate_mask</i></dt> 
<dd>Set of events that should not propagate.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the current attributes for the specified <i>window</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_window_attributes_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_window_attributes_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_window_attributes_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_drawable_error_t</i></dt> 
<dd>TODO: reasons?</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified <i>window</i> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
