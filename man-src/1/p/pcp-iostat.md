---

title: "pcp-iostat(1)"
name: "pcp-iostat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-iostat/"
description: "pmiostat, pcp-iostat – report block I/O statistics"
---

<p><b>pmiostat</b>, <b>pcp-iostat</b> - report block I/O statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] iostat [-u?] [-G method] [-P precision] [-R pattern] [-x [dm][,t][,h][,noidle]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-iostat</b> reports I/O statistics for SCSI (by default) or other devices (if the <b>-x</b> option is specified).</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <i>pcp options</i> <b>-A</b>/<b>--align</b>, <b>-a</b>/<b>--archive</b>, <b>-h</b>/<b>--host</b>, <b>-O</b>/<b>--origin</b>, <b>-S</b>/<b>--start</b>, <b>-s</b>/<b>--samples</b>, <b>-T</b>/<b>--finish</b>, <b>-t</b>/<b>--interval</b>, <b>-v</b>/<b>--version</b>, <b>-Z</b>/<b>--timezone</b> and <b>-z</b>/<b>--hostzone</b> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options. <br/>
</p>
<p>The additional command line options available for <b>pcp-iostat</b> are:</p>
<dl> 
<dt><b>-G </b><i>method</i>, <b>--aggregate</b>=<i>method</i></dt> 
<dd>Specifies that statistics for device names matching the regular expression specified with the <b>-R</b> <i>regex</i> option should be aggregated according to <i>method</i>. Note this is aggregation based on matching device names (not temporal aggregation). When <b>-G</b> is used, the device name column is reported as <i>method</i>(<i>regex</i>), e.g. if <b>-G sum</b> <b>-R 'sd(a|b)$'</b> is specified, the device column will be <b>sum</b>(<b>sd(a|b)$)</b> and summed statistics for <b>sda</b> and <b>sdb</b> will be reported in the remaining columns. If <b>-G</b> is specified but <b>-R</b> is not specified, then the default <i>regex</i> is <b>.*</b>, i.e. matching all device names. If <i>method</i> is <b>sum</b> then the statistics are summed. This includes the <b>%util</b> column, which may therefore exceed 100% if more than one device name matches. If <i>method</i> is <b>avg</b> then the statistics are summed and then averaged by dividing by the number of matching device names. If <i>method</i> is <b>min</b> or <b>max</b>, the minimum or maximum statistics for matching devices are reported, respectively.</dd> 
<dt><b>-P</b> <i>N</i>, <b>--precision</b>=<i>N</i></dt> 
<dd>This indicates the precision (number of decimal places) to report. The default precision <i>N</i> may be set to something other than the default (2). Note that the <b>avgrq-sz</b> and <b>avgqu-sz</b> fields are always reported with <i>N</i>+1 decimals of precision. These fields typically have values less than 1.</dd> 
<dt><b>-R</b> <i>pattern</i>, <b>--regex</b>=<i>pattern</i></dt> 
<dd>This restricts the report to device names matching a regular expression <i>pattern</i>. The given <i>pattern</i> is searched as a perl style regular expression, and will match any portion of a device name. e.g. '^sd[a-zA-Z]+' will match all device names starting with 'sd' followed by one or more alphabetic characters. e.g. '^sd(a|b)$' will only match 'sda' and 'sdb'. e.g. 'sda$' will match 'sda' but not 'sdab'. See also the <b>-G</b> option for aggregation options.</dd> 
<dt><b>-u</b>, <b>--no-interpolation</b></dt> 
<dd>When replaying a set of archives, by default values are reported according to the requested sample interval (<b>-t</b> option), not according to the actual interval recorded in the archive(s). Without this option PCP interpolates the values to be reported based on the records in the set of archives, which is particularly useful when the <b>-t</b> option is used to replay a set of archives with a longer sampling interval than that with which the archive(s) was originally recorded with. With the <b>-u</b> option, uninterpolated reporting is enabled - every value is reported according to the native recording interval in the set of archives. When the <b>-u</b> option is specified, the <b>-t</b> option makes no sense and is incompatible because the replay interval is always the same as the recording interval in the set of archive. In addition, <b>-u</b> only makes sense when replaying archives, see the <b>-a</b> option on <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and so if <b>-u</b> is specified then <b>-a</b> must also be specified.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b> <i>comma-separated-options</i></dt> 
<dd>Specifies a comma-separated list of one or more extended reporting options as follows: <br/> <b>dm</b> - report statistics for device-mapper logical devices instead of SCSI devices, <br/> <b>t</b> - prefix every line in the report with a timestamp in <i><a href="/docs/linux/man/3-ctime/">ctime</a></i>(3) format, <br/> <b>h</b> - omit the heading, which is otherwise reported every 24 samples, <br/> <b>noidle</b> - Do not display statistics for idle devices.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>REPORT</h2>
<p>The columns in the <b>pcp-iostat</b> report have the following interpretation:</p>
<dl> 
<dt><b>Timestamp</b></dt> 
<dd>When the <b>-x t</b> option is specified, this column is the timestamp in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format.</dd> 
<dt><b>Device</b></dt> 
<dd>Specifies the scsi device name, or if <b>-x dm</b> is specified, the device-mapper logical device name. When <b>-G</b> is specified, this is replaced by the aggregation method and regular expression - see the <b>-G</b> and <b>-R</b> options above.</dd> 
<dt><b>rrqm/s</b></dt> 
<dd>The number of read requests expressed as a rate per-second that were merged during the reporting interval by the I/O scheduler.</dd> 
<dt><b>wrqm/s</b></dt> 
<dd>The number of write requests expressed as a rate per-second that were merged during the reporting interval by the I/O scheduler.</dd> 
<dt><b>r/s</b></dt> 
<dd>The number of read requests completed by the device (after merges), expressed as a rate per second during the reporting interval.</dd> 
<dt><b>w/s</b></dt> 
<dd>The number of write requests completed by the device (after merges), expressed as a rate per second during the reporting interval.</dd> 
<dt><b>rkB/s</b></dt> 
<dd>The average volume of data read from the device expressed as KBytes/second during the reporting interval.</dd> 
<dt><b>wkB/s</b></dt> 
<dd>The average volume of data written to the device expressed as KBytes/second during the reporting interval.</dd> 
<dt><b>avgrq-sz</b></dt> 
<dd>The average I/O request size for both reads and writes to the device expressed as Kbytes during the reporting interval.</dd> 
<dt><b>avgqu-sz</b></dt> 
<dd>The average queue length of read and write requests to the device during the reporting interval.</dd> 
<dt><b>await</b></dt> 
<dd>The average time in milliseconds that read and write requests were queued (and serviced) to the device during the reporting interval.</dd> 
<dt><b>r_await</b></dt> 
<dd>The average time in milliseconds that read requests were queued (and serviced) to the device during the reporting interval.</dd> 
<dt><b>w_await</b></dt> 
<dd>The average time in milliseconds that write requests were queued (and serviced) to the device during the reporting interval.</dd> 
<dt><b>%util</b></dt> 
<dd>The percentage of time during the reporting interval that the device was busy processing requests. A value of 100% indicates device saturation.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> pcp option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-iostat2pcp/">iostat2pcp</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
