---

title: "libssh2_session_flag(3)"
name: "libssh2_session_flag"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libssh2_session_flag/"
description: "libssh2_session_flag – TODO"
---

<p>libssh2_session_flag – TODO</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libssh2.h&gt;
int
libssh2_session_flag(LIBSSH2_SESSION *session, int flag, int value);</code></pre><h2>DESCRIPTION</h2>
<p>Set options for the created session. <i>flag</i> is the option to set, while <i>value</i> is typically set to 1 or 0 to enable or disable the option.</p> <h2>FLAGS</h2>
<dl> 
<dt>LIBSSH2_FLAG_SIGPIPE</dt> 
<dd>If set, libssh2 will not attempt to block SIGPIPEs but will let them trigger from the underlying socket layer.</dd> 
<dt>LIBSSH2_FLAG_COMPRESS</dt> 
<dd>If set - before the connection negotiation is performed - libssh2 will try to negotiate compression enabling for this connection. By default libssh2 will not attempt to use compression.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns regular libssh2 error code.</p> <h2>AVAILABILITY</h2>
<p>This function has existed since the age of dawn. LIBSSH2_FLAG_COMPRESS was added in version 1.2.8.</p>
