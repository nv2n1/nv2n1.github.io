---

title: "pmdadm(1)"
name: "pmdadm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdadm/"
description: "pmdadm – Device Mapper PMDA"
---

<p><b>pmdadm</b> - Device Mapper PMDA</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/dm/pmdadm [-D debug]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdadm</b> is a Performance Metrics Domain Agent (PMDA) which exports metric values for Device Mapper on the local system.</p>
<p>This PMDA collects its data through the <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8) utility and the dmstats API and requires that the program is installed in order to function. In addition, at least one statistics region must be created using the <b><a href="/docs/linux/man/8-dmstats/">dmstats</a></b>(8) utility in order to get basic counter values. See below for examples.</p>
<p>Note that device-mapper statistics collection is not enabled by default and is not persistent across reboots (unless a system administrator has configured something to run in <b>rc.local</b> or equivalent). This is because there are overheads associated with statistics collection. In addition, the <b>pmdadm</b> PMDA does not automatically enable any statistics collection because it may not be the only consumer of the data.</p> <h2>INSTALLATION</h2>
<p>Install the DM PMDA by using the Install script as root:</p>
 <pre># cd $PCP_PMDAS_DIR/dm
# ./Install</pre> <p>To uninstall, the following must be done as root:</p>
 <pre># cd $PCP_PMDAS_DIR/dm
# ./Remove</pre> <p><b>pmdadm</b> is launched by <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and should never be executed directly. The <b>Install</b> and <b>Remove</b> scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>CONFIGURATION</h2>
<p>This PMDA uses the dmstats API (the userspace device-mapper support library) to capture device-mapper performance data. <br/> Using this PMDA, users need the userspace device-mapper support library (libdevmapper) and the userspace command line tool <b><a href="/docs/linux/man/8-dmstats/">dmstats</a></b>(8). Before device-mapper metrics will be available for PCP, statistics regions have to be created. For example, to enable basic statistics for all local device-mapper logical devices, use the following command:</p>

<pre># dmstats create --alldevices
</pre>
<p>To create statistics regions with specified histogram boundaries, use the following:</p>

<pre># dmstats create --alldevices --bounds <i>histogram_boundaries</i>
</pre>
<p>Specify the boundaries of a latency histogram to be tracked for the region as a comma separated list of latency values. Latency values are given in nanoseconds. An optional unit suffix of <b>ns</b>, <b>us</b>, <b>ms</b>, or <b>s</b> may be given after each value to specify units of nanoseconds, microseconds, miliseconds or seconds respectively. For example,</p>

<pre># dmstats create --alldevices --bounds 10us,30us,50us,70us,90us
</pre>
<p>Further details and more complex examples can be found in <b><a href="/docs/linux/man/8-dmstats/">dmstats</a></b>(8).</p> <h2>METRICS</h2>
<dl> 
<dt><b>Basic Counters</b></dt> 
<dd>Basic counters provide access to the raw counter data from the kernel, allowing further processing to be carried out by another program. <br/> The Kernel provides thirteen separate counters for each statistics area. The first eleven of these match the counters provided in /proc/diskstats or /sys/block/*/*/stat. The final pair provide separate counters for read and write time.</dd>
</dl> <dl> 
<dt><b>dmstats.read</b></dt> 
<dd>Count of reads completed this interval per device-mapper device.</dd> 
<dt><b>dmstats.reads_merged</b></dt> 
<dd>Count of reads merged this interval per device-mapper device.</dd> 
<dt><b>dmstats.read_bytes</b></dt> 
<dd>Count of kbytes read this interval per device-mapper device.</dd> 
<dt><b>dmstats.reads_time</b></dt> 
<dd>Accumulated duration of all read requests per device-mapper device.</dd> 
<dt><b>dmstats.write</b></dt> 
<dd>Count of writes completed this interval per device-mapper device.</dd> 
<dt><b>dmstats.writes_merged</b></dt> 
<dd>Count of writes completed this interval per device-mapper device.</dd> 
<dt><b>dmstats.write_bytes</b></dt> 
<dd>Count of kbytes write this interval per device-mapper device.</dd> 
<dt><b>dmstats.writes_time</b></dt> 
<dd>Accumulated duration of all write requests per device-mapper device.</dd> 
<dt><b>dmstats.in_progress</b></dt> 
<dd>Count of requests currently in progress per device-mapper device.</dd> 
<dt><b>dmstats.io_ticks</b></dt> 
<dd>Nanoseconds spent servicing request per device-mapper device.</dd> 
<dt><b>dmstats.queue_ticks</b></dt> 
<dd>This field is incremented at each I/O start, I/O completion, I/O merge, or read of these stats by the number of I/Os in progress multiplied by the number of nanoseconds spent doing I/O since the last update of this field. This can provide an easy measure of both I/O completion time and the backlog that may be accumulating.</dd> 
<dt><b>dmstats.read_ticks</b></dt> 
<dd>Nanoseconds spent servicing reads per device-mapper device.</dd> 
<dt><b>dmstats.write_ticks</b></dt> 
<dd>Nanoseconds spent servicing writes per device-mapper device.</dd>
</dl> <dl> 
<dt><b>Histogram fields</b></dt> 
<dd>Histograms measure the frequency distribution of user specified I/O latency intervals. Histogram bin boundaries are specified when a region is created. <br/> Instance name represents devicename, region id and bin boundaries.</dd>
</dl> <dl> 
<dt><b>dmstats.histogram.hist_count</b></dt> 
<dd>A list of the histogram counts for the current statistics area in order of ascending latency value. Each value represents the number of I/Os with latency times falling into that bin's time range during the sample period.</dd> 
<dt><b>dmstats.histogram.hist.bins</b></dt> 
<dd>The number of latency histogram bins configured for the area.</dd>
</dl> <h2>EXAMPLES</h2>
<pre># dmstats create looptest0 --bounds 10us,30us,50us
looptest0: Created new region with 1 area(s) as region ID 0
</pre>
<p> <br/> # pminfo -f dmstats.read dmstats.histogram.hist_count</p>
<p>dmstats.read <br/> inst [0 or &quot;looptest0&quot;] value 4099</p>
<p>dmstats.histogram.hist_count <br/> inst [0 or &quot;looptest0:0:0s&quot;] value 1 <br/> inst [1 or &quot;looptest0:0:10us&quot;] value 3752 <br/> inst [2 or &quot;looptest0:0:30us&quot;] value 250 <br/> inst [3 or &quot;looptest0:0:50us&quot;] value 96</p> <h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMDAS_DIR/dm/help</b></dt> 
<dd>default help text file for the dm metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/dm/Install</b></dt> 
<dd>installation script for the <b>pmdadm</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/dm/Remove</b></dt> 
<dd>undo installation script for the <b>pmdadm</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/dm.log</b></dt> 
<dd>default log file for error messages from <b>pmdadm</b></dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by <b>PCP</b>. On each installation, the file <b>/etc/pcp.conf</b> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <i><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></i>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8) and <b><a href="/docs/linux/man/8-dmstats/">dmstats</a></b>(8).</p>
