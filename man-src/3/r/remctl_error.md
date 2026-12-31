---
title: "remctl_error(3)"
name: "remctl_error"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_error/"
description: "remctl_error – Retrieve the error from a failed remctl operation"
---

<p>remctl_error – Retrieve the error from a failed remctl operation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
const char *remctl_error(struct remctl *r);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_error()</b> returns the error from a previously failed remctl operation. Its only argument is a remctl struct as returned by <b>remctl_new()</b>. If the previous remctl operation was successful, returns the constant string &quot;No error&quot;.</p>
<p>The caller may not modify the returned string. The string may even be stored in read-only memory and attempting to modify it may cause a memory fault. The returned pointer will be invalidated by the next call to any remctl API function with the same client object, other than <b>remctl_error()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_error()</b> returns either the previous error or the constant string &quot;No error&quot;. It will never return NULL.</p> <h2>COMPATIBILITY</h2>
<p>This interface has been provided by the remctl client library since its initial release in version 2.0.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2009, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_command/">remctl_command</a></b>(3), <b>remctl_commandv</b>(3), <b><a href="/docs/linux/man/3-remctl_output/">remctl_output</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
