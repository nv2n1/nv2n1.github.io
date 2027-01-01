---
title: "pmclient_fg(1)"
name: "pmclient_fg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmclient_fg/"
description: "pmclient, pmclient_fg – a simple performance metrics client"
---

<p><b>pmclient</b>, <b>pmclient_fg</b> - a simple performance metrics client</p> <h2>SYNOPSIS</h2>
<p>pmclient [-PVz?] [-a archive] [-A align] [-D debug] [-h host] [-n pmnsfile] [-O origin] [-s samples] [-S starttime] [-t interval] [-T endtime] [-Z timezone]</p><p>pmclient_fg ...</p><h2>DESCRIPTION</h2>
<p><b>pmclient</b> and <b>pmclient_fg</b> are simple clients that use the Performance Metrics Application Programming Interface (PMAPI) to report some high-level system performance metrics.</p>
<p>The real value of these tools is as sample clients using the <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), interfaces and to this end the source code is included with the Performance Co-Pilot (PCP) package (see <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1)), and is typically installed in <i>/usr/share/pcp/demos/pmclient</i>.</p>
<p>The <b>pmclient_fg</b> program differs to <b>pmclient</b> in that it uses the fetchgroup API extension to the PMAPI, see <b>pmFetchGroup</b>(3).</p>
<p>Normally <b>pmclient</b> operates on the distributed Performance Metrics Name Space (PMNS), however if the <b>-n</b> option is specified an alternative local PMNS is loaded from the file <i>pmnsfile</i>.</p>
<p>Unless directed to another host by the <b>-h</b> option, or to an archive by the <b>-a</b> option, <b>pmclient</b> will contact the Performance Metrics Collector Daemon (PMCD) on the local host to obtain the required information. The argument to <b>-a</b> is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives. The <b>-a</b> and <b>-h</b> options are mutually exclusive.</p>
<p>By default, <b>pmclient</b> reports the time of day according to the local timezone on the system where <b>pmclient</b> is run. The <b>-Z</b> option changes the timezone to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7). The <b>-z</b> option changes the timezone to the local timezone at the host that is the source of the performance metrics, as identified via either the <b>-h</b> or <b>-a</b> options.</p>
<p>The output from <b>pmclient</b> is directed to standard output, and lists</p>
<dl> 
<dt>+</dt> 
<dd>Aggregate CPU utilization, in the range 0 to 1.</dd> 
<dt>+</dt> 
<dd>If the system has more than 1 CPU, the ordinal number of the busiest CPU, in the range 0 to ...</dd> 
<dt>+</dt> 
<dd>If the system has more than 1 CPU, the CPU utilization for the busiest CPU.</dd> 
<dt>+</dt> 
<dd>Real free memory in Mbytes.</dd> 
<dt>+</dt> 
<dd>Aggregate physical disk I/O operations per second (IOPS).</dd> 
<dt>+</dt> 
<dd>Load average over the last 1 minute and over the last 15 minutes.</dd>
</dl> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd>Performance metric values are retrieved from the set of Performance Co-Pilot (PCP) archive files identified by the <i>archive</i> argument, which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives.</dd> 
<dt><b>-A</b> <i>align</i>, <b>--align</b>=<i>align</i></dt> 
<dd>Force the initial sample to be aligned on the boundary of a natural time unit <i>align</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>align</i>.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>Fetch performance metrics from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on <i>host</i>, rather than from the default localhost.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>Load an alternative Performance Metrics Name Space (<b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) from the file <i>pmnsfile</i>.</dd> 
<dt><b>-O</b> <i>origin</i>, <b>--origin</b>=<i>origin</i></dt> 
<dd>When reporting archived metrics, start reporting at <i>origin</i> within the time window (see <b>-S</b> and <b>-T</b>). Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>origin</i>.</dd> 
<dt><b>-P, <b>--pause</b></b></dt> 
<dd>The default behavior for replaying a set of archives, is to replay at full speed. The <b>-P</b> option may be used in conjunction with a set of archives, to request that the prevailing real-time delay be applied between samples (see <b>-t</b>) to effect a pause.</dd> 
<dt><b>-s</b> <i>samples</i>, <b>--samples</b>=<i>samples</i></dt> 
<dd>The <i>samples</i> argument defines the number of samples to be retrieved and reported. If <i>samples</i> is 0 or <b>-s</b> is not specified, <b>pmclient</b> will sample and report continuously (in real time mode) or until the end of the set of PCP archives (in archive mode).</dd> 
<dt><b>-S <i>starttime</i>, <b>--start</b>=<i>starttime</i></b></dt> 
<dd>The <b>-S</b> option may be used in conjunction with a set of archives to request that display start at the <i>starttime</i> from the start of the archive(s). Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>starttime</i>.</dd> 
<dt><b>-t <i>interval</i>, <b>--interval</b>=<i>interval</i></b></dt> 
<dd>Set the reporting <i>interval</i> to something other than the default 5 seconds. The <i>interval</i> argument follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and in the simplest form may be an unsigned integer (the implied units in this case are seconds).</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>When reporting archived metrics, the report will be restricted to those records logged before or at <i>endtime</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>endtime</i>.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Use the local timezone of the host that is the source of the performance metrics, as identified by either the <b>-h</b> or the <b>-a</b> options. The default is to use the timezone of the local host.</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Use <i>timezone</i> for the date and time. <i>Timezone</i> is in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_DEMOS_DIR/pmclient</i></dt> 
<dd>source code, documentation, configuration files and Makefile when the PCP development package is installed</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmchart/">pmchart</a></b>(1), <b><a href="/docs/linux/man/1-pmdumptext/">pmdumptext</a></b>(1), <b><a href="/docs/linux/man/1-pmgenmap/">pmgenmap</a></b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b><a href="/docs/linux/man/1-pmrep/">pmrep</a></b>(1), <b>pmstat</b>(1), <b>pmval</b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmFetchGroup</b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
