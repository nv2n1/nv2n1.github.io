---

title: "pmdumptext(1)"
name: "pmdumptext"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdumptext/"
description: "pmdumptext – dump performance metrics to an ASCII table"
---

<p><b>pmdumptext</b> - dump performance metrics to an ASCII table</p> <h2>SYNOPSIS</h2>
<pre><code>pmdumptext [-CFGHilmMNoruVXz?] [-a archive] [-A align] [-c config] [-d delimiter] [-D debug] [-f format] [-h host] [-n pmnsfile] [-O offset] [-P precision] [-R lines] [-s sample] [-S starttime] [-t interval] [-T endtime] [-U string] [-w width] [-Z timezone] [metric ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdumptext</b> outputs the values of performance metrics collected live or from a set of Performance Co-Pilot (PCP) archives. By default, the metric values are displayed in tab separated columns, prefixed by a timestamp.</p>
<p>Unless directed to another host by the <b>-h</b> option, or to one or more sets of archives by the <b>-a</b> option, or an explict host: or archive/ prefix in the <i>metric</i> (see below for more information), <b>pmdumptext</b> will contact the Performance Metrics Collector Daemon (PMCD) on the local host to obtain the required information.</p>
<p><b>pmdumptext</b> may be run in interactive mode with the <b>-i</b> option which displays the values in equal width columns. Without this option, no attempt is made to line up any values allowing the output to be easily parsed by other applications.</p>
<p>The format of the output can be further controlled by changing the precision of the values with <b>-P</b>, the width of the columns with <b>-w</b>, and the format of the values with the <b>-G</b> and <b>-F</b> options for the shortest of scientific or fixed digits, and a fixed width format, respectively.</p>
<p>By default <b>pmdumptext</b> will scale metric values to ``canonical'' units of bytes, seconds and counts. The one exception is with the <b>-r</b> option where the values are not scaled. The <b>-u</b> option reports the units of each metric.</p>
<p>The <i>metrics</i> to be dumped can be listed on the command line, in a <i>config</i> file, or piped to <b>pmdumptext</b> on <i>stdin</i>. A metric consists of an optional source (host or archive), the metric name, and an optional instance list immediately after the name. A colon is used to separate a host name from the metric, and a forward slash (``/'') to separate an archive name from the metric. Instances are enclosed in square brackets and a comma is used between each instance if more than one is stated. For example, some legal metrics are:</p>

<pre>kernel.all.cpu.idle
myhost:kernel.all.cpu.idle[cpu0,cpu3]
/path/to/myarchive/kernel.all.cpu.idle[cpu1]</pre><p>When a <i>metric</i> does not contain a host: or archive/ prefix, e.g. kernel.all.cpu.idle above, then the source of the metric is determined by the following rules:</p>
<dl> 
<dt>(a)</dt> 
<dd>PMCD on <i>host</i> from the <b>-h</b> option if any, else</dd> 
<dt>(b)</dt> 
<dd>the <i>archive</i> from the first <b>-a</b> option if any, else</dd> 
<dt>(c)</dt> 
<dd>the host from the first <i>metric</i> prior to this one with a host: prefix if any, else</dd> 
<dt>(d)</dt> 
<dd>the archive from the first <i>metric</i> prior to this one with an archive/ prefix if any, else</dd> 
<dt>(e)</dt> 
<dd>PMCD on the local host, which is equivalent to local::<i>metric</i>.</dd>
</dl>
<p>The format of a <i>metric</i> is further described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) in the PERFORMANCE METRIC SPECIFICATIONS section. A normalization value may optionally follow a metric name in a <i>config</i> file or on <i>stdin</i>. The metric value will be scaled by this value. For example, if the file system ``/dev/root'' has a capacity of 1965437 bytes, then the percentage of the file system that is used could be dumped with this <i>config</i>:</p>

<pre>filesys.used[/dev/root] 19654.37</pre><p>A normalization value may not be used with <i>metrics</i> specified as command line arguments.</p>
<p>A metric name is not required to be a leaf node in the Performance Metrics Name Space (PMNS), except when one or more instances are specified. For example, to dump all file system metrics, only <i>filesys</i> is required to dump <i>filesys.capacity</i>, <i>filesys.used</i>, <i>filesys.free</i> etc.</p> <h2>OPTIONS</h2>
<p>The command line options <b>-A</b> (or <b>--align</b>), <b>-O</b> (or <b>--origin</b>), <b>-S</b> (or <b>--start</b>) and <b>-T</b> (or <b>--finish</b>) control the alignment, offset, start and end time when visualizing metrics from archives. These options are common to most Performance Co-Pilot tools and are fully described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1). <br/>
</p>
<p>The other available options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Specifies the historical <i>archive</i> from which metrics can be obtained for a particular host. <i>archive</i> is the full path to an individual archive file, or the name of a directory containing archives, or the basename of an archive - all previously created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). Multiple sets of archives (separated by commas or in different <b>-a</b> options) from different hosts may be given, but only one set of archives per host is permitted. Any metrics that are not associated with a specific host or archive will use the first archive as their source.</dd> 
<dt><b>-c</b> <i>config</i>, <b>--config</b>=<i>config</i></dt> 
<dd>If no <i>metrics</i> are listed on the command line, a <i>config</i> file can be used to specify the <i>metrics</i> to be dumped. Unlike the command line <i>metrics</i>, each metric may be followed by a normalization value. Empty lines and lines that begin with ``#'' are ignored.</dd> 
<dt><b>-C</b>, <b>--check</b></dt> 
<dd>Exit before dumping any values, but after parsing the metrics. Metrics, instances, normals and units are listed if <b>-m</b>, <b>-l</b>, <b>-N</b> and/or <b>-u</b> are specified.</dd> 
<dt><b>-d</b> <i>delimiter</i>, <b>--delimiter</b>=<i>delimiter</i></dt> 
<dd>Specify the <i>delimiter</i> that separates each column of output. The <i>delimiter</i> may only be a single character.</dd> 
<dt><b>-f</b> <i>format</i>, <b>--time-format</b>=<i>format</i></dt> 
<dd>Use the <i>format</i> string for formatting the timestamp with each set of values. The syntax of this string is the same as that described in <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). An empty <i>format</i> string (e.g. '') will remove the timestamps from the output.</dd> 
<dt><b>-F</b>, <b>--fixed</b></dt> 
<dd>Output the values in a fixed width format of 6 characters. Positive numbers are represented as <i>dd</i>.<i>dd</i><b>u</b> and negative numbers as <b>[</b>-<b>]</b><i>d</i>.<i>dd</i><b>u</b>. The postfix multiplier may have the values <b>K</b>(10^3), <b>M</b>(10^6), <b>G</b>(10^9) and <b>T</b>(10^12). For example, 4567 would be displayed as 4.57K, even if the units of the metric are bytes.</dd> 
<dt><b>-G</b>, <b>--scientific</b></dt> 
<dd>Output the values using the shortest of a scientific format or a decimal notation.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Fetch performance metrics from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than the default localhost.</dd> 
<dt><b>-H</b>, <b>--headers</b></dt> 
<dd>Show all headers before dumping any metric values. This is equivalent to <b>-lmNu</b>.</dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Output the data in fixed width columns using fixed width values (see <b>-F</b>) so that it is human-readable. This option may not be used with <b>-P</b> as fixed point values are not fixed width. This option will also affect the output of <b>-m</b> and <b>-u</b> options as the metric, instance and unit names will be truncated.</dd> 
<dt><b>-l</b>, <b>--source</b></dt> 
<dd>Show the source of the metrics. In interactive mode, the host of the metrics is shown. In non-interactive mode, this option shows the source of the metrics with the metric name even if <b>-m</b> is not specified.</dd> 
<dt><b>-m</b>, <b>--metrics</b></dt> 
<dd>Output the metric names before the metric values. The source and units of the metrics may also be dumped with the <b>-l</b> and <b>-u</b> options respectively. If in interactive mode, the metrics names may be truncated, and the instance names, where relevant, are also truncated on the follow line.</dd> 
<dt><b>-M</b></dt> 
<dd>Output the column number and complete metric names before dumping any values. If the <b>-l</b> flag is also specified, the source of the metrics is also shown.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative local PMNS from the file <i>pmnsfile</i>.</dd> 
<dt><b>-o</b>, <b>--offset</b></dt> 
<dd>When a timestamp is being reported (i.e. unless an empty format string is given with the <b>-f</b> option), the timestamp is prefixed with the offset in seconds from the start of the set of archives or the beginning of the execution of <b>pmdumptext</b>.</dd> 
<dt><b>-N</b></dt> 
<dd>Output the normalization factors before the metric values.</dd> 
<dt><b>-p</b> <i>precision</i>, <b>--precision</b>=<i>precision</i></dt> 
<dd>Set the <i>precision</i> of the values. This option may not be used with <b>-F</b> as the precision is constant. The default precision is 3.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Output the raw metric values, do not convert counters to rates and do not scale values to ``canonical'' units. This option also causes <b>pmdumptext</b> to ignore the normalization values for each metric.</dd> 
<dt><b>-R</b> <i>lines</i>, <b>--repeat</b>=<i>lines</i></dt> 
<dd>Repeat the header every <i>lines</i> of output. This option is useful in interactive mode when using a graphical window to avoid the header scrolling beyond the window's buffer, and to realign the header if the window is resized.</dd> 
<dt><b>-s</b> <i>samples</i>, <b>--samples</b>=<i>samples</i></dt> 
<dd><b>pmdumptext</b> will terminate after this many samples.</dd> 
<dt><b>-t</b> <i>interval</i>, <b>--interval</b>=<i>interval</i></dt> 
<dd>The <i>interval</i> option follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and in the simplest form may be an unsigned integer (the implied units in this case are seconds). The default interval is 1 second.</dd> 
<dt><b>-u</b>, <b>--units</b></dt> 
<dd>Output the units of the metrics before the first values, but after the metric names if <b>-m</b> is also specified.</dd> 
<dt><b>-U</b> <i>string</i>, <b>--unavailable</b>=<i>string</i></dt> 
<dd>Change the output when values are unavailable to <i>string</i>. The default string is ``?''.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-w</b> <i>width</i>, <b>--widthfR=</b><i>width</i></dt> 
<dd>Set the column width of the output. Strings will be truncated to this width, and maybe postfixed by ``...'' if the <i>width</i> is greater than 5.</dd> 
<dt><b>-X</b>, <b>--extended</b></dt> 
<dd>Output the column number and complete metric names, one-per-line, both before dumping the first set of values and again each time the header is repeated.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone of the host that is the source of the performance metrics, as identified by either the <b>-h</b> or the first <b>-a</b> options. The default is to use the timezone of the local host.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Use <i>timezone</i> for the date and time. <i>Timezone</i> is in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>MULTIPLE SOURCES</h2>
<p><b>pmdumptext</b> supports the dumping of metrics from multiple hosts or set of archives. The metrics listed on the command line or in the <i>config</i> file may have no specific source or come from different sources.</p>
<p>However, restrictions apply when archives are specified on the command line (<b>-a</b>) and/or in the configuration file. Firstly, there may be only one set of archives for any one host. Secondly, the hosts of any metrics with host sources must correspond to the host of a set of archives, either on the command line or previously as the source of another metric.</p>
<p>The options <b>-a</b> and <b>-h</b> may not be used together.</p> <h2>UNIT CONVERSION</h2>
<p>All metrics that have the semantics of counters are automatically converted to rates over the sample time interval. In interactive mode, <b>pmdumptext</b> will also change the units of some metrics so that they are easier to comprehend:</p>
<dl> 
<dt>o</dt> 
<dd>All metrics with space units (bytes to terabytes) are scaled to bytes. Note that 1024 bytes with be represented as 1.02K, not 1.00K.</dd> 
<dt>o</dt> 
<dd>Metrics that are counters with time units (nanoseconds to hours) represent time utilization over the sample interval. The unit strings of such metrics is changed to ``Time Utilization'' or abbreviated to ``util'' and the values are normalized to the range zero to one.</dd>
</dl> <h2>EXAMPLES</h2>
<p>o To examine the load on two hosts foo and bar, simultaneously:</p>

<pre>$ pmdumptext -il 'foo:kernel.all.load[1]' 'bar:kernel.all.load[1]'
             Source        foo     bar
Wed Jul 30 11:37:53      0.309   0.409
Wed Jul 30 11:37:54      0.309   0.409
Wed Jul 30 11:37:55      0.309   0.409</pre><p>o To output the memory utilization on a remote host called bong with a simpler timestamp:</p>

<pre>$ pmdumptext -imu -h bong -f '%H:%M:%S' mem.util
  Metric        kernel  fs_ctl  _dirty  _clean    free    user
   Units             b       b       b       b       b       b
09:32:28         8.98M   0.97M   0.00    3.90M   7.13M  46.13M
09:32:29         8.99M   0.98M   0.00    5.71M   5.39M  46.03M
09:32:30         8.99M   1.07M   0.00    5.81M   4.55M  46.69M
09:32:31         9.03M   1.16M   0.00    6.45M   3.48M  47.00M
09:32:32         9.09M   1.18M  20.48K   6.23M   3.29M  47.30M</pre><p>o To dump all metrics collected in an archive at a 30 second interval to a file for processing by another tool:</p>

<pre>$ pminfo -a archive | pmdumptext -t 30s -m -a archive &gt; outfile</pre><h2>FILES</h2>
<dl> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdumptext</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr> <td style="border-right-style: solid;">appl0</td> <td>detailed diagnostics for metrics, their source and timezone, metadata, units normalization, output format, etc.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
