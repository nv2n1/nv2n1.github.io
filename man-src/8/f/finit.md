---
title: "finit(8)"
name: "finit"
section: "8"
letter: "f"
url: "/docs/linux/man/8-finit/"
description: "finit – Fast init for Linux systems"
---

<p><code>finit</code> – Fast init for Linux systems</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/sbin/finit --</code></td> <td>[debug] [quiet] [rescue | recover] [single | S] [panic=SEC] [loglevel=&lt;0-7&gt;] [fsck.mode=[auto,skip,force]] [fsck.repair=[no,yes,preen]] [finit.debug=&lt;true,false&gt;] [finit.fstab=/path/to/fstab] [finit.cond=foo[,bar[,baz]]] [finit.config=/path/to/finit.conf] [finit.status_style=&lt;classic,modern&gt;] [finit.status=&lt;on,off&gt;]</td> </tr>
</table><table> <tr> <td><code>/sbin/telinit</code></td> <td>[<code>-hv</code>] [q | Q | s | S | 0-9]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Fast init for Linux systems. Reverse engineered from the EeePC fastinit, 10+ years ago by Claudio Matsuoka, &quot;gaps filled with frog DNA ...&quot;. Focus is on small and embedded systems, although Finit is fully usable on server and desktop systems as well.</p> <h2>OPTIONS</h2>
<p>When <b>not</b> started as PID 1, <code>finit</code> behaves like <code>telinit</code>, following classic UNIX command line syntax. The options are:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Show built-in help text.</dd> 
<dt><code>-v</code></dt> 
<dd>Show program version.</dd>
</dl> <p>More options are implemented for SysV init support, but are ignored.</p> <h2>ARGUMENTS</h2>
<p>When <b>not</b> started as PID 1, <code>finit</code>, or <code>telinit</code>, take these arguments:</p>
 <dl> 
<dt>q | Q</dt> 
<dd>Reload configuration, same as <code>initctl reload</code>.</dd> 
<dt>0 - 9</dt> 
<dd>Go to runlevel N, same as <code>initctl reload N</code>.</dd> 
<dt>s | S</dt> 
<dd>Go to single user mode, runlevel 1.</dd>
</dl> <h2>FEATURES</h2>
<ul> <li>Runlevels, defined per service</li> <li>One-shot tasks, services (daemons), or SysV init start/stop scripts</li> <li>Runparts and /etc/rc.local support</li> <li>Process supervision similar to systemd(8)</li> <li>Sourcing environment files</li> <li>Conditions for network/process/custom dependencies</li> <li>Process readiness notification for synchronizing system startup as well as reconfiguration at runtime. Natively PID files are used, but systemd <code>sd_notify()</code> and s6 notification is also supported.</li> <li>Limited support for <a href="/docs/linux/man/5-tmpfiles-d/">tmpfiles.d</a>(5), no aging, attributes, or subvolumes</li> <li>Pre/Post script actions</li> <li>Tooling to enable/disable services</li> <li>Built-in getty</li> <li>Built-in watchdog, with support for hand-over to <a href="https://troglobit.com/watchdogd.html">watchdogd</a></li> <li>Built-in support for Debian/BusyBox /etc/network/interfaces</li> <li>Cgroups v2, both configuration and monitoring in `initctl top`</li> <li>Plugin support for customization</li> <li>Proper rescue mode with bundled `sulogin` for protected maintenance shell</li>
</ul> <h2>BOOTPARAM</h2>
<p><code>finit</code> support the following command line parameters to alter the behavior at boot. Notice the <code>--</code> separator needed to tell the kernel which paramters should be given to PID 1. For more information on this, and available kernel command line options, see <a href="/docs/linux/man/7-bootparam/">bootparam</a>(7).</p> <dl> 
<dt><code>debug</code></dt> 
<dd>Enable kernel debug. Debug messages are printed to the console until Finit starts up, unless <code>loglevel=7</code> (below) is used.</dd> 
<dt><code>fsck.mode=&lt;auto,force,skip&gt;</code></dt> 
<dd>Defaults to <code>auto</code>, unless Finit is built with <code>configure --enable-fastboot</code>, in which case the default is <code>skip</code>.</dd> 
<dt><code>fsck.repair=&lt;preen,yes,no&gt;</code></dt> 
<dd>Defaults to <code>preen</code>, unless Finit is built with <code>configure --enable-fsckfix</code>, in which case the default is <code>yes</code>. This configure option also sets <code>fsck.mode=force</code>, unless fastboot is also enabled. I.e., <code>configure --enable-fastboot</code> build option overrides the <code>fsck.mode</code> default value.</dd> 
<dt><code>finit.cond=foo[,bar[,baz]]</code></dt> 
<dd>set <code>&lt;boot/foo&gt;</code> condition, optionally multiple conditions can be set using the same option, separated with a comma. Alternatively, multiple <code>foo.cond=arg</code> can be given. Each will result in a <code>&lt;boot/arg&gt;</code> condition being set to control the rest of the system bootstrap. <p>Very useful for selecting different boot modes, e.g. manufacturing test, firmware upgrade, or rescue mode.</p> <p><b>Note:</b> <code>&lt;boot/...&gt;</code> conditions cannot be cleared with <code>initctl</code>!</p> </dd> 
<dt><code>finit.config=/path/to/alternative/finit.conf</code></dt> 
<dd>override the compile-time bootstrap config file, default:  Useful when starting up in various rescue mode, factory, or production test setups. Use the top-level configuration file directive <code>rcsd</code> <var>/path/to/finit.d</var> to override the default rcS.d directory.</dd> 
<dt><code>finit.debug</code></dt> 
<dd>Enable Finit debug messages on system console and log. Sometimes useful when doing board bringup. Before the system log daemon has started, Finit use the kernel ring buffer, /dev/kmsg.</dd> 
<dt><code>finit.fstab=/path/to/fstab.alt</code></dt> 
<dd>Tell <code>finit</code> to use an alternate <code>fstab</code> to mount the file system from. Remember, this file must be on the <code>root=...</code> file system provided to Finit from the kernel. If this file is missing, <code>finit</code> falls back to its built-in default, which can be changed at build time using the <code>--with-fstab=/path/to/footab</code> configure option. It is even possible to completely disable the built-in using <code>--without-fstab</code>, meaning <code>finit</code> <b>must</b> be started with the <code>finit.fstab</code> option. <p>Should <code>finit</code> discover that there is no fstab file available, including the fallback, it triggers the same failure mode as when <code>fsck</code> fails, starting <a href="/docs/linux/man/8-sulogin/">sulogin</a>(8), if that is availble. When <code>sulogin</code> is missing, or when the user exits from <code>sulogin</code>, the system is rebooted.</p> <p>Default fstab, unless changed at build-time: /etc/fstab</p> </dd> 
<dt><code>finit.status=&lt;on,off&gt;</code></dt> 
<dd>Control finit boot progress, including banner. This used to be called <code>finit.show_status</code>, which still works but is deprecated.</dd> 
<dt><code>finit.status_style=&lt;classic,modern&gt;</code></dt> 
<dd>Set Finit boot progress style, when enabled.</dd> 
<dt><code>loglevel=&lt;0-7&gt;</code></dt> 
<dd>set the kernel's log level, which is more granular than <code>debug</code>. Also, when <code>loglevel=7</code>, Finit will <i>not disable</i> kernel logs to the console. This is very useful when debugging the kernel at system bring-up. Since <code>loglevel=7</code> is the same as <code>debug</code> this means you have to use <code>quiet</code> for a quiet boot, until sysklogd takes over logging of kernel events.</dd> 
<dt><code>panic=SEC</code></dt> 
<dd>By default the kernel does not reboot after a kernel panic. This setting will cause a kernel reboot after <var>SEC</var> seconds.</dd> 
<dt><code>quiet</code></dt> 
<dd>Suppress kernel logging to console, except for warnings and errors. Also, see <code>loglevel</code> and <code>quiet</code> above.</dd> 
<dt><code>rescue</code> | <code>recover</code></dt> 
<dd>Start rescue/maintenance mode. If your system comes with the bundled <code>sulogin</code> program (Finit, or from util-linux/Busybox), you will be given a root login to a maintenance shell. However, if <code>sulogin</code> is missing, the file /lib/finit/rescue.conf is read and the system booted in a limited fallback mode. See finit.conf(5) for more information.</dd> 
<dt><code>single</code> | <code>S</code></dt> 
<dd>Single user mode, runlevel 1, in Finit. Useful to debug problems with the regular runlevel. All services and TTYs in <code>[1]</code> will be started, e.g., a <code>tty [1] @console nologin</code> configuration presents you with a root console without login. <p><b>Note:</b> by definition, single user mode does not have networking enabled. This is also true for runlevel 1.</p> </dd>
</dl> <h2>BOOTING</h2>
<p>Before laucnhing services, the system needs to be bootstrapped. This involves mounting all filesystems (not already mounted by an initramfs) in /etc/fstab, or any alternate fstab file provided on the Finit command line using <code>finit.fstab</code>, ensuring that necessary filesystems like: /dev, /proc, /sys, and /run are available and can provide the system with the services required.</p>
<p>With that out of the way, a set of plugins take over:</p> <dl> 
<dt><code>bootmisc.so</code></dt> 
<dd>Cleans up stale files from previous boots and default directories are created in tmpfs filesystems</dd> 
<dt><code>modprobe.so</code></dt> 
<dd>Probes kernel modules required by the system</dd> 
<dt><code>procps.so</code></dt> 
<dd>Set kernel variables from /etc/sysctl.conf et al</dd>
</dl> <p>When the plugins are done, finit reads /etc/finit.conf and all other enabled services in /etc/finit.d/*. First all services, run/tasks in runlevel S (bootStrap) are started, When all run/tasks have completed, Finit changes to the configured runlevel (default 2), Processes are started in parallel, in dependency order according to their conditions.</p>
<p>When all services and run/tasks have been started, the console progress is disabled and all configured getty services are started.</p> <h2>CONDITIONS</h2>
<p>The condition subysystem in Finit was initially created to track PID files of daemons. If service/task B requires service A to have started, Finit waits for the PID file of service A to be created/updated before it starts service B. Conversely, if service A is stopped and its PID file removed, service B is also stopped.</p>
<p>The following condition families are available today:</p> <dl> 
<dt><code>net</code></dt> 
<dd>Linux netlink events, e.g. net/route/default, net/eth0/up, and net/et0/running</dd> 
<dt><code>pid</code></dt> 
<dd>PID files based on the service declaration <code>name:id</code>, gives the condition pid/name:id</dd> 
<dt><code>service</code></dt> 
<dd>Tracks run/task/service state stansitions, including readiness. E.g., <code>service/foo/ready</code> can be used as a condition for service <code>bar</code>, provided <code>foo</code> properly signals its readiness to Finit.</dd> 
<dt><code>sys</code></dt> 
<dd>System conditions, e.g. sys/key/ctrlaltdel and sys/pwr/fail</dd> 
<dt><code>usr</code></dt> 
<dd>User conditions, assert and deassert using <code>initctl cond [set|clr] foo</code></dd>
</dl> <h2>SIGNALS</h2>
<p>PID 1 is the only process that by default blocks all signals. Finit allows for the following signals to control operation, but recommends instead using the <a href="/docs/linux/man/8-initctl/">initctl</a>(8) tool.</p>
<dl> 
<dt>HUP</dt> 
<dd>Tell <code>finit</code> to reload its configuration file(s), same as <code>initctl reload</code></dd> 
<dt>USR1</dt> 
<dd>Restart API (<code>initctl</code>) socket.</dd> 
<dt>USR2</dt> 
<dd>Tell <code>finit</code> to perform a system shutdown, same as <code>initctl poweroff</code></dd> 
<dt>TERM</dt> 
<dd>Like SIGUSR2 but performs a reboot, same as <code>initctl reboot</code></dd> 
<dt>INT</dt> 
<dd>Sent from kernel when Ctrl-Alt-Del is pressed (on the console), this asserts the sys/key/ctrlaltdel condition, which can be used to start tasks or services</dd> 
<dt>PWR</dt> 
<dd>Sent from a a power daemon on changes to UPS status, Finit asserts the sys/pwr/fail condition</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/finit.conf</dt> 
<dd>Main configuration file</dd> 
<dt>/etc/finit.d/*.conf</dt> 
<dd>Static service definitions</dd> 
<dt>/etc/finit.d/available/*.conf</dt> 
<dd>Available services</dd> 
<dt>/etc/finit.d/enabled/*.conf</dt> 
<dd>Symlinks from available</dd> 
<dt>/run/finit/</dt> 
<dd>Runtime files, including the condition subsystem</dd>
</dl> <h2>SEE ALSO</h2>
<p>finit.conf(5) <a href="/docs/linux/man/8-initctl/">initctl</a>(8) <a href="/docs/linux/man/5-tmpfiles-d/">tmpfiles.d</a>(5)</p> <h2>AUTHORS</h2>
<p><code>finit</code> was conceived and reverse engineered by Claudio Matsuoka. Since v1.0, maintained by Joachim Wiberg, with contributions by many others.</p>
