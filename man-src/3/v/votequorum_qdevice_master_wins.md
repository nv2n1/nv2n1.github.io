---
title: "votequorum_qdevice_master_wins(3)"
name: "votequorum_qdevice_master_wins"
section: "3"
letter: "v"
url: "/docs/linux/man/3-votequorum_qdevice_master_wins/"
description: "votequorum_qdevice_master_wins – Sets or clears quorum device master_wins flag"
---

<p>votequorum_qdevice_master_wins – Sets or clears quorum device master_wins flag</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/votequorum.h&gt;
int votequorum_qdevice_master_wins(votequorum_handle_t handle const char name, unsigned int allow);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>votequorum_qdevice_master_wins</b> informs votequorum whether or not the currently registered qdevice subsystem supports 'master_wins' mode (default 0). This mode allows the qdevice to effectively take over the quorum calculations of votequorum. Any node with an active qdevice that also has master_wins set becomes quorate regardless of the node votes of the cluster. It is left up to the qdevice subsystem itself (not part of votequorum) to communicate across the nodes or otherwise provide some system of deciding which nodes will be part of the quorate cluster, if any. eg They may be the set of nodes that has access to a quorum disk. <br/> <b>name</b> The name of the currently registered quorum device on this node. This must match the existing name known to votequorum. <br/> <b>allow</b> 0 (the default) means that master_wins is not active on this node. 1 means that master_wins is active on this node.</p> <h2>RETURN VALUE</h2>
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
<p><b>votequorum_overview</b>(3), <b><a href="/docs/linux/man/3-votequorum_initialize/">votequorum_initialize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_finalize/">votequorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_getinfo/">votequorum_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstart/">votequorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstop/">votequorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_fd_get/">votequorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_dispatch/">votequorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_set/">votequorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_get/">votequorum_context_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setexpected/">votequorum_setexpected</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setvotes/">votequorum_setvotes</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_qdevice_register/">votequorum_qdevice_register</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_qdevice_poll/">votequorum_qdevice_poll</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_qdevice_update/">votequorum_qdevice_update</a></b>(3),</p>
