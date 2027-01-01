---
title: "__pmServerNotifyServiceManagerStopping(3)"
name: "__pmservernotifyservicemanagerstopping"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmservernotifyservicemanagerstopping/"
description: "__pmServerNotifyServiceManagerReady, __pmServerNotifyServiceManagerStopping – notify service start and stop"
---

<p><b>__pmServerNotifyServiceManagerReady</b>, <b>__pmServerNotifyServiceManagerStopping</b> - notify service start and stop</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmServerNotifyServiceManagerReady(pid_t <i>mainpid</i>); <br/> int __pmServerNotifyServiceManagerStopping(pid_t <i>mainpid</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p>Within the libraries and applications of the Performance Co-Pilot (PCP) these routines provide a convenient and portable interface to service manager APIs, such as <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3).</p>
<p>PCP service daemons should call <b>__pmServerNotifyServiceManagerReady</b> immediately prior to entering their main loop, regardless of whether or not they have forked or daemonised. This will notify the service manager (if any, depending on the platform) that the daemon service has started, and that the main process to be tracked is <b>mainpid</b>.</p>
<p>Similarly when shutting down, service daemons should call <b>__pmServerNotifyServiceManagerStopping</b> to notify the service manager (if any) that the tracked process of the service has returned from it's main loop and is about to shut down.</p>
<p>These routines are intended to be portable and thus no conditional code should be needed for any service daemon on any platform.</p> <h2>DIAGNOSTICS</h2>
<p>These functions will print diagnostics to the <b>stderr</b> stream if <b>pmDebugOptions.services</b> is set.</p> <h2>RETURN CODE</h2>
<p>If successful, <b>__pmServerNotifyServiceManagerReady</b> returns a positive integer that depends on the platform service manager. In the case of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), the return code is from <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3). If the platform supports <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) but the <b>NOTIFY_SOCKET</b> environment variable is not set (as may be the case if the server program is started manually rather than by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1)), the return code will be <b>PM_ERR_GENERIC</b> which will normally be ignored but a diagnostic will be printed if <b>pmDebugOptions.services</b> is set. On platforms that have no service manager, the return code will be <b>PM_ERR_NYI</b>. For backward compatibility on these platforms, the return code should be ignored.</p>
