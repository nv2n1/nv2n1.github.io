---
title: "chronyd(8)"
name: "chronyd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chronyd/"
description: "chronyd – chrony daemon"
---

<p>chronyd – chrony daemon</p> <h2>SYNOPSIS</h2>
<pre><code>chronyd [OPTION]... [DIRECTIVE]...</code></pre><h2>DESCRIPTION</h2>
<p><b>chronyd</b> is a daemon for synchronisation of the system clock. It can synchronise the clock with NTP servers, reference clocks (e.g. a GPS receiver), and manual input using wristwatch and keyboard via <b>chronyc</b>. It can also operate as an NTPv4 (RFC 5905) server and peer to provide a time service to other computers in the network.</p>
<p>If no configuration directives are specified on the command line, <b>chronyd</b> will read them from a configuration file. The compiled-in default location of the file is <i>/etc/chrony/chrony.conf</i>.</p>
<p>Informational messages, warnings, and errors will be logged to syslog.</p> <h2>OPTIONS</h2>
<p><b>-4</b></p>
<p>With this option hostnames will be resolved only to IPv4 addresses and only IPv4 sockets will be created.</p>
<p><b>-6</b></p>
<p>With this option hostnames will be resolved only to IPv6 addresses and only IPv6 sockets will be created.</p>
<p><b>-f</b> <i>file</i></p>
<p>This option can be used to specify an alternate location for the configuration file. The compiled-in default value is <i>/etc/chrony/chrony.conf</i>.</p>
<p><b>-n</b></p>
<p>When run in this mode, the program will not detach itself from the terminal.</p>
<p><b>-d</b></p>
<p>When run in this mode, the program will not detach itself from the terminal, and all messages will be written to the terminal instead of syslog. If <b>chronyd</b> was compiled with enabled support for debugging, this option can be used twice to enable debug messages.</p>
<p><b>-l</b> <i>file</i></p>
<p>This option enables writing of log messages to a file instead of syslog or the terminal.</p>
<p><b>-L</b> <i>level</i></p>
<p>This option specifies the minimum severity level of messages to be written to the log file, syslog, or terminal. The following levels can be specified: -1 (debug, if compiled with enabled support for debugging), 0 (informational), 1 (warning), 2 (non-fatal error), and 3 (fatal error). The default value is 0.</p>
<p><b>-p</b></p>
<p>When run in this mode, <b>chronyd</b> will print the configuration and exit. It will not detach from the terminal. This option can be used to verify the syntax of the configuration and get the whole configuration, even if it is split into multiple files and read by the <b>include</b> or <b>confdir</b> directive.</p>
<p><b>-q</b></p>
<p>When run in this mode, <b>chronyd</b> will set the system clock once and exit. It will not detach from the terminal.</p>
<p><b>-Q</b></p>
<p>This option is similar to the <b>-q</b> option, except it only prints the offset without making any corrections of the clock and disables server ports to allow <b>chronyd</b> to be started without root privileges, assuming the configuration does not have any directives which would require them (e.g. <b>refclock</b>, <b>hwtimestamp</b>, <b>rtcfile</b>, etc).</p>
<p><b>-r</b></p>
<p>This option will try to reload and then delete files containing sample histories for each of the servers and reference clocks being used. The files are expected to be in the directory specified by the <b>dumpdir</b> directive in the configuration file. This option is useful if you want to stop and restart <b>chronyd</b> briefly for any reason, e.g. to install a new version. However, it should be used only on systems where the kernel can maintain clock compensation whilst not under <b>chronyd</b>'s control (i.e. Linux, FreeBSD, NetBSD, illumos, and macOS 10.13 or later).</p>
<p><b>-R</b></p>
<p>When this option is used, the <b>initstepslew</b> directive and the <b>makestep</b> directive used with a positive limit will be ignored. This option is useful when restarting <b>chronyd</b> and can be used in conjunction with the <b>-r</b> option.</p>
<p><b>-s</b></p>
<p>This option will set the system clock from the computer’s real-time clock (RTC) or to the last modification time of the file specified by the <b>driftfile</b> directive. Real-time clocks are supported only on Linux.</p><p>If used in conjunction with the <b>-r</b> flag, <b>chronyd</b> will attempt to preserve the old samples after setting the system clock from the RTC. This can be used to allow <b>chronyd</b> to perform long term averaging of the gain or loss rate across system reboots, and is useful for systems with intermittent access to network that are shut down when not in use. For this to work well, it relies on <b>chronyd</b> having been able to determine accurate statistics for the difference between the RTC and system clock last time the computer was on.</p>
<p>If the last modification time of the drift file is later than both the current time and the RTC time, the system time will be set to it to restore the time when <b>chronyd</b> was previously stopped. This is useful on computers that have no RTC or the RTC is broken (e.g. it has no battery).</p> <p><b>-t</b> <i>timeout</i></p>
<p>This option sets a timeout (in seconds) after which <b>chronyd</b> will exit. If the clock is not synchronised, it will exit with a non-zero status. This is useful with the <b>-q</b> or <b>-Q</b> option to shorten the maximum time waiting for measurements, or with the <b>-r</b> option to limit the time when <b>chronyd</b> is running, but still allow it to adjust the frequency of the system clock.</p>
<p><b>-u</b> <i>user</i></p>
<p>This option sets the name of the system user to which <b>chronyd</b> will switch after start in order to drop root privileges. It overrides the <b>user</b> directive. The compiled-in default value is <i>_chrony</i>.</p><p>On Linux, <b>chronyd</b> needs to be compiled with support for the <b>libcap</b> library. On macOS, FreeBSD, NetBSD, and illumos <b>chronyd</b> forks into two processes. The child process retains root privileges, but can only perform a very limited range of privileged system calls on behalf of the parent.</p> <p><b>-U</b></p>
<p>This option disables a check for root privileges to allow <b>chronyd</b> to be started under a non-root user, assuming the process will have all capabilities (e.g. provided by the service manager) and access to all files, directories, and devices, needed to operate correctly in the specified configuration. Note that different capabilities might be needed with different configurations and different Linux kernel versions. Starting <b>chronyd</b> under a non-root user is not recommended when the configuration is not known, or at least limited to specific directives.</p>
<p><b>-F</b> <i>level</i></p>
<p>This option configures system call filters loaded by <b>chronyd</b> processes if it was compiled with support for the Linux secure computing (seccomp) facility. Three levels are defined: 0, 1, 2. The filters are disabled at level 0. At levels 1 and 2, <b>chronyd</b> will be killed if it makes a system call which is blocked by the filters. The level can be specified as a negative number to trigger the SIGSYS signal instead of SIGKILL, which can be useful for debugging. The default value is 0.</p><p>At level 1, the filters allow only selected system calls that are normally expected to be made by <b>chronyd</b>. Other system calls are blocked. This level is recommended only if it is known to work on the version of the system where <b>chrony</b> is installed. The filters need to allow also system calls made by libraries that <b>chronyd</b> is using (e.g. libc), but different versions or implementations of the libraries might make different system calls. If the filters are missing a system call, <b>chronyd</b> could be killed even in normal operation.</p>
<p>At level 2, the filters block only a small number of specific system calls (e.g. fork and exec). This approach should avoid false positives, but the protection of the system against a compromised <b>chronyd</b> process is much more limited.</p>
<p>The filters cannot be enabled with the <b>mailonchange</b> directive.</p> <p><b>-P</b> <i>priority</i></p>
<p>On Linux, FreeBSD, NetBSD, and illumos this option will select the SCHED_FIFO real-time scheduler at the specified priority (which must be between 0 and 100). On macOS, this option must have either a value of 0 to disable the thread time constraint policy or 1 for the policy to be enabled. Other systems do not support this option. The default value is 0.</p>
<p><b>-m</b></p>
<p>This option will lock <b>chronyd</b> into RAM so that it will never be paged out. This mode is only supported on Linux, FreeBSD, NetBSD, and illumos.</p>
<p><b>-x</b></p>
<p>This option disables the control of the system clock. <b>chronyd</b> will not try to make any adjustments of the clock. It will assume the clock is free running and still track its offset and frequency relative to the estimated true time. This option allows <b>chronyd</b> to be started without the capability to adjust or set the system clock (e.g. in some containers) to operate as an NTP server.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>With this option <b>chronyd</b> will print version number to the terminal and exit.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>With this option <b>chronyd</b> will print a help message to the terminal and exit.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>LISTEN_FDS</b></p>
<p>On Linux systems, the systemd service manager may pass file descriptors for pre-initialised sockets to <b>chronyd</b>. The service manager allocates and binds the file descriptors, and passes a copy to each spawned instance of the service. This allows for zero-downtime service restarts as the sockets buffer client requests until the service is able to handle them. The service manager sets the LISTEN_FDS environment variable to the number of passed file descriptors.</p>
<p><b>NOTIFY_SOCKET</b></p>
<p>The systemd service manager sets this variable for services of the <b>notify</b> type. <b>chronyd</b> sends a message to this socket when it it is fully initialised and ready to accept commands (e.g. from <b>chronyc</b>), with the clock already set if using the <b>-s</b> option or <b>initstepslew</b> directive. It is an alternative to the <b>forking</b> service type, which does not need the PID file. <b>chronyd</b> needs to be started with the <b>-n</b> or <b>-d</b> option to not fork.</p> <h2>FILES</h2>
<p><i>/etc/chrony/chrony.conf</i></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chronyc/">chronyc</a>(1)</b>, <b><a href="/docs/linux/man/5-chrony-conf/">chrony.conf</a>(5)</b></p> <h2>BUGS</h2>
<p>For instructions on how to report bugs, please visit <i></i> &lt;https://chrony-project.org/&gt;.</p> <h2>AUTHORS</h2>
<p>chrony was written by Richard Curnow, Miroslav Lichvar, and others.</p>
