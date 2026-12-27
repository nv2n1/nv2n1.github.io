---
title: "xcb_query_extension_unchecked(3)"
name: "xcb_query_extension_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_query_extension_unchecked/"
description: "xcb_query_extension – check if extension is present"
---

<p>xcb_query_extension – check if extension is present</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_query_extension_cookie_t xcb_query_extension(xcb_connection_t *conn, uint16_t name_len, const char *name);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_query_extension_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint8_t  present;
    uint8_t  major_opcode;
    uint8_t  first_event;
    uint8_t  first_error;
} xcb_query_extension_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_query_extension_reply_t *xcb_query_extension_reply(xcb_connection_t *conn, xcb_query_extension_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>name_len</i></dt> 
<dd>The length of <i>name</i> in bytes.</dd> 
<dt><i>name</i></dt> 
<dd>The name of the extension to query, for example &quot;RANDR&quot;. This is case sensitive!</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_QUERY_EXTENSION</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>present</i></dt> 
<dd>Whether the extension is present on this X11 server.</dd> 
<dt><i>major_opcode</i></dt> 
<dd>The major opcode for requests.</dd> 
<dt><i>first_event</i></dt> 
<dd>The first event code, if any.</dd> 
<dt><i>first_error</i></dt> 
<dd>The first error code, if any.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Determines if the specified extension is present on this X11 server.</p>
<p>Every extension has a unique <i>major_opcode</i> to identify requests, the minor opcodes and request formats are extension-specific. If the extension provides events and errors, the <i>first_event</i> and <i>first_error</i> fields in the reply are set accordingly.</p>
<p>There should rarely be a need to use this request directly, XCB provides the <i>xcb_get_extension_data</i> function instead.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_query_extension_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_query_extension_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_query_extension_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b>xcb_get_extension_data</b>(3), <b><a href="/docs/linux/man/1-xdpyinfo/">xdpyinfo</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
