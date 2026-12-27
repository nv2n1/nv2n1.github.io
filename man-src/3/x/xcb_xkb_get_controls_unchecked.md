---
title: "xcb_xkb_get_controls_unchecked(3)"
name: "xcb_xkb_get_controls_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_get_controls_unchecked/"
description: "xcb_xkb_get_controls -"
---

<p>xcb_xkb_get_controls -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xkb_get_controls_cookie_t xcb_xkb_get_controls(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xkb_get_controls_reply_t {
    uint8_t  response_type;
    uint8_t  deviceID;
    uint16_t sequence;
    uint32_t length;
    uint8_t  mouseKeysDfltBtn;
    uint8_t  numGroups;
    uint8_t  groupsWrap;
    uint8_t  internalModsMask;
    uint8_t  ignoreLockModsMask;
    uint8_t  internalModsRealMods;
    uint8_t  ignoreLockModsRealMods;
    uint8_t  pad0;
    uint16_t internalModsVmods;
    uint16_t ignoreLockModsVmods;
    uint16_t repeatDelay;
    uint16_t repeatInterval;
    uint16_t slowKeysDelay;
    uint16_t debounceDelay;
    uint16_t mouseKeysDelay;
    uint16_t mouseKeysInterval;
    uint16_t mouseKeysTimeToMax;
    uint16_t mouseKeysMaxSpeed;
    int16_t  mouseKeysCurve;
    uint16_t accessXOption;
    uint16_t accessXTimeout;
    uint16_t accessXTimeoutOptionsMask;
    uint16_t accessXTimeoutOptionsValues;
    uint8_t  pad1[2];
    uint32_t accessXTimeoutMask;
    uint32_t accessXTimeoutValues;
    uint32_t enabledControls;
    uint8_t  perKeyRepeat[32];
} xcb_xkb_get_controls_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xkb_get_controls_reply_t *xcb_xkb_get_controls_reply(xcb_connection_t *conn, xcb_xkb_get_controls_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XKB_GET_CONTROLS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>deviceID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mouseKeysDfltBtn</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>numGroups</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>groupsWrap</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>internalModsMask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ignoreLockModsMask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>internalModsRealMods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ignoreLockModsRealMods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>internalModsVmods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ignoreLockModsVmods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>repeatDelay</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>repeatInterval</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>slowKeysDelay</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>debounceDelay</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mouseKeysDelay</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mouseKeysInterval</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mouseKeysTimeToMax</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mouseKeysMaxSpeed</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>mouseKeysCurve</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>accessXOption</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>accessXTimeout</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>accessXTimeoutOptionsMask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>accessXTimeoutOptionsValues</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>accessXTimeoutMask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>accessXTimeoutValues</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>enabledControls</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>perKeyRepeat</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xkb_get_controls_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xkb_get_controls_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xkb_get_controls_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
