---
title: "remctl_close(3)"
name: "remctl_close"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_close/"
description: "remctl_close – Close a remctl connection and free the client object"
---

<p>remctl_close – Close a remctl connection and free the client object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
void remctl_close(struct remctl *r);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_close()</b> cleanly closes any connection to a remote server created via <b>remctl_open()</b> for the given client object and then frees the object created by <b>remctl_new()</b>. It should be called when the caller is finished with a remctl client object to avoid resource leaks. Following the call to <b>remctl_close()</b>, the <i>r</i> pointer to the remctl client object is no longer valid.</p>
<p><b>remctl_close()</b> is always successful, even if it is unable to send a clean protocol quit command to the remote server.</p> <h2>COMPATIBILITY</h2>
<p>This interface has been provided by the remctl client library since its initial release in version 2.0.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2009, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
