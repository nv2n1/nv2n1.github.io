---
title: "X11::XCB::Connection(3)"
name: "x11-xcb-connection"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-xcb-connection/"
description: "X11::XCB::Connection – connection to the X server"
---

<p>X11::XCB::Connection – connection to the X server</p> <h2>METHODS</h2> <h3>atom</h3>
<p>Returns a new &quot;X11::XCB::Atom&quot; assigned to this connection.</p> <h3>color</h3>
<p>Returns a new &quot;X11::XCB::Color&quot; assigned to this connection.</p> <h3>root</h3>
<p>Returns a new &quot;X11::XCB::Window&quot; representing the X11 root window.</p> <h3>input_focus</h3>
<p>Returns the X11 input focus (a window ID).</p> <h3>screens</h3>
<p>Returns an arrayref of X11::XCB::Screens.</p> <h3>get_keymap</h3>
<p>Returns intrinsically created array with X11 Keymap:</p>

<pre>  [
    undef, # index in array is a key's scan code: 0
    ...
    [0x31, 0x21, 0x31, 0x21, 0x0, 0x0, 0x0], # key symbol codes. scan code 10 represents key '1'
    ...
  ]
</pre> <h3>get_image_data</h3>
<p>Returns the same hash as xcb_get_image_reply along with additional &quot;data&quot; field which contains the image data in BGRA.</p>

<pre>  {
    'data' =&gt; '...',    # binary data itself encoded in BGRA
    'depth' =&gt; 24,      # depth aka number of bits per pixel
    'length' =&gt; 128,    # bytes count
    'sequence' =&gt; 7,    # X11 request sequence
    'visual' =&gt; 0       # some xcb_visualid_t (?) &quot;NOT YET DOCUMENTED&quot; like almost evertyhing in XCB :(
  }
</pre> <h3>get_image_data_rgba</h3>
<p>Returns the same hash as xcb_get_image_reply_data with &quot;data&quot; translated into RGBA colorspace.</p>

<pre>  {
    'data' =&gt; '...',    # binary data itself encoded in RGBA
    'depth' =&gt; 24,      # depth aka number of bits per pixel
    'length' =&gt; 128,    # bytes count
    'sequence' =&gt; 7,    # X11 request sequence
    'visual' =&gt; 0       # some xcb_visualid_t (?) &quot;NOT YET DOCUMENTED&quot; like almost evertyhing in XCB :(
  }
</pre> <h3>get_query_tree_children</h3>
<p>Returns intrinsically created array with children windows identifiers for specified window:</p>

<pre>  [ id1, id2, id3 ]
</pre>
