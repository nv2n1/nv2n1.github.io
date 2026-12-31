---

title: "pcp-ipcs(1)"
name: "pcp-ipcs"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-ipcs/"
description: "pcp-ipcs – provide information on IPC facilities"
---

<p><b>pcp-ipcs</b> - provide information on IPC facilities</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] ipcs [-luV?] [output-format]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-ipcs</b> provides information on the inter-process communication facilities for which the calling process has read access.</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-ipcs</b> are:</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version information and exit.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display the usage message and exit.</dd>
</dl> <h3>Output formats</h3>
<dl> 
<dt><b>-l</b>, <b>--limits</b></dt> 
<dd>Show resource limits.</dd> 
<dt><b>-u</b>, <b>--summary</b></dt> 
<dd>Show status summary.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-ipcmk/">ipcmk</a></b>(1), <b><a href="/docs/linux/man/1-ipcrm/">ipcrm</a></b>(1), <b><a href="/docs/linux/man/2-msgrcv/">msgrcv</a></b>(2), <b><a href="/docs/linux/man/2-msgsnd/">msgsnd</a></b>(2), <b><a href="/docs/linux/man/2-semget/">semget</a></b>(2), <b><a href="/docs/linux/man/2-semop/">semop</a></b>(2), <b><a href="/docs/linux/man/2-shmat/">shmat</a></b>(2), <b><a href="/docs/linux/man/2-shmdt/">shmdt</a></b>(2) and <b><a href="/docs/linux/man/2-shmget/">shmget</a></b>(2).</p>
