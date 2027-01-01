---
title: "ares_reinit(3)"
name: "ares_reinit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_reinit/"
description: "ares_reinit – ReInitialize a resolver channel from system configuration."
---

<p>ares_reinit – ReInitialize a resolver channel from system configuration.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_reinit(ares_channel_t *channel)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_reinit(3)</b> function re-reads the system configuration and safely applies the configuration to the existing channel. System configuration will never override user-provided settings such as provided via <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a>(3)</b> or <b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a>(3)</b>.</p>
<p>Any existing queries will be automatically requeued if the server they are currently assigned to is removed from the system configuration.</p>
<p>This function may cause additional file descriptors to be created, and existing ones to be destroyed if server configuration has changed.</p>
<p>0d safety, will spawn a background thread to read the configuration and apply it. It is crucial that developers use the <b>ARES_OPT_SOCK_STATE_CB</b> or <b>ARES_OPT_EVENT_THREAD</b> so that notifications of changes are alerted. If using <b><a href="/docs/linux/man/3-ares_getsock/">ares_getsock</a>(3)</b> or <b><a href="/docs/linux/man/3-ares_fds/">ares_fds</a>(3)</b>, no notification is possible which could cause a stall.</p>
 <h2>RETURN VALUES</h2>
<p><i>ares_reinit(3)</i> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>Initialization succeeded.</dd> 
<dt><b>ARES_EFILE</b></dt> 
<dd>A configuration file could not be read.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>The process's available memory was exhausted.  </dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.22.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_init/">ares_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_init_options/">ares_init_options</a></b>(3), <b><a href="/docs/linux/man/3-ares_destroy/">ares_destroy</a></b>(3), <b><a href="/docs/linux/man/3-ares_dup/">ares_dup</a></b>(3), <b><a href="/docs/linux/man/3-ares_library_init/">ares_library_init</a></b>(3), <b><a href="/docs/linux/man/3-ares_set_servers/">ares_set_servers</a></b>(3), <b>ares_threadsafety</b>(3)</p>
