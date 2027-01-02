---
title: "bridge-stp(8)"
name: "bridge-stp"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bridge-stp/"
description: "bridge-stp – kernel helper script that drives mstpd for Linux bridges"
---

<p><code>bridge-stp</code> – kernel helper script that drives mstpd for Linux bridges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>bridge-stp</code></td> <td><var>bridge</var> <code>start</code> | <code>stop</code></td> </tr>
</table><table> <tr> <td><code>bridge-stp</code></td> <td><code>restart</code> | <code>restart_config</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bridge-stp</code> is the kernel STP helper script for mstpd(8). The Linux kernel runs /usr/sbin/bridge-stp <var>bridge</var> <code>start</code> when STP is enabled on a bridge (via <code>brctl stp</code> <var>bridge</var> <code>on</code> or <code>ip link set</code> <var>bridge</var> <code>type bridge stp_state 1</code>), and /usr/sbin/bridge-stp <var>bridge</var> <code>stop</code> when STP is disabled. If the script exits <code>0</code>, the kernel switches the bridge into <i>user_stp</i> mode and lets mstpd(8) drive port states; if it exits non-zero, the kernel falls back to its built-in STP implementation.</p>
<p>On <code>start</code>, <code>bridge-stp</code> verifies that the bridge is listed in <var>MSTP_BRIDGES</var>, spawns mstpd(8) if it is not already running, and asynchronously calls <code>mstpctl addbridge</code> <var>bridge</var>. On <code>stop</code>, it removes the bridge from the daemon and terminates mstpd(8) if no other bridges are still using it.</p>
<p><code>bridge-stp</code> must not be invoked directly with the <code>start</code> or <code>stop</code> arguments (the kernel does that); calling them by hand can deadlock the bridge code, because this script is forbidden from making bridge configuration changes (via <code>brctl</code>, <code>ifconfig</code>, <code>ip</code>, /sys/...) on the kernel-driven code paths.</p>
<p>The <code>restart</code> and <code>restart_config</code> forms are intended for direct use by the administrator and are also exposed under shorter names:</p>
<dl> 
<dt>mstp_restart(8)</dt> 
<dd>equivalent to <code>bridge-stp</code> <code>restart</code>.</dd> 
<dt>/usr/lib/mstpctl-utils/mstpctl_restart_config</dt> 
<dd>equivalent to <code>bridge-stp</code> <code>restart_config</code>.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><var>bridge</var> <code>start</code></dt> 
<dd>Called by the kernel when user-space STP is enabled on <var>bridge</var>. Starts mstpd(8) if necessary and attaches <var>bridge</var> to it.</dd> 
<dt><var>bridge</var> <code>stop</code></dt> 
<dd>Called by the kernel when user-space STP is disabled on <var>bridge</var>. Detaches <var>bridge</var> from mstpd(8) and stops the daemon if it is no longer needed.</dd> 
<dt><code>restart</code></dt> 
<dd>Stop mstpd(8) if it is running, start a fresh instance, then re-add and reconfigure every bridge that is currently in user_stp mode and listed in <var>MSTP_BRIDGES</var>.</dd> 
<dt><code>restart_config</code></dt> 
<dd>Re-add and reconfigure every bridge that is currently in user_stp mode and listed in <var>MSTP_BRIDGES</var>, without restarting mstpd(8). Use after editing per-bridge configuration.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><code>bridge-stp</code> sources /etc/bridge-stp.conf on every invocation. The following shell variables are recognised:</p>
<dl> 
<dt><var>MANAGE_MSTPD</var></dt> 
<dd><code>y</code> (the default) to let <code>bridge-stp</code> start and stop mstpd(8) on demand; <code>n</code> to require that mstpd(8) already be running.</dd> 
<dt><var>MSTPD_ARGS</var></dt> 
<dd>Extra arguments passed to mstpd(8) when it is started, e.g. <code>-v 2</code>.</dd> 
<dt><var>MSTP_BRIDGES</var></dt> 
<dd>Space-separated list of bridges for which MSTP should replace the kernel's built-in STP. If empty (the default), every bridge is eligible.</dd> 
<dt><var>LOGGER</var></dt> 
<dd>Command used to log error messages. Default: <code>logger -t bridge-stp -s</code>. Set to the empty string to log only to standard error.</dd> 
<dt><var>config_cmd</var></dt> 
<dd>Per-bridge configuration command invoked by <code>restart</code> and <code>restart_config</code> as <code>$config_cmd</code> <var>bridge</var>. Defaults to /usr/lib/mstpctl-utils/mstp_config_bridge.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/usr/sbin/bridge-stp</dt> 
<dd>The script itself. The kernel invokes it as /sbin/bridge-stp, which on Debian resolves to this path via the /sbin → /usr/sbin compatibility symlink.</dd> 
<dt>/etc/bridge-stp.conf</dt> 
<dd>Configuration file.</dd> 
<dt>/sys/class/net/<var>bridge</var>/bridge/stp_state</dt> 
<dd>Per-bridge STP state used to decide whether a bridge is currently in user_stp mode (value <code>2</code>).</dd> 
<dt>/var/run/mstpd.pid</dt> 
<dd>PID file written by mstpd(8).</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><code>0</code></dt> 
<dd>Success.</dd> 
<dt><code>1</code></dt> 
<dd>Bad usage, missing root privileges, or <var>bridge</var> is not a bridge.</dd> 
<dt><code>2</code></dt> 
<dd>mstpctl(8) or mstpd(8) binaries are missing or not executable.</dd> 
<dt><code>3</code></dt> 
<dd>mstpd(8) or mstpctl(8) failed.</dd> 
<dt><code>10</code></dt> 
<dd><var>bridge</var> is not listed in <var>MSTP_BRIDGES</var> and was therefore ignored (returned only on <code>start</code>).</dd>
</dl> <h2>EXAMPLES</h2>
<p>Hand a specific bridge over to mstpd(8):</p>
<p><code># ip link set br0 type bridge stp_state 1</code></p>
<p>Reload per-bridge configuration without restarting the daemon:</p>
<p><code># bridge-stp restart_config</code></p>
<p>Restart mstpd(8) and reconfigure every bridge using it:</p>
<p><code># mstp_restart</code></p> <h2>SEE ALSO</h2>
<p>mstpctl-utils-interfaces(5), <a href="/docs/linux/man/8-brctl/">brctl</a>(8), <a href="/docs/linux/man/8-ip/">ip</a>(8), mstp_restart(8), mstpctl(8), mstpd(8)</p> <h2>AUTHORS</h2>
<p><code>bridge-stp</code> ships as part of mstpd(8), written by Vitalii Demianets &lt;<a href="mailto:dvitasgs@gmail.com">dvitasgs@gmail.com</a>&gt; and others.</p>
<p>This manual page was written by Nadzeya Hutsko &lt;<a href="mailto:nadzeya@debian.org">nadzeya@debian.org</a>&gt;</p>
