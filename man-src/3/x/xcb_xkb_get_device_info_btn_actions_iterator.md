---
title: "xcb_xkb_get_device_info_btn_actions_iterator(3)"
name: "xcb_xkb_get_device_info_btn_actions_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_get_device_info_btn_actions_iterator/"
description: "xcb_xkb_get_device_info -"
---

<p>xcb_xkb_get_device_info -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xkb_get_device_info_cookie_t xcb_xkb_get_device_info(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, uint16_t wanted, uint8_t allButtons, uint8_t firstButton, uint8_t nButtons, xcb_xkb_led_class_spec_t ledClass, xcb_xkb_id_spec_t ledID);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xkb_get_device_info_reply_t {
    uint8_t    response_type;
    uint8_t    deviceID;
    uint16_t   sequence;
    uint32_t   length;
    uint16_t   present;
    uint16_t   supported;
    uint16_t   unsupported;
    uint16_t   nDeviceLedFBs;
    uint8_t    firstBtnWanted;
    uint8_t    nBtnsWanted;
    uint8_t    firstBtnRtrn;
    uint8_t    nBtnsRtrn;
    uint8_t    totalBtns;
    uint8_t    hasOwnState;
    uint16_t   dfltKbdFB;
    uint16_t   dfltLedFB;
    uint8_t    pad0[2];
    xcb_atom_t devType;
    uint16_t   nameLen;
} xcb_xkb_get_device_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xkb_get_device_info_reply_t *xcb_xkb_get_device_info_reply(xcb_connection_t *conn, xcb_xkb_get_device_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_xkb_string8_t *xcb_xkb_get_device_info_name(const xcb_xkb_get_device_info_request_t *reply);
int xcb_xkb_get_device_info_name_length(const xcb_xkb_get_device_info_reply_t *reply);
xcb_generic_iterator_t xcb_xkb_get_device_info_name_end(const xcb_xkb_get_device_info_reply_t *reply); uint8_t *xcb_xkb_get_device_info_pad_1 (const xcb_xkb_get_device_info_request_t *reply)
xcb_xkb_action_t *xcb_xkb_get_device_info_btn_actions(const xcb_xkb_get_device_info_request_t *reply);
int xcb_xkb_get_device_info_btn_actions_length(const xcb_xkb_get_device_info_reply_t *reply);
xcb_xkb_action_iterator_t xcb_xkb_get_device_info_btn_actions_iterator(const xcb_xkb_get_device_info_reply_t *reply);
int xcb_xkb_get_device_info_leds_length(const xcb_xkb_get_device_info_reply_t *reply);
xcb_xkb_device_led_info_iterator_t xcb_xkb_get_device_info_leds_iterator(const xcb_xkb_get_device_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>wanted</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>allButtons</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstButton</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nButtons</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ledClass</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ledID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XKB_GET_DEVICE_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>deviceID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>present</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>supported</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>unsupported</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nDeviceLedFBs</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstBtnWanted</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nBtnsWanted</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstBtnRtrn</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nBtnsRtrn</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalBtns</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>hasOwnState</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dfltKbdFB</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dfltLedFB</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>devType</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nameLen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xkb_get_device_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xkb_get_device_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xkb_get_device_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
