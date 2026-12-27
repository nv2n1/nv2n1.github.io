---
title: "xcb_query_tree_children_length(3)"
name: "xcb_query_tree_children_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_query_tree_children_length/"
description: "xcb_query_tree – query the window tree"
---

<p>xcb_query_tree – query the window tree</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_query_tree_cookie_t xcb_query_tree(xcb_connection_t *conn, xcb_window_t window);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_query_tree_reply_t {
    uint8_t      response_type;
    uint8_t      pad0;
    uint16_t     sequence;
    uint32_t     length;
    xcb_window_t root;
    xcb_window_t parent;
    uint16_t     children_len;
    uint8_t      pad1[14];
} xcb_query_tree_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_query_tree_reply_t *xcb_query_tree_reply(xcb_connection_t *conn, xcb_query_tree_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_window_t *xcb_query_tree_children(const xcb_query_tree_request_t *reply);
int xcb_query_tree_children_length(const xcb_query_tree_reply_t *reply);
xcb_generic_iterator_t xcb_query_tree_children_end(const xcb_query_tree_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>window</i></dt> 
<dd>The <i>window</i> to query.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_QUERY_TREE</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>root</i></dt> 
<dd>The root window of <i>window</i>.</dd> 
<dt><i>parent</i></dt> 
<dd>The parent window of <i>window</i>.</dd> 
<dt><i>children_len</i></dt> 
<dd>The number of child windows.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the root window ID, parent window ID and list of children windows for the specified <i>window</i>. The children are listed in bottom-to-top stacking order.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_query_tree_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_query_tree_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_query_tree_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>EXAMPLE</h2>
<pre>/*
 * Displays the root, parent and children of the specified window.
 *
 */
void my_example(xcb_connection_t *conn, xcb_window_t window) {
    xcb_query_tree_cookie_t cookie;
    xcb_query_tree_reply_t *reply;
    cookie = xcb_query_tree(conn, window);
    if ((reply = xcb_query_tree_reply(conn, cookie, NULL))) {
        printf(&quot;root = 0x%08x\n&quot;, reply-&gt;root);
        printf(&quot;parent = 0x%08x\n&quot;, reply-&gt;parent);
        xcb_window_t *children = xcb_query_tree_children(reply);
        for (int i = 0; i &lt; xcb_query_tree_children_length(reply); i++)
            printf(&quot;child window = 0x%08x\n&quot;, children[i]);
        free(reply);
    }
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb-examples/">xcb-examples</a></b>(3), <b><a href="/docs/linux/man/1-xwininfo/">xwininfo</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
