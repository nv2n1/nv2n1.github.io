---
title: "__pmConnectLogger(3)"
name: "__pmconnectlogger"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmconnectlogger/"
description: "__pmConnectLogger – connect to a performance metrics logger control port"
---

<p><b>__pmConnectLogger</b> - connect to a performance metrics logger control port</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmConnectLogger(const char *<i>hostname</i>, int <i>pid</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Each instance of the Performance Co-Pilot (PCP) archive creation program <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) supports a control port on which <b>__pmControlLog</b>(3) requests are received, and responses sent. Optionally, the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance may be designated the ``primary'' logger.</p>
<p><b>__pmConnectLogger</b> may be used to establish a control port connection to the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance identified by process id <i>pid</i> on the host <i>hostname</i>.</p>
<p>One special case is supported; for the reserved <i>pid</i> value of <b>PM_LOG_PRIMARY_PORT</b> the requested connection is to the control port for the ``primary'' logger, whatever its process id might be.</p>
<p>On success, <b>__pmConnectLogger</b> returns a non-negative integer, that is a file descriptor that may be used in subsequent communication with the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance, e.g. for <b>__pmControlLog</b>(3).</p>
<p>As the control port to <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) is not multiplexed, applications using <b>__pmConnectLogger</b> should use <b><a href="/docs/linux/man/2-close/">close</a></b>(2) to terminate the connection to <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) as soon as they have finished communicating.</p>
<p>If the application connects, and the <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance subsequently terminates, e.g. because the associated <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) instance is terminated, the application will have to explicitly re-establish connection to a re-started <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance by calling <b>__pmConnectLogger</b> again.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_PERMISSION</b></dt> 
<dd>no permission to connect to the specified <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance</dd> 
<dt><b>-ECONNREFUSED</b></dt> 
<dd>the designated <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1) instance does not exist</dd> 
<dt><b>-EADDRINUSE</b></dt> 
<dd>the requested control port is already in use</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlc/">pmlc</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>__pmControlLog</b>(3).</p>
