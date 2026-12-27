---
title: "xcb_randr_query_provider_property_valid_values_length(3)"
name: "xcb_randr_query_provider_property_valid_values_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_query_provider_property_valid_values_length/"
description: "xcb_randr_query_provider_property -"
---

<p>xcb_randr_query_provider_property -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_randr_query_provider_property_cookie_t xcb_randr_query_provider_property(xcb_connection_t *conn, xcb_randr_provider_t provider, xcb_atom_t property);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_randr_query_provider_property_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint8_t  pending;
    uint8_t  range;
    uint8_t  immutable;
    uint8_t  pad1[21];
} xcb_randr_query_provider_property_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_randr_query_provider_property_reply_t *xcb_randr_query_provider_property_reply(xcb_connection_t *conn, xcb_randr_query_provider_property_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>int32_t *xcb_randr_query_provider_property_valid_values(const xcb_randr_query_provider_property_request_t *reply);
int xcb_randr_query_provider_property_valid_values_length(const xcb_randr_query_provider_property_reply_t *reply);
xcb_generic_iterator_t xcb_randr_query_provider_property_valid_values_end(const xcb_randr_query_provider_property_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>provider</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>property</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_RANDR_QUERY_PROVIDER_PROPERTY</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>pending</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>range</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>immutable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_randr_query_provider_property_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_randr_query_provider_property_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_randr_query_provider_property_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
