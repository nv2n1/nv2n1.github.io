---
title: "remctl_set_timeout(3)"
name: "remctl_set_timeout"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_set_timeout/"
description: "remctl_set_timeout – Set timeout for subsequent remctl client operations"
---

<p>remctl_set_timeout – Set timeout for subsequent remctl client operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
int remctl_set_timeout(struct remctl *r, time_t timeout);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_set_timeout()</b> sets the timeout for connections and commands to <i>timeout</i>, which should be an integer number of seconds. <i>timeout</i> may be 0 to clear a timeout that was previously set and restore the default behavior of having no timeout. All subsequent operations on the given struct remctl argument will be subject to this timeout, including <b>remctl_open()</b> if called prior to calling <b>remctl_open()</b>.</p>
<p>The timeout is a timeout on network activity from the server, not on a complete operation. So, for example, a timeout of ten seconds just requires that the server send some data every ten seconds. If the server sends only tiny amounts of data at a time, the complete operation could take much longer than ten seconds without triggering the timeout.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_set_timeout()</b> returns true on success and false on failure. The only failure case is if <i>timeout</i> is negative. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message.</p> <h2>COMPATIBILITY</h2>
<p>This interface was added in version 3.1.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2012, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_command/">remctl_command</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_output/">remctl_output</a></b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
