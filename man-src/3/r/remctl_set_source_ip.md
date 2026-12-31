---
title: "remctl_set_source_ip(3)"
name: "remctl_set_source_ip"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_set_source_ip/"
description: "remctl_set_source_ip – Set source IP for remctl client connections"
---

<p>remctl_set_source_ip – Set source IP for remctl client connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
int remctl_set_source_ip(struct remctl *r, const char *source);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_set_source_ip()</b> sets the source IP address for subsequent calls to <b>remctl_open()</b> on the same struct remctl object. Call this function before <b>remctl_open()</b> if remctl client connections need to come from a specific source IP.</p>
<p>The <i>source</i> parameter may be an IPv4 or IPv6 address (assuming the host supports IPv6).</p>
<p>Be aware that if you set an IPv4 source address and then attempt to connect to an IPv6 address or IPv6-only host, or if you set an IPv6 address and then attempt to connect to an IPv4 address or IPv4-only host, you will get a connection failure error from <b>remctl_open()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_set_source_ip()</b> returns true on success and false on failure. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message.</p> <h2>COMPATIBILITY</h2>
<p>This interface was added in version 3.0.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
