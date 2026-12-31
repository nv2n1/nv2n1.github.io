---
title: "wl_argument(3)"
name: "wl_argument"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_argument/"
description: "wl_argument"
---

<p>wl_argument</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-util.h&gt;</code></pre><h3>Data Fields</h3><p>int32_t i uint32_t u wl_fixed_t f const char * s struct wl_object * o uint32_t n struct wl_array * a int32_t h</p><h2>Detailed Description</h2>
<p>Protocol message argument data types</p>

<p>This union represents all of the argument types in the Wayland protocol wire format. The protocol implementation uses <b>wl_argument</b> within its marshalling machinery for dispatching messages between a client and a compositor.</p>

<p><b>See also</b></p>
<p><b>wl_message</b></p>
<p><b>wl_interface</b></p>

<p>Wire Format</p> <h2>Field Documentation</h2> <h3>struct <b>wl_array</b>* wl_argument::a</h3>
<p>array</p> <h3><b>wl_fixed_t</b> wl_argument::f</h3>
<p>fixed</p> <h3>int32_t wl_argument::h</h3>
<p>fd</p> <h3>int32_t wl_argument::i</h3>
<p>int</p> <h3>uint32_t wl_argument::n</h3>
<p>new_id</p> <h3>struct <b>wl_object</b>* wl_argument::o</h3>
<p>object</p> <h3>const char* wl_argument::s</h3>
<p>string</p> <h3>uint32_t wl_argument::u</h3>
<p>uint</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
