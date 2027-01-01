---
title: "wl_protocol_logger_message(3)"
name: "wl_protocol_logger_message"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wl_protocol_logger_message/"
description: "wl_protocol_logger_message"
---

<p>wl_protocol_logger_message</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wayland-server-core.h&gt;</code></pre><h3>Data Fields</h3><p>struct wl_resource * resource int message_opcode const struct wl_message * message int arguments_count const union wl_argument * arguments</p><h2>Field Documentation</h2> <h3>const union <b>wl_argument</b>* wl_protocol_logger_message::arguments</h3> <h3>int wl_protocol_logger_message::arguments_count</h3> <h3>const struct <b>wl_message</b>* wl_protocol_logger_message::message</h3> <h3>int wl_protocol_logger_message::message_opcode</h3> <h3>struct <b>wl_resource</b>* wl_protocol_logger_message::resource</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland from the source code.</p>
