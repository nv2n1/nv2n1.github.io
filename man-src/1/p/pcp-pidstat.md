---
title: "pcp-pidstat(1)"
name: "pcp-pidstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-pidstat/"
description: "pcp-pidstat – Report statistics for Linux tasks."
---

<p><b>pcp-pidstat</b> - Report statistics for Linux tasks.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] pidstat [-I] [-l] [-R] [-r] [-k] [-U [username]] [-V] [-G processname] [-p pid1,pid2..] [-t interval] [-s count] [-a archive] [-B state] [-f format] [-Z timezone] [-z] [-?]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-pidstat</b> command is used for monitoring individual tasks running on the system. Using various options it helps a user to see useful information related to the processes. This information includes CPU percentage, memory and stack usage, scheduling and priority. By default <b>pcp-pidstat</b> reports live data for the local host.</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-a</b>/<b>--archive</b>, <b>-O</b>/<b>--origin</b>, <b>-s</b>/<b>--samples</b>, <b>-t</b>/<b>--interval</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-pidstat</b> are:</p>
<dl> 
<dt><b>-I</b></dt> 
<dd>In an SMP environment, indicates that tasks CPU usage should be divided by the total number of processors.</dd> 
<dt><b>-l</b></dt> 
<dd>Display the process command name and all its arguments.</dd> 
<dt><b>-R</b></dt> 
<dd>Report real-time priority and scheduling policy information. The following values may be displayed: <p>UID <br/> The real user identification number of the task being monitored.</p> <p>USER <br/> The name of the real user owning the task being monitored.</p> <p>PID <br/> The identification number of the task being monitored.</p> <p>prio <br/> The real-time priority of the task being monitored.</p> <p>policy <br/> The scheduling policy of the task being monitored.</p> <p>Command <br/> The command name of the task.</p> </dd> 
<dt><b>-r</b></dt> 
<dd>Report page faults and memory utilization. The following values may be displayed: <p>UID <br/> The real user identification number of the task being monitored.</p> <p>USER <br/> The name of the real user owning the task being monitored.</p> <p>PID <br/> The identification number of the task being monitored.</p> <p>minflt/s <br/> Total number of minor faults the task has made per second, those which have not required loading a memory page from disk.</p> <p>majflt/s <br/> Total number of major faults the task has made per second, those which have required loading a memory page from disk.</p> <p>VSZ <br/> Virtual Size: The virtual memory usage of entire task in kilobytes.</p> <p>RSS <br/> Resident Set Size: The non-swapped physical memory used by the task in kilobytes.</p> <p>%MEM <br/> The tasks currently used share of available physical memory.</p> <p>Command <br/> The command name of the task.</p> </dd> 
<dt><b>-k</b></dt> 
<dd>Report stack utilization. The following values may be displayed: <p>UID <br/> The real user identification number of the task being monitored.</p> <p>USER <br/> The name of the real user owning the task being monitored.</p> <p>PID <br/> The identification number of the task being monitored.</p> <p>StkSize <br/> The amount of memory in kilobytes reserved for the task as stack, but not necessarily used.</p> <p>StkRef <br/> The amount of memory in kilobytes used as stack, referenced by the task.</p> <p>Command <br/> The command name of the task.</p> </dd> 
<dt><b>-U</b> [<i>username</i>]<b>, </b><b>--user-name</b><i>[=username]</i></dt> 
<dd>Display the real user name of the tasks being monitored instead of the UID. If <i>username</i> is specified, then only tasks belonging to the specified user are displayed.</dd> 
<dt><b>-V</b><b>, </b><b>--version</b></dt> 
<dd>Print version number then exit.</dd> 
<dt><b>-G</b> <i>processname</i><b>, </b><b>--process-name=</b><i>processname</i></dt> 
<dd>Display only processes whose command name includes the string <i>processname</i>. This string can be a regular expression.</dd> 
<dt><b>-p</b> <i>pid1,pid2..</i><b>, </b><b>--pid-list=</b><i>pid1,pid2..</i></dt> 
<dd>Display only processes with the listed PIDs.</dd> 
<dt><b>-t</b> <i>interval</i><b>, </b><b>--interval=</b><i>interval</i></dt> 
<dd>Set the interval between two samples. The default is one second.</dd> 
<dt><b>-s</b> <i>count</i><b>, </b><b>--samples=</b><i>count</i></dt> 
<dd>Set the number of samples to be displayed. Since the first sample is used for the rate conversion of some of the metrics, the total number of samples reported are one less than <i>count</i>. The default is continuous.</dd> 
<dt><b>-a</b> <i>archive</i><b>, </b><b>--archive=</b><i>archive</i></dt> 
<dd>Causes <b>pcp-pidstat</b> to use the specified archive than connecting to PMCD. The argument to <b>-a</b> is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives.</dd> 
<dt><b>-B</b></dt> 
<dd>Report process states. The argument to -B is one of the following: <p><b>detail</b> <br/> Show total time processes have spent in each of the 5 different states</p> <p><b>all</b> <br/> Show total time processes spent in their current state</p> <p>[<b>R</b>,<b>S</b>,<b>T</b>,<b>D</b>,<b>Z</b>] <br/> A comma separated list of process states. For example, <b>-B R,S</b> will report processes currently in either <b>R</b> or <b>S</b> states and not report processes currently in any other states.</p> </dd> 
<dt><b>-f</b></dt> 
<dd>Use the format string for formatting the timestamp. The format will be used with the <b><a href="/docs/linux/man/1-python/">python</a></b>(1) datetime.strftime method which is similar to that described in <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3). An empty format string (i.e, &quot;&quot;) will remove the timestamps from the output. The default with stdout is %H:%M:%S.</dd> 
<dt><b>-Z</b> <i>timezone</i><b>, </b><b>--timezone=</b><i>timezone</i></dt> 
<dd>By default, <b>pcp-pidstat</b> reports the time of day according to the local timezone on the system where <b>pcp-pidstat</b> is run. The <b>-Z</b> option changes the timezone to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-z</b> , <b><b>--hostzone</b></b></dt> 
<dd>Change the reporting timezone to the local timezone at the host that is the source of the performance metrics. When replaying a PCP archive that was captured in a foreign timezone, the <b>-z</b> option would almost always be used (the default reporting timezone is the local timezone, which may not be the same as the timezone of the PCP archive).</dd> 
<dt><b>-?</b> , <b><b>--help</b></b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-pidstat</b> is inspired by the <b><a href="/docs/linux/man/1-pidstat/">pidstat</a></b>(1) command and aims to be command line and output compatible with it.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b><a href="/docs/linux/man/1-pidstat/">pidstat</a></b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
