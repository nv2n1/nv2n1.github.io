---
title: "frr-watchfrr(8)"
name: "frr-watchfrr"
section: "8"
letter: "f"
url: "/docs/linux/man/8-frr-watchfrr/"
description: "frr-watchfrr – a program to monitor the status of FRRouting daemons"
---

<p>frr-watchfrr – a program to monitor the status of FRRouting daemons</p> <h2>SYNOPSIS</h2>
<p>watchfrr [-h] [-v]</p><p>watchfrr [option...] &lt;daemon&gt;...</p><h2>DESCRIPTION</h2>
<p>watchfrr is a watchdog program that monitors the status of supplied frr daemons and tries to restart them in case they become unresponsive or shut down.</p>
<p>To determine whether a daemon is running, it tries to connect to the daemon's VTY UNIX stream socket, and send echo commands to ensure the daemon responds. When the daemon crashes, EOF is received from the socket, so that watchfrr can react immediately.</p>
<p>In order to avoid restarting the daemons in quick succession, you can supply the -m and -M options to set the minimum and maximum delay between the restart commands. The minimum restart delay is recalculated each time a restart is attempted. If the time since the last restart attempt exceeds twice the value of -M, the restart delay is set to the value of -m, otherwise the interval is doubled (but capped at the value of -M).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--dry</b></dt> 
<dd>Run watchfrr in &quot;dry-run&quot; mode, only monitoring the specified daemons but not performing any start/stop/restart actions.</dd>
</dl><dl> 
<dt><b>-d, --daemon</b></dt> 
<dd>Run in daemon mode. When supplied, error messages are sent to Syslog instead of standard output (stdout).</dd>
</dl><dl> 
<dt><b>-S &lt;directory&gt;, --statedir &lt;directory&gt;</b></dt> 
<dd>Set the VTY socket directory (the default value is &quot;/var/run/frr&quot;).</dd>
</dl><dl> 
<dt><b>-N &lt;name&gt;, --pathspace &lt;name&gt;</b></dt> 
<dd>Insert the given name into paths used by the FRR daemons. This is appended to the VTY socket directory and passed to the daemons which also add it to their paths in /etc.</dd>
</dl><dl> 
<dt><b>--netns[=&lt;name&gt;]</b></dt> 
<dd>(Linux only.) Switch network namespaces when starting watchfrr. The name defaults to the value passed with -N (which it should be used in conjunction with.) If the name is not specified, the option has no effect. <p>If the network namespace does not exist, it is created in a manner compatible with iproute2. Network namespaces are not removed by FRR, this must be done with &quot;ip netns delete&quot;.</p> </dd>
</dl><dl> 
<dt><b>-l &lt;level&gt;, --loglevel &lt;level&gt;</b></dt> 
<dd>Set the logging level (the default value is &quot;6&quot;). The value should range from 0 (LOG_EMERG) to 7 (LOG_DEBUG), but higher number can be supplied if extra debugging messages are required.</dd>
</dl><dl> 
<dt><b>--min-restart-interval &lt;number&gt;</b></dt> 
<dd>Set the minimum number of seconds to wait between invocations of the daemon restart commands (the default value is &quot;60&quot;).</dd>
</dl><dl> 
<dt><b>--max-restart-interval &lt;number&gt;</b></dt> 
<dd>Set the maximum number of seconds to wait between invocations of the daemon restart commands (the default value is &quot;600&quot;).</dd>
</dl><dl> 
<dt><b>-i &lt;number&gt;, --interval &lt;number&gt;</b></dt> 
<dd>Set the status polling interval in seconds (the default value is &quot;5&quot;).</dd>
</dl><dl> 
<dt><b>-t &lt;number&gt;, --timeout &lt;number&gt;</b></dt> 
<dd>Set the unresponsiveness timeout in seconds (the default value is &quot;10&quot;).</dd>
</dl><dl> 
<dt><b>-T &lt;number&gt;, --restart-timeout &lt;number&gt;</b></dt> 
<dd>Set the restart (kill) timeout in seconds (the default value is &quot;20&quot;). If any background jobs are still running after this period has elapsed, they will be killed.</dd>
</dl><dl> 
<dt><b>-p &lt;filename&gt;, --pid-file &lt;filename&gt;</b></dt> 
<dd>Set the process identifier filename (the default value is &quot;/var/run/frr/watchfrr.pid&quot;).</dd>
</dl><dl> 
<dt><b>-b &lt;string&gt;, --blank-string &lt;string&gt;</b></dt> 
<dd>When the supplied string is found in any of the command line option arguments (i.e., -r, -s, or -k), replace it with a space. <p>This is an ugly hack to circumvent problems with passing the command line arguments containing embedded spaces.</p> </dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>Display the version information and exit.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display the usage information and exit.</dd>
</dl><p>The following 3 options specify scripts that watchfrr uses to perform start/stop/restart actions. Reasonable default values are built into watchfrr, so the use of these options should no longer be necessary:</p> <dl> 
<dt><b>-s command, --start-command command</b></dt> 
<dd>Supply a Bourne shell command to start a single daemon. The command string should contain the '%s' placeholder to be substituted with the daemon name.</dd>
</dl><dl> 
<dt><b>-k command, --kill-command command</b></dt> 
<dd>Supply a Bourne shell command to stop a single daemon. The command string should contain the '%s' placeholder to be substituted with the daemon name.</dd>
</dl><dl> 
<dt><b>-r command, --restart command</b></dt> 
<dd>Supply a Bourne shell command to restart a single daemon. The command string should contain the '%s' placeholder to be substituted with the daemon name.</dd>
</dl><h2>PREVIOUS OPTIONS</h2>
<p>Prior versions of watchfrr supported some additional options that no longer exist::</p> 
<pre>-a, -A, -e, -R, -z
</pre>
<p>The <b>-a</b>, <b>-A</b> and <b>-R</b> options were used to select alternate monitoring modes that offered different patterns of restarting daemons. The &quot;correct&quot; mode (phased restart) is now the default. The -e and -z options used to disable some monitoring aspects, watchfrr now always has all monitoring features enabled.</p>
<p>Removing these options should result in correct operation, if it does not please file a bug report.</p> <h2>FILES</h2> <dl> 
<dt><b>/usr/lib/frr/watchfrr</b></dt> 
<dd>The default location of the watchfrr binary.</dd> 
<dt><b>/etc/frr/watchfrr.conf</b></dt> 
<dd>The default location of the watchfrr config file.</dd> 
<dt><b>$(PWD)/watchfrr.log</b></dt> 
<dd>If the watchfrr process is configured to output logs to a file, then you will find this file in the directory where you started watchfrr.</dd>
</dl><h2>WARNING</h2>
<p>This man page is intended to be a quick reference for command line options. The definitive document is the info file frr latest or the documentation available on the project website at &lt;https://frrouting.org/&gt;.</p> <h2>DIAGNOSTICS</h2>
<p>The daemon may log to standard output, to a VTY, to a log file, or through syslog to the system logs. FRR supports many debugging options, see the Info file, web docs or source for details.</p> <h2>SEE ALSO</h2>
<p>frr-zebra(8), <a href="/docs/linux/man/1-vtysh/">vtysh</a>(1), frr-ripd(8), frr-ripngd(8), frr-ospfd(8), frr-ospf6d(8), frr-bgpd(8), frr-isisd(8), frr-babeld(8), frr-nhrpd(8), frr-pimd(8), frr-pbrd(8), frr-ldpd(8), frr-eigrpd(8), frr-staticd(8), frr-fabricd(8), frr-vrrpd(8), mtracebis(8) &lt;https://frrouting.org/&gt;</p> <h2>BUGS</h2>
<p>FRR eats bugs for breakfast. If you have food for the maintainers, please email &lt;&lt;dev@lists.frrouting.org&gt;&gt;.</p> <h2>Copyright</h2>
<p>2017, FRR</p>
