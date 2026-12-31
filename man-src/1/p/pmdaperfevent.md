---

title: "pmdaperfevent(1)"
name: "pmdaperfevent"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdaperfevent/"
description: "pmdaperfevent – hardware performance counter performance metrics domain agent (PMDA)"
---

<p><b>pmdaperfevent</b> - hardware performance counter performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/perfevent/pmdaperfevent [-d domain] [-l logfile] [-U username] [-i port] [-p] [-u socket] [-6]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdaperfevent</b> is a Performance Metrics Domain Agent (PMDA) that configures and reads the hardware performance counters using the Linux kernel perf_event API.</p>
<p>The <b>perfevent</b> PMDA exports metrics for hardware performance counters that are configurable from the Linux kernel perf_event API. The PMDA uses the libpfm4 library to access the hardware performance counters so any counters that are supported in libpfm4 should be available. Also included is the ability to read the Intel RAPL counters via direct MSR access. The PMDA supports automatically loading different counters for each hardware architecture. A single configuration file is used to specify the desired counters for each hardware performance monitoring unit (PMU). The configuration file allows different counters to be programmed on different CPUs and supports round-robin assignment of uncore counters needed for some AMD chips.</p>
<p>The PMDA also counts for events exposed in the kernel via /sys/bus/event_source/devices directory. The PMU device name and the event name must be mentioned in the configuration file. Otherwise, the metric won't be available to monitor through this PMDA.</p>
<p>The PMDA configures the counters to count events in both user and kernel mode. This means that the hardware counters are unavailable to use by normal unprivileged user applications when they are in use by the PMDA. The PMDA provides a mechanism to temporarily disable the system-wide counters in order to allow normal users to be able to use the counters if they wish. See <b><a href="/docs/linux/man/1-perfalloc/">perfalloc</a></b>(1) for details.</p>
<p>Note that <b>pmdaperfevent</b> is affected by the value of the <i>kernel.perf_event_paranoid</i> setting, which can be adjusted by <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8).</p>
<p>A brief description of the <b>pmdaperfevent</b> command line options follows:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>perfevent.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdaperfevent</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-U</b></dt> 
<dd>User account under which to run the agent. The default is the privileged &quot;root&quot; account.</dd> 
<dt><b>-i</b></dt> 
<dd>listen on given port number for connection from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)</dd> 
<dt><b>-p</b></dt> 
<dd>communicate with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) via stdin/stdout</dd> 
<dt><b>-u</b></dt> 
<dd>expect <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) to connect on given unix domain socket</dd> 
<dt><b>-6</b></dt> 
<dd>expect <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) to connect on given ipv6 port (number or name)</dd>
</dl> <h2>INSTALLATION</h2>
<p>The <b>perfevent</b> PMDA is not activated by default To install the PMDA, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/perfevent
# ./Install
</pre>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/perfevent
# ./Remove
</pre>
<p><b>pmdaperfevent</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The Install and Remove scripts notify <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when the agent is installed or removed.</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdaperfevent</b></dd> 
<dt><b>$PCP_PMDAS_DIR/perfevent/perfevent.conf</b></dt> 
<dd>default configuration file for the PMDA. See <b><a href="/docs/linux/man/5-perfevent-conf/">perfevent.conf</a></b>(5) for detailed information.</dd> 
<dt><b>$PCP_PMDAS_DIR/perfevent/help</b></dt> 
<dd>default help text file for the perfevent metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/perfevent/Install</b></dt> 
<dd>installation script for the <b>pmdaperfevent</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/perfevent/Remove</b></dt> 
<dd>undo installation script for the <b>pmdaperfevent</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/perfevent.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdaperfevent</b></dd>
</dl> <h2>UPGRADING</h2>
<p>Some metric names have changed starting in version 3.10.8 to better conform to PMNS conventions. <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1) can be used to update old archives. A helper utility, <b>$PCP_PMDAS_DIR/perfevent/perfevent-makerewrite.pl</b> will generate a config file that is suitable for use with <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1) to update the metric names in existing archives.</p> <h2>BUGS</h2>
<p>Each event is placed in its own group and there is no way to group related events together so they are guaranteed to be simultaneously active. A workaround for this is to ensure that the number of configured events is less than or equal to the number of available hardware counters. This means that the events will not be time-multiplexed by the kernel and will be simultaneously active.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perfalloc/">perfalloc</a></b>(1), <b><a href="/docs/linux/man/5-perfevent-conf/">perfevent.conf</a></b>(5), <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmlogrewrite/">pmlogrewrite</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/8-sysctl/">sysctl</a></b>(8).</p>
