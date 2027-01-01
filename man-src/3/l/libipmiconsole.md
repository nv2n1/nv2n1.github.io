---

title: "libipmiconsole(3)"
name: "libipmiconsole"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libipmiconsole/"
description: "libipmiconsole – IPMI SOL library"
---

<p>libipmiconsole – IPMI SOL library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ipmiconsole.h&gt;
int ipmiconsole_engine_init(unsigned int thread_count, unsigned int debug_flags);
int ipmiconsole_engine_submit(ipmiconsole_ctx_t c, Ipmiconsole_callback callback, void *callback_arg);
int ipmiconsole_engine_submit_block(ipmiconsole_ctx_t c);
void ipmiconsole_engine_teardown(int cleanup_sol_sessions);
ipmiconsole_ctx_t ipmiconsole_ctx_create(char *hostname, struct ipmiconsole_ipmi_config *ipmi_config, struct ipmiconsole_protocol_config *protocol_config);
int ipmiconsole_ctx_errnum(ipmiconsole_ctx_t c);
char *ipmiconsole_ctx_strerror(int errnum);
ipmiconsole_ctx_status_t ipmiconsole_ctx_status(ipmiconsole_ctx_t c);
int ipmiconsole_ctx_fd(ipmiconsole_ctx_t c);
int ipmiconsole_ctx_generate_break(ipmiconsole_ctx_t c);
int ipmiconsole_ctx_destroy(ipmiconsole_ctx_t c);</code></pre><h2>DESCRIPTION</h2>
<p><b>Libipmiconsole</b> implements a high level serial-over-lan (SOL) API for remote console access. It can be used to establish and manage multiple IPMI 2.0 SOL sessions. The goal of this library is to abstract away all of the underlying IPMI/SOL details away from the user into a relatively simple file descriptor interface. Alternate default configuration value can be set for <b>libipmiconsole</b> via the libipmiconsole.conf file. See <b><a href="/docs/linux/man/5-libipmiconsole-conf/">libipmiconsole.conf</a>(5)</b> for more information.</p> <h2>FILES</h2>
<p>/usr/include/ipmiconsole.h /etc/freeipmi//libipmiconsole.conf</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2006-2007 The Regents of the University of California.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-libipmiconsole-conf/">libipmiconsole.conf</a>(5), <a href="/docs/linux/man/8-ipmiconsole/">ipmiconsole</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
