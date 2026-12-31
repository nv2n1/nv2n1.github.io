---
title: "votequorum_getinfo(3)"
name: "votequorum_getinfo"
section: "3"
letter: "v"
url: "/docs/linux/man/3-votequorum_getinfo/"
description: "votequorum_getinfo – Get information about the VoteQuorum service"
---

<p>votequorum_getinfo – Get information about the VoteQuorum service</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/votequorum.h&gt;
int votequorum_getinfo(votequorum_handle_t *handle, unsigned int nodeid, struct votequorum_info *info);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>votequorum_getinfo</b> function is used to get information about the voting system and its nodes.</p>
<p>The <i>nodeid</i> argument indicates which node information should be stored in the votequorum_info structure.</p>
<p>The votequorum_info structure is defined as follows:</p>

<pre>struct votequorum_info {
        unsigned int node_id;
        unsigned int node_state;
        unsigned int node_votes;
        unsigned int node_expected_votes;
        unsigned int highest_expected;
        unsigned int total_votes;
        unsigned int quorum;
        unsigned int flags;
        unsigned int qdevice_votes;
        char qdevice_name[VOTEQUORUM_QDEVICE_MAX_NAME_LEN];
};
</pre><p>The node_state is defined as:</p><pre>#define VOTEQUORUM_NODESTATE_MEMBER     1
#define VOTEQUORUM_NODESTATE_DEAD       2
#define VOTEQUORUM_NODESTATE_LEAVING    3
</pre><p>The flags are defined as:</p><pre>#define VOTEQUORUM_INFO_TWONODE                 1
#define VOTEQUORUM_INFO_QUORATE                 2
#define VOTEQUORUM_INFO_WAIT_FOR_ALL            4
#define VOTEQUORUM_INFO_LAST_MAN_STANDING       8
#define VOTEQUORUM_INFO_AUTO_TIE_BREAKER       16
#define VOTEQUORUM_INFO_ALLOW_DOWNSCALE        32
#define VOTEQUORUM_INFO_QDEVICE_REGISTERED     64
#define VOTEQUORUM_INFO_QDEVICE_ALIVE         128
#define VOTEQUORUM_INFO_QDEVICE_CAST_VOTE     256
#define VOTEQUORUM_INFO_QDEVICE_MASTER_WINS   512
</pre>
<p>The members starting node_ hold information specific to the requested nodeid, the other are general to the voting system.</p> <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful, otherwise a generic error is returned.</p> <h2>ERRORS</h2>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
 <h2>SEE ALSO</h2>
<p><b>votequorum_overview</b>(3), <b><a href="/docs/linux/man/3-votequorum_initialize/">votequorum_initialize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_finalize/">votequorum_finalize</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstart/">votequorum_trackstart</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_trackstop/">votequorum_trackstop</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_fd_get/">votequorum_fd_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_dispatch/">votequorum_dispatch</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_set/">votequorum_context_set</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_context_get/">votequorum_context_get</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setexpected/">votequorum_setexpected</a></b>(3), <b><a href="/docs/linux/man/3-votequorum_setvotes/">votequorum_setvotes</a></b>(3)</p>
