---
title: "wayland-server.hpp(3)"
name: "wayland-server-hpp"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wayland-server-hpp/"
description: "include/wayland-server.hpp"
---

<p>include/wayland-server.hpp</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic&gt;
#include &lt;functional&gt;
#include &lt;list&gt;
#include &lt;memory&gt;
#include &lt;string&gt;
#include &lt;cstdint&gt;
#include &lt;wayland-server-core.h&gt;
#include &lt;wayland-util.hpp&gt;</code></pre><h3>Classes</h3><p>class wayland::server::global_base_t class wayland::server::global_t&lt; resource &gt;</p><h3>Typedefs</h3><p>using wayland::server::log_handler = std::function&lt;void(std::string)&gt; Type for functions that handle log messages.</p><h3>Functions</h3><p>void wayland::server::set_log_handler (const log_handler &amp;handler) Set C library log handler.</p><h2>Typedef Documentation</h2> <h3>using <b>wayland::server::log_handler</b> = std::function&lt;void(std::string)&gt;</h3>
<p>Type for functions that handle log messages. Log message is the first argument</p>
<p>Definition at line <b>58</b> of file <b>wayland-server.hpp</b>.</p> <h2>Function Documentation</h2> <h3>void wayland::server::set_log_handler (const <b>log_handler</b> &amp; handler)</h3>
<p>Set C library log handler. The C library sometimes logs important information such as protocol error messages, by default to the standard output. This can be used to set an alternate function that will receive those messages.</p>

<p><b>Parameters</b></p>
<p><i>handler</i> function that should be called for C library log messages</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Wayland++ from the source code.</p>
