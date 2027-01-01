---
title: "lttng-health-check(3)"
name: "lttng-health-check"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lttng-health-check/"
description: "lttng_health_check – Monitor health of the session daemon"
---

<p><b>DEPRECATED</b></p><h2>NAME</h2>
<p>lttng_health_check - Monitor health of the session daemon</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lttng/lttng.h&gt;
int lttng_health_check(enum lttng_health_component c);</code></pre><p>Link with -llttng-ctl.</p><h2>DESCRIPTION</h2>
<p>The <b>lttng_health_check</b>() is used to check the session daemon health for either a specific component <b>c</b> or for all of them. Each component represent a subsystem of the session daemon. Those components are set with health counters that are atomically incremented once reached. An even value indicates progress in the execution of the component. An odd value means that the code has entered a blocking state which is not a poll(7) wait period.</p>
<p>A bad health is defined by a fatal error code path reached or any IPC used in the session daemon that was blocked for more than 20 seconds (default timeout). The condition for this bad health to be detected is that one or many of the counters are odd.</p>
<p>The health check mechanism of the session daemon can only be reached through the health socket which is a different one from the command and the application socket. An isolated thread serves this socket and only computes the health counters across the code when asked by the lttng control library (using this call). This subsystem is highly unlikely to fail due to its simplicity.</p>
<p>The <b>c</b> argument can be one of the following values:</p>
<dl> 
<dt><b>LTTNG_HEALTH_CMD</b></dt> 
<dd>Command subsystem which handles user commands coming from the liblttng-ctl or the <b><a href="/docs/linux/man/1-lttng/">lttng</a>(1)</b> command line interface.</dd> 
<dt><b>LTTNG_HEALTH_APP_MANAGE</b></dt> 
<dd>The session daemon manages application socket in order to route client command and check if they get closed which indicates the application shutdown.</dd> 
<dt><b>LTTNG_HEALTH_APP_REG</b></dt> 
<dd>The application registration mechanism is an important and vital part of for user space tracing. Upon startup, applications instrumented with <b><a href="/docs/linux/man/3-lttng-ust/">lttng-ust</a>(3)</b> try to register to the session daemon through this subsystem.</dd> 
<dt><b>LTTNG_HEALTH_KERNEL</b></dt> 
<dd>Monitor the Kernel tracer streams and main channel of communication (/proc/lttng). If this component malfunction, the Kernel tracer is not usable anymore by lttng-tools.</dd> 
<dt><b>LTTNG_HEALTH_CONSUMER</b></dt> 
<dd>The session daemon can spawn up to <b>three</b> consumer daemon for kernel, user space 32 and 64 bit. This subsystem monitors the consumer daemon(s). A bad health state means that the consumer(s) are not usable anymore hence likely making tracing not usable.</dd> 
<dt><b>LTTNG_HEALTH_ALL</b></dt> 
<dd>Check all components. If only one of them is in a bad state, a health check error is returned.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>Return 0 if the health is OK, or 1 is it's in a bad state. A return code of -1 indicates that the control library was not able to connect to the session daemon health socket.</p>
 <h2>LIMITATIONS</h2>
<p>For the LTTNG_HEALTH_CONSUMER, you can not know which consumer daemon has failed but only that either the consumer subsystem has failed or that a lttng-consumerd died.</p>
 <h2>AUTHORS</h2>
<p>lttng-health-check was originally written by David Goulet and is currently maintained by Jérémie Galarneau &lt;jeremie.galarneau@efficios.com&gt;.</p>
