---
title: "sd_bus_get_address(3)"
name: "sd_bus_get_address"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sd_bus_get_address/"
description: "sd_bus_set_address, sd_bus_get_address, sd_bus_set_exec – Set or query the address of the bus connection"
---

<p>sd_bus_set_address, sd_bus_get_address, sd_bus_set_exec – Set or query the address of the bus connection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;systemd/sd-bus.h&gt;
int sd_bus_set_address(sd_bus *bus, const char *address);
int sd_bus_get_address(sd_bus *bus, const char **address);
int sd_bus_set_exec(sd_bus *bus, const char *path, char *const *argv);</code></pre><h2>DESCRIPTION</h2>
<p><b>sd_bus_set_address()</b> configures a list of addresses of bus brokers to try to connect to from a subsequent <b>sd_bus_start</b>(3) call. The argument is a &quot;;&quot;-separated list of addresses to try. Each item must be one of the following:</p>

<p>•A unix socket address specified as &quot;unix:guid=<i>guid</i>,path=<i>path</i>&quot; or &quot;unix:guid=<i>guid</i>,abstract=<i>path</i>&quot;. Exactly one of the <i>path=</i> and <i>abstract=</i> keys must be present, while <i>guid=</i> is optional.</p>

<p>•A TCP socket address specified as &quot;tcp:[guid=<i>guid</i>,][host=<i>host</i>][,port=<i>port</i>][,family=<i>family</i>]&quot;. One or both of the <i>host=</i> and <i>port=</i> keys must be present, while the rest is optional. <i>family</i> may be either <b>ipv4</b> or <b>ipv6</b>.</p><p>Note: <i>connections over TCP are made without encryption</i>. Thus, this mode should only be used in specific situations where integrity and confidentiality of the connection is not necessary or is ensured through some other means. For local connections, &quot;unix:&quot; connections should be used instead.</p> 
<p>•An executable to spawn specified as &quot;unixexec:guid=<i>guid</i>,path=<i>path</i>,argv1=<i>argument</i>,argv2=<i>argument</i>,...&quot;. The <i>path=</i> key must be present, while <i>guid=</i> is optional.</p>

<p>•A machine (container) to connect to specified as &quot;x-machine-unix:guid=<i>guid</i>,machine=<i>machine</i>,pid=<i>pid</i>&quot;. Exactly one of the <i>machine=</i> and <i>pid=</i> keys must be present, while <i>guid=</i> is optional. <i>machine</i> is the name of a local container. See <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1) for more information about the &quot;machine&quot; concept. &quot;machine=.host&quot; may be used to specify the host machine. A connection to the standard system bus socket inside of the specified machine will be created.</p>
<p>In all cases, parameter <i>guid</i> is an identifier of the remote peer, in the syntax accepted by <b><a href="/docs/linux/man/3-sd_id128_from_string/">sd_id128_from_string</a></b>(3). If specified, the identifier returned by the peer after the connection is established will be checked and the connection will be rejected in case of a mismatch.</p>
<p>Note that the addresses passed to <b>sd_bus_set_address()</b> might not be verified immediately. If they are invalid, an error may be returned e.g. from a subsequent call to <b>sd_bus_start</b>(3).</p>
<p><b>sd_bus_get_address()</b> returns any previously set addresses. In addition to being explicitly set by <b>sd_bus_set_address()</b>, the address will also be set automatically by <b>sd_bus_open</b>(3) and similar calls, based on environment variables or built-in defaults.</p>
<p><b>sd_bus_set_exec()</b> is a shorthand function for setting a &quot;unixexec&quot; address that spawns the given executable with the given arguments. If <i>argv</i> is <b>NULL</b>, the given executable is spawned without any extra arguments.</p> <h2>RETURN VALUE</h2>
<p>On success, these functions return a non-negative integer. On failure, they return a negative errno-style error code.</p> <h3>Errors</h3>
<p>Returned errors may indicate the following problems:</p>
<p><b>-EINVAL</b></p>
<p>The input parameters <i>bus</i> or <i>address</i> are <b>NULL</b>.</p><p>Added in version 246.</p> <p><b>-ENOPKG</b></p>
<p>The bus object <i>bus</i> could not be resolved.</p><p>Added in version 246.</p> <p><b>-EPERM</b></p>
<p>The input parameter <i>bus</i> is in a wrong state (<b>sd_bus_set_address()</b> may only be called once on a newly-created bus object).</p><p>Added in version 246.</p> <p><b>-ECHILD</b></p>
<p>The bus object <i>bus</i> was created in a different process.</p><p>Added in version 246.</p> <p><b>-ENODATA</b></p>
<p>The bus object <i>bus</i> has no address configured.</p><p>Added in version 246.</p> <h2>NOTES</h2>
<p>Functions described here are available as a shared library, which can be compiled against and linked to with the <b>libsystemd</b> <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1) file.</p>
<p>All functions listed here are thread-agnostic and only a single thread may operate on a given object at any given time. Different threads may access the same object at different times. Multiple independent objects may be used from different threads in parallel.</p>
<p>The code described here uses <b><a href="/docs/linux/man/3-getenv/">getenv</a></b>(3), which is declared to be not multi-thread-safe. This means that the code calling the functions described here must not call <b><a href="/docs/linux/man/3-setenv/">setenv</a></b>(3) from a parallel thread. It is recommended to only do calls to <b>setenv()</b> from an early phase of the program when no other threads have been started.</p> <h2>HISTORY</h2>
<p><b>sd_bus_set_address()</b>, <b>sd_bus_get_address()</b>, and <b>sd_bus_set_exec()</b> were added in version 246.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>sd-bus</b>(3), <b>sd_bus_new</b>(3), <b>sd_bus_start</b>(3), <b><a href="/docs/linux/man/8-systemd-machined-service/">systemd-machined.service</a></b>(8), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1)</p>
