---
title: "remctl_new(3)"
name: "remctl_new"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_new/"
description: "remctl_new – Create a new remctl client"
---

<p>remctl_new – Create a new remctl client</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
struct remctl *remctl_new(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_new()</b> creates a new remctl client. The resulting remctl struct is opaque from the perspective of the caller, but should be the first argument to all subsequent calls into the remctl API. Normally, the next call after <b>remctl_new()</b> would be <b>remctl_open()</b> to connect to a remote server.</p>
<p>The resulting struct should be freed by calling <b>remctl_close()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_new()</b> returns a pointer to an opaque remctl struct on success and NULL on failure. If it returns NULL, errno will be set to an appropriate error code (normally ENOMEM).</p> <h2>COMPATIBILITY</h2>
<p>This interface has been provided by the remctl client library since its initial release in version 2.0.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2009, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_command/">remctl_command</a></b>(3), <b>remctl_commandv</b>(3), <b><a href="/docs/linux/man/3-remctl_output/">remctl_output</a></b>(3), <b><a href="/docs/linux/man/3-remctl_close/">remctl_close</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
