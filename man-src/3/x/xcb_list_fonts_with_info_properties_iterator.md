---
title: "xcb_list_fonts_with_info_properties_iterator(3)"
name: "xcb_list_fonts_with_info_properties_iterator"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_list_fonts_with_info_properties_iterator/"
description: "xcb_list_fonts_with_info – get matching font names and information"
---

<p>xcb_list_fonts_with_info – get matching font names and information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_list_fonts_with_info_cookie_t xcb_list_fonts_with_info(xcb_connection_t *conn, uint16_t max_names, uint16_t pattern_len, const char *pattern);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_list_fonts_with_info_reply_t {
    uint8_t        response_type;
    uint8_t        name_len;
    uint16_t       sequence;
    uint32_t       length;
    xcb_charinfo_t min_bounds;
    uint8_t        pad0[4];
    xcb_charinfo_t max_bounds;
    uint8_t        pad1[4];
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
    uint32_t       replies_hint;
} xcb_list_fonts_with_info_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_list_fonts_with_info_reply_t *xcb_list_fonts_with_info_reply(xcb_connection_t *conn, xcb_list_fonts_with_info_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_fontprop_t *xcb_list_fonts_with_info_properties(const xcb_list_fonts_with_info_request_t *reply);
int xcb_list_fonts_with_info_properties_length(const xcb_list_fonts_with_info_reply_t *reply);
xcb_fontprop_iterator_t xcb_list_fonts_with_info_properties_iterator(const xcb_list_fonts_with_info_reply_t *reply);
char *xcb_list_fonts_with_info_name(const xcb_list_fonts_with_info_request_t *reply);
int xcb_list_fonts_with_info_name_length(const xcb_list_fonts_with_info_reply_t *reply);
xcb_generic_iterator_t xcb_list_fonts_with_info_name_end(const xcb_list_fonts_with_info_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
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
<dd>The type of this reply, in this case <i>XCB_LIST_FONTS_WITH_INFO</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>name_len</i></dt> 
<dd>The number of matched font names.</dd> 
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
<dt><i>replies_hint</i></dt> 
<dd>An indication of how many more fonts will be returned. This is only a hint and may be larger or smaller than the number of fonts actually returned. A zero value does not guarantee that no more fonts will be returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets a list of available font names which match the given <i>pattern</i>.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_list_fonts_with_info_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_list_fonts_with_info_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_list_fonts_with_info_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
