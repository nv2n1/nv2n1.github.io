---
title: "xcb_xkb_get_map_unchecked(3)"
name: "xcb_xkb_get_map_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_get_map_unchecked/"
description: "xcb_xkb_get_map -"
---

<p>xcb_xkb_get_map -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xkb_get_map_cookie_t xcb_xkb_get_map(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, uint16_t full, uint16_t partial, uint8_t firstType, uint8_t nTypes, xcb_keycode_t firstKeySym, uint8_t nKeySyms, xcb_keycode_t firstKeyAction, uint8_t nKeyActions, xcb_keycode_t firstKeyBehavior, uint8_t nKeyBehaviors, uint16_t virtualMods, xcb_keycode_t firstKeyExplicit, uint8_t nKeyExplicit, xcb_keycode_t firstModMapKey, uint8_t nModMapKeys, xcb_keycode_t firstVModMapKey, uint8_t nVModMapKeys);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xkb_get_map_reply_t {
    uint8_t       response_type;
    uint8_t       deviceID;
    uint16_t      sequence;
    uint32_t      length;
    uint8_t       pad0[2];
    xcb_keycode_t minKeyCode;
    xcb_keycode_t maxKeyCode;
    uint16_t      present;
    uint8_t       firstType;
    uint8_t       nTypes;
    uint8_t       totalTypes;
    xcb_keycode_t firstKeySym;
    uint16_t      totalSyms;
    uint8_t       nKeySyms;
    xcb_keycode_t firstKeyAction;
    uint16_t      totalActions;
    uint8_t       nKeyActions;
    xcb_keycode_t firstKeyBehavior;
    uint8_t       nKeyBehaviors;
    uint8_t       totalKeyBehaviors;
    xcb_keycode_t firstKeyExplicit;
    uint8_t       nKeyExplicit;
    uint8_t       totalKeyExplicit;
    xcb_keycode_t firstModMapKey;
    uint8_t       nModMapKeys;
    uint8_t       totalModMapKeys;
    xcb_keycode_t firstVModMapKey;
    uint8_t       nVModMapKeys;
    uint8_t       totalVModMapKeys;
    uint8_t       pad1;
    uint16_t      virtualMods;
} xcb_xkb_get_map_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xkb_get_map_reply_t *xcb_xkb_get_map_reply(xcb_connection_t *conn, xcb_xkb_get_map_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_xkb_get_map_map_t *xcb_xkb_get_map_map (const xcb_xkb_get_map_request_t *reply)</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>full</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>partial</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstType</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nTypes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeySym</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeySyms</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyAction</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyActions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyBehavior</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyBehaviors</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>virtualMods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyExplicit</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyExplicit</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstModMapKey</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nModMapKeys</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstVModMapKey</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nVModMapKeys</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XKB_GET_MAP</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>deviceID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>minKeyCode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>maxKeyCode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>present</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstType</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nTypes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalTypes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeySym</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalSyms</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeySyms</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyAction</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalActions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyActions</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyBehavior</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyBehaviors</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalKeyBehaviors</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyExplicit</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyExplicit</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalKeyExplicit</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstModMapKey</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nModMapKeys</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalModMapKeys</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>firstVModMapKey</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>nVModMapKeys</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>totalVModMapKeys</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>virtualMods</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xkb_get_map_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xkb_get_map_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xkb_get_map_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
