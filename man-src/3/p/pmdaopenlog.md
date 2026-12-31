---
title: "pmdaopenlog(3)"
name: "pmdaopenlog"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdaopenlog/"
description: "pmdaOpenLog – redirect stderr to a logfile"
---

<p><b>pmdaOpenLog</b> - redirect stderr to a logfile</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>void pmdaOpenLog(pmdaInterface * <i>dispatch</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaOpenLog</b> redirects <i>stderr</i> to the logfile specified in the <i>dispatch</i> structure, set by the previous call to <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) or <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3). The first line of the log file will detail the name of the calling process, the host the process is running on, and the current time. In addition, the log is appended with the exit time of the process by a routine registered with <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3).</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <i><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></i>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b>atexit</b>(2), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) and <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3).</p>
