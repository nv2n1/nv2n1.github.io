---
title: "wayland-client.hpp(3)"
name: "wayland-client-hpp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland-client-hpp/"
description: "include/wayland-client.hpp"
---

<p>include/wayland-client.hpp</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic&gt;
#include &lt;cstdint&gt;
#include &lt;functional&gt;
#include &lt;memory&gt;
#include &lt;string&gt;
#include &lt;vector&gt;
#include &lt;wayland-version.hpp&gt;
#include &lt;wayland-client-core.h&gt;
#include &lt;wayland-util.hpp&gt;
#include &lt;wayland-client-protocol.hpp&gt;</code></pre><h3>Classes</h3><p>class wayland::event_queue_t A queue for proxy_t object events. class wayland::proxy_t Represents a protocol object on the client side. class wayland::read_intent Represents an intention to read from the display file descriptor. class wayland::display_t Represents a connection to the compositor and acts as a proxy to the display singleton object.</p><h3>Typedefs</h3><p>using wayland::log_handler = std::function&lt;void(std::string)&gt; Type for functions that handle log messages.</p><h3>Functions</h3><p>void wayland::set_log_handler (log_handler handler) Set C library log handler.</p><h2>Typedef Documentation</h2> <h3>using <b>wayland::log_handler</b> = std::function&lt;void(std::string)&gt;</h3>
<p>Type for functions that handle log messages. Log message is the first argument</p>
<p>Definition at line <b>48</b> of file <b>wayland-client.hpp</b>.</p> <h2>Function Documentation</h2> <h3>void wayland::set_log_handler (<b>log_handler</b> handler)</h3>
<p>Set C library log handler. The C library sometimes logs important information such as protocol error messages, by default to the standard output. This can be used to set an alternate function that will receive those messages.</p>

<p><b>Parameters</b></p>
<p><i>handler</i> function that should be called for C library log messages</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
