---
title: "xcb_list_fonts_names_iterator(3)"
name: "xcb_list_fonts_names_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_list_fonts_names_iterator/"
description: "xcb_list_fonts – get matching font names"
---

<p>xcb_list_fonts – get matching font names</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_list_fonts_cookie_t xcb_list_fonts(xcb_connection_t *conn, uint16_t max_names, uint16_t pattern_len, const char *pattern);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_list_fonts_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t names_len;
    uint8_t  pad1[22];
} xcb_list_fonts_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_list_fonts_reply_t *xcb_list_fonts_reply(xcb_connection_t *conn, xcb_list_fonts_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>int xcb_list_fonts_names_length(const xcb_list_fonts_reply_t *reply);
xcb_str_iterator_t xcb_list_fonts_names_iterator(const xcb_list_fonts_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>max_names</i></dt> 
<dd>The maximum number of fonts to be returned.</dd> 
<dt><i>pattern_len</i></dt> 
<dd>The length (in bytes) of <i>pattern</i>.</dd> 
<dt><i>pattern</i></dt> 
<dd>A font pattern, for example &quot;-misc-fixed-*&quot;. <p>The asterisk (*) is a wildcard for any number of characters. The question mark (?) is a wildcard for a single character. Use of uppercase or lowercase does not matter.</p> </dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_LIST_FONTS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>names_len</i></dt> 
<dd>The number of font names.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets a list of available font names which match the given <i>pattern</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_list_fonts_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_list_fonts_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_list_fonts_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
