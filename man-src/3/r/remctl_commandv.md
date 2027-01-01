---
title: "remctl_commandv(3)"
name: "remctl_commandv"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remctl_commandv/"
description: "remctl_command, remctl_commandv – Send a command to a remctl server"
---

<p>remctl_command, remctl_commandv – Send a command to a remctl server</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;remctl.h&gt;
int remctl_command(struct remctl *r, const char **command);
#include &lt;sys/uio.h&gt;
int remctl_commandv(struct remctl *r, const struct iovec *iov,
size_t count);</code></pre><h2>DESCRIPTION</h2>
<p><b>remctl_command()</b> and <b>remctl_commandv()</b> send a command to a remote remctl server. The remctl client object <i>r</i>, created with <b>remctl_new()</b>, should have previously been passed to <b>remctl_open()</b> to open a connection to the server.</p>
<p><b>remctl_command()</b> takes the command as a NULL-terminated array of NUL-terminated strings (the same layout as an argv array). This function is most convenient when passing simple text commands.</p>
<p><b>remctl_commandv()</b> takes the command as an array of iovec structs of length <i>count</i>. This function is most convenient when passing arbitrary data to the command, since the iovec struct takes a pointer and a length for each chunk of data. See <b><a href="/docs/linux/man/2-writev/">writev</a></b>(2) for the layout of the iovec struct.</p>
<p>To control the network timeout for sending the command, see the <b><a href="/docs/linux/man/3-remctl_set_timeout/">remctl_set_timeout</a></b>(3) function.</p>
<p>After calling one of these functions, call <b>remctl_output()</b> to get the results of the command.</p> <h2>RETURN VALUE</h2>
<p><b>remctl_command()</b> and <b>remctl_commandv()</b> return true on success and false on failure. On failure, the caller should call <b>remctl_error()</b> to retrieve the error message.</p> <h2>COMPATIBILITY</h2>
<p>These interfaces have been provided by the remctl client library since its initial release in version 2.0.</p> <h2>AUTHOR</h2>
<p>Russ Allbery &lt;eagle@eyrie.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2007, 2009, 2014 The Board of Trustees of the Leland Stanford Junior University</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
<p>SPDX-License-Identifier: FSFAP</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-remctl_new/">remctl_new</a></b>(3), <b><a href="/docs/linux/man/3-remctl_open/">remctl_open</a></b>(3), <b><a href="/docs/linux/man/3-remctl_output/">remctl_output</a></b>(3), <b><a href="/docs/linux/man/3-remctl_error/">remctl_error</a></b>(3)</p>
<p>The current version of the remctl library and complete details of the remctl protocol are available from its web page at &lt;https://www.eyrie.org/~eagle/software/remctl/&gt;.</p>
