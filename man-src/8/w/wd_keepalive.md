---
title: "wd_keepalive(8)"
name: "wd_keepalive"
section: "8"
letter: "w"
url: "/docs/linux/man/8-wd_keepalive/"
description: "wd_keepalive – a simplified software watchdog daemon"
---

<p>wd_keepalive – a simplified software watchdog daemon</p> <h2>SYNOPSIS</h2>
<pre><code>wd_keepalive [-c filename|--config-file filename]</code></pre><h2>DESCRIPTION</h2>
<p>This is a simplified version of the <b>watchdog</b> daemon. Unlike the full watchdog, this daemon run no tests and only serves to keep the hardware timer refreshed. Typically this is used on system start-up to provide protection before the services that the full version tests are running, and on shutdown to continue the refresh while those services are stopped.</p>
<p>If configured so it only opens <i>/dev/watchdog</i>, and keeps writing to it often enough to keep the kernel from resetting, at least once per minute. Each write delays the reboot time another minute. After a minute of inactivity the watchdog hardware will cause a reset. In the case of the software watchdog the ability to reboot will depend on the state of the machines and interrupts.</p>
<p>The wd_keepalive daemon can be stopped without causing a reboot if the device <i>/dev/watchdog</i> is closed correctly, unless your kernel is compiled with the <i>CONFIG_WATCHDOG_NOWAYOUT</i> option enabled.</p>
<p>Under high system load <b>wd_keepalive</b> might be swapped out of memory and may fail to make it back in in time. Under these circumstances the Linux kernel will reset the machine. To make sure you won't get unnecessary reboots make sure you have the variable <i>realtime</i> set to <i>yes</i> in the configuration file <i>watchdog.conf</i>. This adds real time support to <b>wd_keepalive</b>: it will lock itself into memory and there should be no problem even under the highest of loads.</p>
<p>On system running out of memory the kernel will try to free enough memory by killing process. The <b>wd_keepalive</b> daemon itself is exempted from this so-called out-of-memory killer.</p> <h2>OPTIONS</h2>
<p>Available command line options are the following:</p>
<dl> 
<dt><b>-c</b> <i>config-file</i>, <b>--config-file</b> <i>config-file</i></dt> 
<dd>Use <i>config-file</i> as the configuration file instead of the default <i>/etc/watchdog.conf</i>.</dd> 
<dt><b>-X</b> <i>num</i>, <b>--loop-exit</b> <i>num</i></dt> 
<dd>Run for 'num' loops then exit as if SIG_TERM was received. Intended for test/debug (e.g. using <b>valgrind</b> for checking memory access). If the daemon exits on a loop counter and you have the <i>CONFIG_WATCHDOG_NOWAYOUT</i> option compiled for the kernel or device-driver then an unplanned reboot will follow - be warned!</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/dev/watchdog</i></dt> 
<dd>The watchdog device.</dd> 
<dt><i>/var/run/wd_keepalive.pid</i></dt> 
<dd>The pid file of the running <b>wd_keepalive</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-watchdog-conf/">watchdog.conf</a></b>(5)</p>
<dl> 
<dt><b><a href="/docs/linux/man/8-watchdog/">watchdog</a></b>(8)</dt> 

</dl>
