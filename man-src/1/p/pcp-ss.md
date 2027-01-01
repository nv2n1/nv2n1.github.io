---
title: "pcp-ss(1)"
name: "pcp-ss"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-ss/"
description: "pcp-ss – report socket statistics"
---

<p><b>pcp-ss</b> - report socket statistics</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] ss [ss options]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp-ss</b> reports socket statistics collected by the <b>pmdasockets</b>(1) PMDA agent. The command is intended to be reasonably compatible with many of the <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) command line options and reporting formats, but also offer the advantages of local or remote monitoring (in live mode) and also historical replay from a previously recorded PCP archive. Note that since <b>ss</b>(1) has many command line options, many of which are the same as standard PCP command line options as described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), the <b>pcp-ss</b> tool should always be invoked by users using the <b>pcp</b> front-end. This allows standard PCP commandline options such as <b>-h</b>, <b>-a</b>, <b>-S</b>, <b>-T</b>, <b>-O</b>, <b>-z</b>, etc to be passed without conflict with <b>ss</b>(1) options. See the <b>EXAMPLES</b> sections below for typical usage and command lines.</p>
<p>Live mode uses the <b>pcp</b> <b>-h</b> <i>host</i> option and requires the <b>pmdasockets</b>(1) PMDA to be installed and enabled on the target <i>host</i> (local or remote), see <b>pmdasockets</b>(1) for details on how to enable the <b>sockets</b> PMDA on a particular host. The default source is live metrics collected on <b>localhost</b>, if neither of the <b>-h</b> or <b>-a</b> options are given.</p>
<p>Historical/archive replay uses the <b>pcp</b> <b>-a</b> <i>archive</i> option, where <i>archive</i> is the basename of a previously recorded PCP archive. The archive replay feature is particularly useful because socket statistics can be reported for a designated time using the <b>pcp</b> <b>--origin</b> option (which defaults to the start time of the archive).</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>pcp ss</b></dt> 
<dd>Display default basic socket information for the local host. This includes <b>Netid</b> (<b>tcp</b>, <b>udp</b>, etc), <b>State</b> (<b>ESTAB</b>, <b>TIME_WAIT</b>, etc), <b>Recv-Q</b> and <b>Send-Q</b> queue lengths and the local and peer address and port for each socket.</dd> 
<dt><b>pcp -h </b><i>somehost</i><b> ss -noemitauO</b><i></i></dt> 
<dd>Display the same basic socket information as above for the host <i>somehost</i>, which may be the default <b>localhost</b>. The additional command line arguments (<b>-noemitauO</b>) display one line per socket (<b>-O</b>), numeric (<b>-n</b>) service names (default), timer information (<b>-o</b>), extended socket details (<b>-e</b>), socket memory usage (<b>-m</b>), internal TCP information (<b>-i</b>), both udp (<b>-u</b>) and tcp sockets (<b>-t</b>) and both listening and non-listening sockets (<b>-a</b>).</dd> 
<dt><b>pcp -a </b><i>somearchive</i><b> </b><b>-S'@Wed 16 Jun 2021 12:57:21'</b><b> ss -noemitauO</b><b></b></dt> 
<dd>Display the same information as the above example, but for the archive <i>somearchive</i> starting at the given time <b>Wed 16 Jun 2021 12:57:21</b>. Note the literal <b>@</b> prefix is required for an absolute time, see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for details. The archive must of course contain data for the requested time. You can use <b>pmlogdump -l</b> <i>somearchive</i> to examine the time bounds of <i>somearchive</i>.</dd> 
<dt><b>pcp -a </b><i>somearchive</i><b> </b><b>-O-0</b><b> ss -noemitauO</b><b></b></dt> 
<dd>As above, but with an offset of zero seconds (<b>-O-0</b>) before the current end of <i>somearchive</i>, i.e. the most recently logged data. Note that <i>somearchive</i> may be currently growing (i.e. being logged with <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1)).</dd>
</dl> <h2>OPTIONS</h2>
<p>Due to the large number of options supported by <b>pcp-ss</b>, the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command should always be used to invoke <b>pcp-ss</b> in order to specify options such as the metrics source (host or archive) and also (in archive mode), the requested start time or offset, and timezone using the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--host</b></dt> 
<dd>The remote hostname to connect to in live mode.</dd> 
<dt><b>-a</b>, <b>--archive</b></dt> 
<dd>The archive file to use for historical sampling</dd> 
<dt><b>-O</b>, <b>--origin</b></dt> 
<dd>The time offset to use within an archive (implies <b>-a</b>)</dd> 
<dt><b>-S</b>, <b>--start</b></dt> 
<dd>The start time (e.g. in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format) to use when replaying an archive.</dd> 
<dt><b>-Z</b>, <b>--timezone</b></dt> 
<dd>Use a specific timezone. Since <b>pcp-ss</b> doesn't report timestamps, this only affects the interpretation of an absolute starting time (<b>-S</b>) or offset (<b>-O</b>).</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>In archive mode, use the timezone of the archive rather than the timezone on the local machine running <b>pcp-ss</b>. The timezone, start and finish times of the archive may be examined using <b>pmlogdump</b>(1) with the <b>-L</b> option.</dd>
</dl>
<p>The above <b>pcp</b> options become indirectly available to the <b>pcp-ss</b> command via environment variables - refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-ss</b> itself are:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information</dd> 
<dt><b>-n</b>, <b>--numeric</b></dt> 
<dd>don't resolve service names (currently always set)</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>display all sockets</dd> 
<dt><b>-l</b>, <b>--listening</b></dt> 
<dd>display listening sockets</dd> 
<dt><b>-o</b>, <b>--options</b></dt> 
<dd>show timer information</dd> 
<dt><b>-e</b>, <b>--extended</b></dt> 
<dd>show detailed socket information</dd> 
<dt><b>-m</b>, <b>--memory</b></dt> 
<dd>show socket memory usage</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>show internal TCP information</dd> 
<dt><b>-4</b>, <b>--ipv4</b></dt> 
<dd>display only IP version 4 sockets</dd> 
<dt><b>-6</b>, <b>--ipv6</b></dt> 
<dd>display only IP version 6 sockets</dd> 
<dt><b>-t</b>, <b>--tcp</b></dt> 
<dd>display only TCP sockets</dd> 
<dt><b>-u</b>, <b>--udp</b></dt> 
<dd>display only UDP sockets</dd> 
<dt><b>-H</b>, <b>--noheader</b></dt> 
<dd>Suppress header line</dd> 
<dt><b>-O</b>, <b>--oneline</b></dt> 
<dd>socket's data printed on a single line</dd>
</dl> <h2>REPORT</h2>
<p>The columns in the <b>pcp-ss</b> report vary according to the command line options and have the same interpretation as described in <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8).</p>
<p>One difference with <b>pcp-ss</b> is that the first line in the report begins with '<b># Timestamp</b>' followed by the timestamp (in the requested timezone, see <b>-z</b> and <b>-Z</b> above) of the sample data from the host or archive source. Following the timestamp is the currently active filter string for the metrics source. In archive mode, the active filter can be changed dynamically, even whilst the archive is being recorded. This is different to <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) where the filter is optionally specified on the command line of the tool and is always 'live', i.e. <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) does not support retrospective replay. With <b>pcp-ss</b>, the filter is stored in the back-end PMDA, see <b>pmdasockets</b>(1), in the metric <b>network.persocket.filter.</b> The default filter is <b>state connected</b>, which can be changed by storing a new string value in the <b>network.persocket.filter</b> metric using <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), e.g. <b>pmstore network.persocket.filter &quot;state established&quot;</b>. This will override the persistent default filter, which is stored in a PMDA configuration file and loaded each time the sockets PMDA is started. See <b>pmdasockets</b>(1) for further details and see <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8) for details of the filter syntax and examples.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b>pmdasockets</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/8-ss/">ss</a></b>(8).</p>
