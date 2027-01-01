---
title: "pcp-ps(1)"
name: "pcp-ps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp-ps/"
description: "pcp-ps – Report statistics for Linux Process."
---

<p><b>pcp-ps</b> - Report statistics for Linux Process.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp [pcp options] ps [-e] [-U [username]] [-V --version] [-c Command name] [-P pid1,pid2..] [-p pid1,pid2..] [-o col1,col2... or ALL] [-O %mem,%cpu] [-d] [-Z timezone] [-z] [-?]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pcp-ps</b> command is used for monitoring individual process running on the system. Using various options it helps a user to see useful information related to the processes. This information includes CPU percentage, memory and stack usage, scheduling and priority. By default <b>pcp-ps</b> reports live data for the local host.</p> <h2>OPTIONS</h2>
<p>When invoked via the <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1) command, the <b>-h</b>/<b>--host</b>, <b>-O</b>/<b>--origin</b>, <b>-t</b>/<b>--interval</b>, <b>-Z</b>/<b>--timezone</b> and several other <i>pcp options</i> become indirectly available; refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of these options.</p>
<p>The additional command line options available for <b>pcp-ps</b> are:</p>
<dl> 
<dt><b>-e</b></dt> 
<dd>Display all the process. <br/> <table> <tr> <td>PID</td> <td>Process identifier.</td> </tr> <tr> <td>TTY</td> <td>The terminal associated with the process.</td> </tr> <tr> <td>TIME</td> <td>The cumulated CPU time in [DD-]hh:mm:ss format (time=TIME).</td> </tr> <tr> <td>CMD</td> <td>The task name along with its complete arguments.</td> </tr> </table> </dd> 
<dt><b>-c [<i>command name</i>]</b></dt> 
<dd>Display the real Command name of the tasks being monitored instead of the UID. If <i>command name</i> is specified, then only tasks belonging to the specified command are displayed.</dd> 
<dt><b>-U</b> [<i>username</i>]<b>, </b><b>--user-name</b>[=<i>username</i>]</dt> 
<dd>Display the real user name of the tasks being monitored instead of the UID. If <i>username</i> is specified, then only tasks belonging to the specified user are displayed.</dd> 
<dt><b>-V</b><b>, </b><b>--version</b></dt> 
<dd>Print version number then exit.</dd> 
<dt><b>-p</b> <i>pid1,pid2..</i><b>, </b><b>--pid-list</b>=<i>pid1,pid2..</i></dt> 
<dd>Display only processes with the listed PIDs.</dd> 
<dt><b>-P</b> <i>ppid1,ppid2..</i><b>, </b><b>--ppid-list</b>=<i>ppid1,ppid2..</i></dt> 
<dd>Display only processes with the listed PPIDs.</dd> 
<dt><b>-o</b></dt> 
<dd>User-defined format. <p>It is a single argument in the form of a blank-separated or comma-separated list, which offers a way to specify individual output columns.</p> <p>The argument to -o are following:</p>  <table> <tr> <td><b>COL</b></td> <td><b>HEADER</b></td> <td><b>DESCRIPTION</b></td> </tr> <tr> <td></td> <td></td> <td></td> </tr> <tr> <td><b>%cpu</b></td> <td>%CPU</td> <td>cpu utilization of the process</td> </tr> <tr> <td><b>%mem</b></td> <td>%MEM</td> <td>physical memory on the machine expressed as a percentage</td> </tr> <tr> <td><b>start</b></td> <td>START</td> <td>time the command started</td> </tr> <tr> <td><b>time</b></td> <td>TIME</td> <td>accumulated cpu time, user + system</td> </tr> <tr> <td><b>cls</b></td> <td>CLS</td> <td>scheduling class of the process.</td> </tr> <tr> <td><b>cmd</b></td> <td>CMD</td> <td>see <b>Task name</b>. (alias args, command).</td> </tr> <tr> <td><b>args</b></td> <td>COMMAND</td> <td>To display the full program name with its arguments (use at last position in -o list to view full command)</td> </tr> <tr> <td><b>pid</b></td> <td>PID</td> <td>The process ID</td> </tr> <tr> <td><b>ppid</b></td> <td>PPID</td> <td>Parent process ID</td> </tr> <tr> <td><b>pri</b></td> <td>PRI</td> <td>Priority of the process</td> </tr> <tr> <td><b>state</b></td> <td>S</td> <td>see <b>s</b></td> </tr> <tr> <td><b>rss</b></td> <td>RSS</td> <td>the non-swapped physical memory that a task has used</td> </tr> <tr> <td><b>rtprio</b></td> <td>RTPRIO</td> <td>real-time priority</td> </tr> <tr> <td><b>pname</b></td> <td>Pname</td> <td>Process name</td> </tr> <tr> <td><b>tty</b></td> <td>TT</td> <td>controlling tty (terminal)</td> </tr> <tr> <td><b>uid</b></td> <td>UID</td> <td>see <b>euid</b></td> </tr> <tr> <td><b>uname</b></td> <td>USER</td> <td>see <b>euser</b></td> </tr> <tr> <td><b>vsize</b></td> <td>VSZ</td> <td>see <b>vsz</b></td> </tr> <tr> <td><b>wchan</b></td> <td>WCHAN</td> <td>name of the kernel function in which the process is sleeping</td> </tr> </table> </dd>
</dl> <h2>STANDARD FORMAT SPECIFIERS</h2>
<p>Here are the different keywords that may be used to control the output format (e.g. with option <b>-o</b>) or to sort the selected processes</p>
<p>For example: <b>pcp-ps -o pid,user,args</b></p>

<table> <tr> <td><b>CODE</b></td> <td><b>HEADER</b></td> <td><b>DESCRIPTION</b></td> </tr> <tr> <td></td> <td></td> <td></td> </tr> <tr> <td><b>pid</b></td> <td>PID</td> <td>a number representing the process ID</td> </tr> <tr> <td><b>%cpu</b></td> <td>%CPU</td> <td>%cpu utilization of the process in &quot;##.#&quot; format. Currently, it is the CPU time used divided by the time the process has been running (cputime/realtime ratio), expressed as a percentage.</td> </tr> <tr> <td><b>%mem</b></td> <td>%MEM</td> <td>%ratio of the process's resident set size to the physical memory on the machine, expressed as a percentage.</td> </tr> <tr> <td><b>args</b></td> <td>COMMAND</td> <td>Command with all its arguments as a string. Modifications to the arguments may be shown. The output in this column may contain spaces. A process marked &lt;defunct&gt; is partly dead, waiting to be fully destroyed by its parent. Sometimes the process args will be unavailable; when this happens,will instead print the executable name in brackets.</td> </tr> <tr> <td><b>class</b></td> <td>CLS</td> <td>scheduling class of the process. Field's possible values are: - not reported TS SCHED_OTHER FF SCHED_FIFO RR SCHED_RR B SCHED_BATCH ISO SCHED_ISO IDL SCHED_IDLE DLN SCHED_DEADLINE ? unknown value</td> </tr> <tr> <td><b>s</b></td> <td>S</td> <td>minimal state display. See also <b>state</b> if you want additional information displayed.</td> </tr> <tr> <td><b>euid</b></td> <td>EUID</td> <td>effective user ID.</td> </tr> <tr> <td><b>vsz</b></td> <td>VSZ</td> <td>virtual memory size of the process in KiB (1024-byte units). Device mappings are currently excluded; this is subject to change.</td> </tr> <tr> <td><b>euser</b></td> <td>EUSER</td> <td>effective user name. This will be the textual user ID, if it can be obtained and the field width permits, or a decimal representation otherwise.</td> </tr> <tr> <td><b>All</b></td> <td>N/A</td> <td>This option shows USER, PID, PPID, PRI, %CPU, %MEM, VSZ, RSS, S, START, TIME, WCHAN and COMMAND.</td> </tr>
</table>
<dl> 
<dt><b>-O <i>%mem,%cpu</i></b>, <b><b>--sort=</b><i>%mem,%cpu</i></b></dt> 
<dd>Sort the output processes by the specified column. This sorting can now be used in conjunction with the <b>-o</b> option to sort on any user-specified output column (e.g., -o pid,%mem -O %mem). The column given to -O/--sort must appear in the -o list. If the sorting column is missing from the output format, an error will be shown. (In case of an unsupported or missing field name, sorting will default to %cpu.)</dd> 
<dt><b>-d</b></dt> 
<dd>debug mode <br/> Enable debug mode, which will cause debug messages to be written to stdout.</dd> 
<dt><b>-Z</b> <i>timezone</i><b>, </b><b>--timezone=</b><i>timezone</i></dt> 
<dd>By default, <b>pcp-ps</b> reports the time of day according to the local timezone on the system where <b>pcp-ps</b> is run. The <b>-Z</b> option changes the timezone to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-z</b> , <b><b>--hostzone</b></b></dt> 
<dd>Change the reporting timezone to the local timezone at the host that is the source of the performance metrics. When replaying a PCP archive that was captured in a foreign timezone, the <b>-z</b> option would almost always be used (the default reporting timezone is the local timezone, which may not be the same as the timezone of the PCP archive).</dd> 
<dt><b>-?</b> , <b><b>--help</b></b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>NOTES</h2>
<p><b>pcp-ps</b> is inspired by the <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command and aims to be command line and output compatible with it.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>For environment variables affecting PCP tools, see <b>pmGetOptions</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pcp/">pcp</a></b>(1), <b>pcp-ps</b>(1), <b><a href="/docs/linux/man/1-python/">python</a></b>(1), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3), <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
