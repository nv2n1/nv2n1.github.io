---
title: "pmreconnectcontext(3)"
name: "pmreconnectcontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmreconnectcontext/"
description: "pmReconnectContext – reconnect to a PMAPI context"
---

<p><b>pmReconnectContext</b> - reconnect to a PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmReconnectContext(int <i>handle</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>As a consequence of network, host or Performance Metrics Collector Daemon (PMCD) failures, an application's connection to a PMCD may be established and then subsequently lost.</p>
<p>The routine <b>pmReconnectContext</b> allows an application to request that the context identified by <i>handle</i> should be re-established, provided the associated metrics source is accessible.</p>
<p>When the source of metrics associated with the context <i>handle</i> is <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), then to avoid flooding the system with reconnect requests, <b>pmReconnectContext</b> will only attempt a reconnection after a suitable delay from the previous unsuccessful attempt to reconnect this context. This imposed restriction on the reconnect re-try time interval uses an exponential back-off so that the initial delay is 5 seconds after the first unsuccessful attempt, then 10 seconds, then 20 seconds, then 40 seconds and then 80 seconds thereafter.</p>
<p>The environment variable <b>PMCD_RECONNECT_TIMEOUT</b> may be used to redefine the back-off intervals, see <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
<p>Calling <b>pmReconnectContext</b> with a handle identifying a currently connected <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) context will cause the connection to be broken before any reconnection is attempted.</p>
<p>If <i>handle</i> identifies a context associated with an archive source of metrics, <b>pmReconnectContext</b> returns without delay.</p>
<p>If the reconnection succeeds, <b>pmReconnectContext</b> returns <i>handle</i>.</p>
<p>As a side-effect of reconnecting, any derived metrics that have previously been defined using <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) or <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3) will be re-processed and re-bound to the available metrics from the reconnected source. The support of dynamic definition for derived metrics provides one use case where <b>pmReconnectContext</b> may be called even if the connection to the metrics source has not been lost.</p>
<p>Note that even in the case of a successful reconnection, <b>pmReconnectContext</b> does not change the current Performance Metrics Application Programming Interface (PMAPI) context, so <i>handle</i> remains valid.</p>
<p>When attempting to connect to a remote <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on a machine that is booting, <b>pmReconnectContext</b> could potentially block for a long time until the remote machine finishes its initialization. <b>pmReconnectContext</b> will abort and return an error if the connection has not been established after some specified interval has elapsed. The default interval is 5 seconds. This may be modified by setting <b>PMCD_CONNECT_TIMEOUT</b> in the environment to a real number of seconds for the desired timeout. This is most useful in cases where the remote host is at the end of a slow network, requiring longer latencies to establish the connection correctly.</p> <h2>CAVEAT</h2>
<p>Applications that use <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) should exercise caution because the static fields in <i>struct hostent</i> may not be preserved across some <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) calls. In particular, <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmreconnectcontext/">pmReconnectContext</a></b>(3) both may call <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3) internally.</p> <h2>DIAGNOSTICS</h2>
<p><b>PM_ERR_NOCONTEXT</b></p>
<dl> 
 
<dd><i>handle</i> does not identify a valid PMAPI context</dd>
</dl>
<p><b>-ETIMEDOUT</b></p>
<dl> 
 
<dd>The re-try time has not elapsed, or the reconnection is attempted and fails.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PMCD_CONNECT_TIMEOUT</b></dt> 
<dd>Timeout period (in seconds) for <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) connection attempts.</dd> 
<dt><b>PMCD_RECONNECT_TIMEOUT</b></dt> 
<dd>Redefines the back-off intervals - refer to <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) and <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3).</p>
