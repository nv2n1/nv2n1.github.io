---
title: "nohang(8)"
name: "nohang"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nohang/"
description: "nohang – A sophisticated low memory handler"
---

<p>nohang – A sophisticated low memory handler</p> <h2>SYNOPSIS</h2>
<pre><code>nohang [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>nohang is a highly configurable daemon for Linux which is able to correctly prevent out of memory (OOM) and keep system responsiveness in low memory conditions.</p> <h2>REQUIREMENTS</h2> <h3>For basic usage:</h3>
<dl> 
<dt>•</dt> 
<dd>Linux (&gt;= 3.14, since MemAvailable appeared in /proc/meminfo)</dd> 
<dt>•</dt> 
<dd>Python (&gt;= 3.3)</dd>
</dl> <h3>To respond to PSI metrics (optional):</h3>
<dl> 
<dt>•</dt> 
<dd>Linux (&gt;= 4.20) with CONFIG_PSI=y</dd>
</dl> <h3>To show GUI notifications (optional):</h3>
<dl> 
<dt>•</dt> 
<dd>notification server (most of desktop environments use their own implementations)</dd> 
<dt>•</dt> 
<dd>libnotify (Arch Linux, Fedora, openSUSE) or libnotify-bin (Debian GNU/Linux, Ubuntu)</dd> 
<dt>•</dt> 
<dd>sudo if nohang started with UID=0.</dd>
</dl> <h2>COMMAND-LINE OPTIONS</h2> <h3>-h, --help</h3>
<p>show this help message and exit</p> <h3>-v, --version</h3>
<p>show version of installed package and exit</p> <h3>-m, --memload</h3>
<p>consume memory until 40 MiB (MemAvailable + SwapFree) remain free, and terminate the process</p> <h3>-c CONFIG, --config CONFIG</h3>
<p>path to the config file. This should only be used with one of the following options: --monitor, --tasks, --check</p> <h3>--check</h3>
<p>check and show the configuration and exit. This should only be used with -c/--config CONFIG option</p> <h3>--monitor</h3>
<p>start monitoring. This should only be used with -c/--config CONFIG option</p> <h3>--tasks</h3>
<p>show tasks state and exit. This should only be used with -c/--config CONFIG option</p> <h2>FILES</h2> <h3>:SYSCONFDIR:/nohang/nohang.conf</h3>
<p>path to vanilla nohang configuration file</p> <h3>:SYSCONFDIR:/nohang/nohang-desktop.conf</h3>
<p>path to configuration file with settings optimized for desktop usage</p> <h3>:DATADIR:/nohang/nohang.conf</h3>
<p>path to file with <i>default</i> nohang.conf values</p> <h3>:DATADIR:/nohang/nohang-desktop.conf</h3>
<p>path to file with <i>default</i> nohang-desktop.conf values</p> <h3>/var/log/nohang/nohang.log</h3>
<p>optional log file that stores entries if separate_log=True in the config</p> <h3>/etc/logrotate.d/nohang</h3>
<p>logrotate config file that controls rotation in /var/log/nohang/</p> <h2>nohang.conf vs nohang-desktop.conf</h2>
<dl> 
<dt>•</dt> 
<dd>nohang.conf provides vanilla default settings without PSI checking enabled, without any badness correction and without GUI notifications enabled.</dd> 
<dt>•</dt> 
<dd>nohang-desktop.conf provides default settings optimized for desktop usage.</dd>
</dl> <h2>PROBLEMS</h2>
<p>The next problems can occur with out-of-tree kernels and modules:</p>
<dl> 
<dt>•</dt> 
<dd>The ZFS ARC cache is memory-reclaimable, like the Linux buffer cache. However, in contrast to the buffer cache, it currently does not count to MemAvailable [1]. See also [2] and [3].</dd> 
<dt>•</dt> 
<dd>Linux kernels without CONFIG_CGROUP_CPUACCT=y (linux-ck, for example) provide incorrect PSI metrics, see this thread [4].</dd>
</dl> <h2>HOW TO CONFIGURE</h2>
<p>The program can be configured by editing the config file. The configuration includes the following sections:</p>
<dl> 
<dt>•</dt> 
<dd>Memory levels to respond to as an OOM threat</dd> 
<dt>•</dt> 
<dd>Response on PSI memory metrics</dd> 
<dt>•</dt> 
<dd>The frequency of checking the level of available memory (and CPU usage)</dd> 
<dt>•</dt> 
<dd>The prevention of killing innocent victims</dd> 
<dt>•</dt> 
<dd>Impact on the badness of processes via matching their names, cmdlines and UIDs with regular expressions</dd> 
<dt>•</dt> 
<dd>The execution of a specific command or sending any signal instead of sending the SIGTERM signal</dd> 
<dt>•</dt> 
<dd>GUI notifications:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>notifications of corrective actions taken</dd> 
<dt>•</dt> 
<dd>low memory warnings</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Verbosity</dd> 
<dt>•</dt> 
<dd>Misc</dd>
</dl>
<p>Just read the description of the parameters and edit the values. Restart the daemon to apply the changes.</p> <h2>CHECK CONFIG</h2>
<p>Check the config for errors:</p>
<p>$ nohang --check --config /path/to/config</p> <h2>HOW TO TEST</h2>
<p>The safest way is to run <b>nohang --memload</b>. This causes memory consumption, and the process will exits before OOM occurs. Another way is to run <b>tail /dev/zero</b>. This causes fast memory comsumption and causes OOM at the end. If testing occurs while nohang is running, these processes should be terminated before OOM occurs.</p> <h2>LOGGING</h2>
<p>To view the latest entries in the log (for systemd users):</p>
<p>$ <b>sudo journalctl -eu nohang.service</b></p>
<p>or</p>
<p>$ <b>sudo journalctl -eu nohang-desktop.service</b></p>
<p>You can also enable <b>separate_log</b> in the config to logging in <b>/var/log/nohang/nohang.log</b>.</p> <h2>SIGNALS</h2>
<p>Sending SIGTERM, SIGINT, SIGQUIT or SIGHUP signals to the nohang process causes it displays corrective action stats and exits.</p> <h2>REPORTING BUGS</h2>
<p>Please ask any questions and report bugs at &lt;https://github.com/hakavlad/nohang/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Alexey Avramov &lt;hakavlad@gmail.com&gt;.</p> <h2>HOMEPAGE</h2>
<p>Homepage is &lt;https://github.com/hakavlad/nohang&gt;.</p> <h2>SEE ALSO</h2>
<p>oom-sort(1), psi-top(1), psi2log(1)</p> <h2>NOTES</h2>
<dl> 
<dt>1.</dt> 
<dd>https://github.com/openzfs/zfs/issues/10255</dd> 
<dt>2.</dt> 
<dd>https://github.com/rfjakob/earlyoom/pull/191#issuecomment-622314296</dd> 
<dt>3.</dt> 
<dd>https://github.com/hakavlad/nohang/issues/89</dd> 
<dt>4.</dt> 
<dd>https://github.com/hakavlad/nohang/issues/25#issuecomment-521390412</dd>
</dl>
