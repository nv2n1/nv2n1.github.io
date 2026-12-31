---
title: "remctl_noop(3)"
name: "remctl_noop"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_noop/"
description: "remctl_noop – Send a NOOP message to a remctl server"
---

<p>remctl_noop – Send a NOOP message to a remctl server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
int remctl_noop(struct remctl *r);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_noop()</b> sends a NOOP message to a remctl server and reads the expected NOOP response. This is primarily used to keep a connection to a remctl server alive, such as through a firewall with a session timeout, while waiting to issue further commands.</p>
<p>The NOOP message requires protocol version 3 support in the server, so the caller should be prepared for this function to fail, indicating that the connection could not be kept alive and possibly that it was closed by the server. In this case, the client will need to explicitly reopen the connection with <b>remctl_open()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_noop()</b> returns true on success and false on failure. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message. In addition to network errors, this function may fail if the server doesn't support protocol version 3.</p> <h2>COMPATIBILITY</h2>
<p>This interface was added in version 3.0.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2011, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_command/">remctl_command</a></b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
