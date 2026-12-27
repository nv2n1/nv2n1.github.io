---
title: "xcb_query_font_char_infos_iterator(3)"
name: "xcb_query_font_char_infos_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_query_font_char_infos_iterator/"
description: "xcb_query_font – query font metrics"
---

<p>xcb_query_font – query font metrics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_query_font_cookie_t xcb_query_font(xcb_connection_t *conn, xcb_fontable_t font);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_query_font_reply_t {
    uint8_t        response_type;
    uint8_t        pad0;
    uint16_t       sequence;
    uint32_t       length;
    xcb_charinfo_t min_bounds;
    uint8_t        pad1[4];
    xcb_charinfo_t max_bounds;
    uint8_t        pad2[4];
    uint16_t       min_char_or_byte2;
    uint16_t       max_char_or_byte2;
    uint16_t       default_char;
    uint16_t       properties_len;
    uint8_t        draw_direction;
    uint8_t        min_byte1;
    uint8_t        max_byte1;
    uint8_t        all_chars_exist;
    int16_t        font_ascent;
    int16_t        font_descent;
    uint32_t       char_infos_len;
} xcb_query_font_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_query_font_reply_t *xcb_query_font_reply(xcb_connection_t *conn, xcb_query_font_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_fontprop_t *xcb_query_font_properties(const xcb_query_font_request_t *reply);
int xcb_query_font_properties_length(const xcb_query_font_reply_t *reply);
xcb_fontprop_iterator_t xcb_query_font_properties_iterator(const xcb_query_font_reply_t *reply);
xcb_charinfo_t *xcb_query_font_char_infos(const xcb_query_font_request_t *reply);
int xcb_query_font_char_infos_length(const xcb_query_font_reply_t *reply);
xcb_charinfo_iterator_t xcb_query_font_char_infos_iterator(const xcb_query_font_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>font</i></dt> 
<dd>The fontable (Font or Graphics Context) to query.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_QUERY_FONT</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>min_bounds</i></dt> 
<dd>minimum bounds over all existing char</dd> 
<dt><i>max_bounds</i></dt> 
<dd>maximum bounds over all existing char</dd> 
<dt><i>min_char_or_byte2</i></dt> 
<dd>first character</dd> 
<dt><i>max_char_or_byte2</i></dt> 
<dd>last character</dd> 
<dt><i>default_char</i></dt> 
<dd>char to print for undefined character</dd> 
<dt><i>properties_len</i></dt> 
<dd>how many properties there are</dd> 
<dt><i>draw_direction</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_FONT_DRAW_LEFT_TO_RIGHT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_FONT_DRAW_RIGHT_TO_LEFT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> 
 <dl> 
<dt><i>min_byte1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>max_byte1</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>all_chars_exist</i></dt> 
<dd>flag if all characters have nonzero size</dd> 
<dt><i>font_ascent</i></dt> 
<dd>baseline to top edge of raster</dd> 
<dt><i>font_descent</i></dt> 
<dd>baseline to bottom edge of raster</dd> 
<dt><i>char_infos_len</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Queries information associated with the font.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_query_font_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_query_font_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_query_font_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
