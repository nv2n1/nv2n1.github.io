---
title: "wl_protocol_logger(3)"
name: "wl_protocol_logger"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_protocol_logger/"
description: "wl_protocol_logger"
---

<p>wl_protocol_logger</p> <h2>SYNOPSIS</h2>
<h3>Public Member Functions</h3><pre><code>void wl_protocol_logger_destroy (struct wl_protocol_logger *logger)</code></pre><h3>Data Fields</h3><p>struct wl_list link wl_protocol_logger_func_t func void * user_data</p><h2>Member Function Documentation</h2> <h3>void wl_protocol_logger_destroy (struct <b>wl_protocol_logger</b> * logger)</h3>
<p>Destroys a protocol logger.</p>

<p>This function destroys a protocol logger and removes it from the display it was added to with <i>wl_display_add_protocol_logger</i>. The <i>logger</i> object becomes invalid after calling this function.</p>

<p><b>See also</b></p>
<p><b>wl_display_add_protocol_logger</b></p> <h2>Field Documentation</h2> <h3><b>wl_protocol_logger_func_t</b> wl_protocol_logger::func</h3> <h3>struct <b>wl_list</b> wl_protocol_logger::link</h3> <h3>void* wl_protocol_logger::user_data</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
