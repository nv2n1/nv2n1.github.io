---
title: "pmdaconnect(3)"
name: "pmdaconnect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdaconnect/"
description: "pmdaConnect – establish a connection between a daemon PMDA and PMCD"
---

<p><b>pmdaConnect</b> - establish a connection between a daemon PMDA and PMCD</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>void pmdaConnect(pmdaInterface *<i>dispatch</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaConnect</b> initializes an IPC channel between a <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) and the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) process on the local host. The type of the connection is dependent on the <i>e_io</i> field of the <b>pmdaExt</b> structure:</p>
<dl> 
<dt><b>pmdaPipe</b></dt> 
<dd>Use <b>stdin</b>/<b>stdout</b> to communicate; assumes this is a pipe created by <b>pmcd</b> before the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) was launched.</dd> 
<dt><b>pmdaInet</b></dt> 
<dd>Assume <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) will establish a connection to an IPv4 internet domain socket set up by the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3). The name or number of the port must be specified in the <i>e_sockname</i> or <i>e_port</i> fields of the <b>pmdaExt</b> structure, respectively.</dd> 
<dt><b>pmdaIPv6</b></dt> 
<dd>Assume <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) will establish a connection to an IPv6 internet domain socket set up by the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3). The name or number of the port must be specified in the <i>e_sockname</i> or <i>e_port</i> fields of the <b>pmdaExt</b> structure, respectively.</dd> 
<dt><b>pmdaUnix</b></dt> 
<dd>Assume <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) will establish a connection to a unix domain socket set up by the <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3). The port number must be specified in the <i>e_port</i> field of the <b>pmdaExt structure.</b></dd> 
<dt><b>pmdaUnknown</b></dt> 
<dd>The initial value of <i>e_io</i> which defaults to using <b>stdin</b>/<b>stdout</b>.</dd>
</dl>
<p>The relevant <b>pmdaExt</b> fields are initialized by <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) and set by <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3) or <b>pmdaGetOptions</b>(3) so most PMDAs should not need to access or modify them.</p>
<p>Traditionally most PMDAs have called <b>pmdaConnect</b> after calls to <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b>pmdaGetOptions</b>(3) (or <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3)) and <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3). If the PMDA requires significant processing at startup to identify the available metrics and/or instance domains before <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3) can be called, then it risks timing out during the handshake protocol that starts as soon as <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) launches the PMDA and does not conclude until <b>pmdaConnect</b> is called. In this case, it is advisable to move the <b>pmdaConnect</b> call, so that it comes <i>after</i> the call to <b>pmdaGetOptions</b>(3) (or <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3)) and <i>before</i> the call to <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3).</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaConnect</b> will log the type of connection made to <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) if the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) debugging option <b>libpmda</b> has been set in the global debugging specification, as described in <b>pmSetDebug</b>(3).</p>
<p>If an error occurs that is unrecoverable, <i>dispatch-&gt;status</i> is set to a value less than 0, otherwise it is zero or positive.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdagetopt/">pmdaGetOpt</a></b>(3), <b>pmdaGetOptions</b>(3) and <b><a href="/docs/linux/man/3-pmdainit/">pmdaInit</a></b>(3).</p>
