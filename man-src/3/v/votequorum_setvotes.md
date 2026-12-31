---
title: "votequorum_setvotes(3)"
name: "votequorum_setvotes"
section: "3"
letter: "v"
url: "/docs/linux/man/3-votequorum_setvotes/"
description: "votequorum_setvotes – Sets the number of votes for a node"
---

<p>votequorum_setvotes – Sets the number of votes for a node</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/votequorum.h&gt;
int votequorum_setexpected(votequorum_handle_t handle, unsigned int nodeid, int votes);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>votequorum_setvotes</b> is used to change the number of votes that a node has. Note that it is not possible, using this function, to change the number of node votes such that the cluster goes inquorate.</p> <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise an error is returned.</p> <h2>ERRORS</h2>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
 <h2>SEE ALSO</h2>
<p><b>votequorum_overview</b>(3), <b><a href="/docs/linux/man/3-votequorum_initialize/">votequorum_initialize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_finalize/">votequorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_getinfo/">votequorum_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstart/">votequorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstop/">votequorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_fd_get/">votequorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_dispatch/">votequorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_set/">votequorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_get/">votequorum_context_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setexpected/">votequorum_setexpected</a></b>(3)</p>
