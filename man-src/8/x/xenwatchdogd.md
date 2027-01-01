---
title: "xenwatchdogd(8)"
name: "xenwatchdogd"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xenwatchdogd/"
description: "xenwatchdogd – Xen hypercall based watchdog daemon"
---

<p>xenwatchdogd – Xen hypercall based watchdog daemon</p> <h2>SYNOPSIS</h2>
<pre><code>xenwatchdogd [ OPTIONS ] &lt;TIMEOUT&gt; [ &lt;SLEEP&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p><b>xenwatchdogd</b> arms the Xen watchdog timer to <i>TIMEOUT</i> every <i>SLEEP</i> seconds. If the xenwatchdogd process dies or is delayed for more than <i>TIMEOUT</i> seconds, then Xen will take the <b>on_watchdog</b> action specified in the domain configuration (see <b>xl.cfg</b>(5)). If <b>xenwatchdogd</b> is running in dom0, the whole system will reboot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-F</b>, <b>--foreground</b></dt> 
<dd>Run in the foreground. The default behaviour is to daemonize.</dd> 
<dt><b>-x</b>, <b>--safe-exit</b></dt> 
<dd>Disable watchdog on orderly exit. The default behaviour is to arm the watchdog to 300 seconds to allow time for the domain to shutdown. See also the <b>SIGNALS</b> section.</dd> 
<dt><b>timeout</b></dt> 
<dd>The number of seconds to arm the Xen watchdog timer. This must be set to a minimum of two.</dd> 
<dt><b>sleep</b></dt> 
<dd>The number of seconds to sleep in between calls to arm the Xen watchdog timer. This must be at least one second, and less than the <i>timeout</i> value. If not specified, it defaults to half the <i>timeout</i> value.</dd>
</dl> <h2>SIGNALS</h2>
<p><b>SIGUSR1</b> Will cause the program to disarm the watchdog timer and exit, regardless of whether the <b>--safe-exit</b> option was passed.</p> <h2>AUTHOR</h2>
<p>Citrix Ltd and other contributors.</p>
