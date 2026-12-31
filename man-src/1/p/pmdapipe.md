---

title: "pmdapipe(1)"
name: "pmdapipe"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdapipe/"
description: "pmdapipe – command output capture performance metrics domain agent (PMDA)"
---

<p><b>pmdapipe</b> - command output capture performance metrics domain agent (PMDA)</p> <h2>SYNOPSIS</h2>
<pre><code>$PCP_PMDAS_DIR/pipe/pmdapipe [-c configfile] [-D debug] [-d domain] [-l logfile] [-m memory]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmdapipe</b> is a configurable command output monitoring Performance Metrics Domain Agent (PMDA). It can be seen as analogous to a restricted shell, where options can be passed to preset commands, and each line of their output is converted into a performance event. These events can be consumed by client tools like <b>pmval</b>(1).</p>
<p>The <b>pipe</b> PMDA exports both event-style metrics reflecting timestamped event records for text-oriented command output, as well as the more orthodox sample-style metrics such as event counts and throughput size values.</p>
<p>The PMDA is configured via a <i>configfile</i> which contains one line for each process from which output can be captured, as described in the ``CONFIGURATION'' section below.</p>
<p>A brief description of the <b>pmdapipe</b> command line options follows:</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>specifies an alternate configuration file for the PMDA. By default, a file named <i>$PCP_PMDAS_DIR/pipe/pipe.conf</i> and any files below the <i>$PCP_SYSCONF_DIR/pipe.conf.d/</i> directory are used.</dd> 
<dt><b>-d</b></dt> 
<dd>It is absolutely crucial that the performance metrics <i>domain</i> number specified here is unique and consistent. That is, <i>domain</i> should be different for every PMDA on the one host, and the same <i>domain</i> number should be used for the same PMDA on all hosts.</dd> 
<dt><b>-l</b></dt> 
<dd>Location of the log file. By default, a log file named <i>pipe.log</i> is written in the current directory of <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) when <b>pmdapipe</b> is started, i.e. <b>$PCP_LOG_DIR/pmcd</b>. If the log file cannot be created or is not writable, output is written to the standard error instead.</dd> 
<dt><b>-m</b></dt> 
<dd>Limit the physical memory used by the PMDA to buffer event records to <i>maxsize</i> bytes. As log events arrive at the PMDA, they must be buffered until individual client tools request the next batch since their previous batch of events. The default maximum is 2 megabytes.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>The set of allowed pipe commands is configured by simple text file(s). The format is a single line for each command followed by an optional access control section.</p>
<p>Blank lines and comments are permitted (even encouraged) in the configuration file. A comment begins with a ``#'' character and finishes at the end of the line.</p>
<p>Each command configuration line is of the form:</p>
<dl> 
 
<dd><i>instance</i> <i>username</i> <i>command</i> <i>options</i></dd>
</dl>
<p>Where,</p>
<dl> 
<dt><i>instance</i></dt> 
<dd>is a string identifying the pipe command, also exported as the metric instance identifier.</dd> 
<dt><i>username</i></dt> 
<dd>is the name of the user account under which the command should run (e.g. &quot;root&quot;)</dd> 
<dt><i>command</i></dt> 
<dd>is the path to the binary which will be run to generate piped output</dd> 
<dt><i>options</i></dt> 
<dd>is an optional space-separated list of parameters to pass to the <i>command</i></dd>
<dd>This <i>options</i> list may contain numeric parameters prefixed by the dollar-sign, and these will be substituted with user-supplied values at the time the <i>command</i> is run (similar to shell parameter substitution).</dd></dl>
<p>Parameters are passed as a single space-separated or comma-separated string to the <i>pipe.firehose</i> metric, using the <b>pmStore (3)</b> interface. The <b>pmval</b> command provides store access via its <b>-x</b> option. User-supplied parameters are restricted to containing alphanumeric characters.</p>
<p>The access control section of the file must start with a line of the form:</p>
<dl> 
<dt><b>[access]</b></dt> 

</dl>
<p>Leading and trailing whitespace may appear around and within the brackets and the case of the <b>access</b> keyword is ignored. No other text may appear on the line except a trailing comment.</p>
<p>Following this line, the remainder of the configuration file should contain lines that allow or disallow use of <i>commands</i> from particular users or groups.</p>
<p>User names and group names will be verified using the local <b>/etc/passwd</b> and <b>/etc/groups</b> files (or an alternative directory service), using the <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) and <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3) routines.</p>
<p>Access for users or groups are allowed or disallowed by specifying statements of the form:</p>
<dl> 
 
<dd><b>allow user</b> <i>username</i> <b>:</b> <i>instance</i> <br/> <b>disallow user</b> <i>username</i> <b>:</b> <i>instance</i> <br/> <b>allow group</b> <i>groupname</i> <b>:</b> <i>instance</i> <br/> <b>disallow group</b> <i>groupname</i> <b>:</b> <i>instance</i></dd>
</dl>
<p>The <i>username</i> and <i>groupname</i> names will be verified using the local <b>/etc/passwd</b> and <b>/etc/groups</b> files (or an alternative directory service), using the <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) and <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3) routines.</p>
<p>The wildcard ``*'' can be used to refer to all <i>instance</i> names.</p> <h2>INSTALLATION</h2>
<p>If you want access to the names, help text and values for the pipe performance metrics, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/pipe
# ./Install
</pre>
<p>This is an interactive installation process which prompts for each log file path to be monitored (or command to be run), a metric instance name to identify it, and whether access should be restricted (refer to the <b>-x</b> option to <b>pmval</b>(1) for further details).</p>
<p>If you want to undo the installation, do the following as root:</p>

<pre># cd $PCP_PMDAS_DIR/pipe
# ./Remove
</pre>
<p><b>pmdapipe</b> is launched by <b>pmcd</b> and should never be executed directly. The Install and Remove scripts notify <b>pmcd</b> when the agent is installed or removed.</p> <h2>EXAMPLES</h2>
<p>Following is a simple example of <b>pmdapipe</b> configuration and use of the pipe metrics to run the <b>btrace</b> command, by user <b>bob</b>:</p>

<pre>bob&gt; cat $PCP_PMDAS_DIR/pipe/pipe.conf
# instance      user      command
rw_syscalls     root      perf script rw-by-file $1
bdev_trace      root      btrace -w $1 /dev/$2
[access]
allow user bob : *;
allow user jane : bdev_trace;
allow group perf : rw_syscalls;
bob&gt; pmval -i bdev_trace -x '5 sda' pipe.firehose
 8,2  5  1  0.000000000 25227  A  WS 734332384 + 24 &lt;- (253,2) 734330336
 8,0  5  2  0.000000414 25227  A  WS 735358432 + 24 &lt;- (8,2) 734332384
 8,0  5  3  0.000000756 25227  Q  WS 735358432 + 24 [qemu-kvm]
 [...5 seconds worth]
bob&gt;</pre><h2>FILES</h2>
<dl> 
<dt><b>$PCP_PMCDCONF_PATH</b></dt> 
<dd>command line options used to launch <b>pmdapipe</b></dd> 
<dt><b>$PCP_PMDAS_DIR/pipe/pipe.conf</b></dt> 
<dd>default configuration file for the pipe metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/pipe/help</b></dt> 
<dd>default help text file for the pipe metrics</dd> 
<dt><b>$PCP_PMDAS_DIR/pipe/Install</b></dt> 
<dd>installation script for the <b>pmdapipe</b> agent</dd> 
<dt><b>$PCP_PMDAS_DIR/pipe/Remove</b></dt> 
<dd>undo installation script for the <b>pmdapipe</b> agent</dd> 
<dt><b>$PCP_LOG_DIR/pmcd/pipe.log</b></dt> 
<dd>default log file for error messages and other information from <b>pmdapipe</b></dd> 
<dt><b>$PCP_SYSCONF_DIR/pipe.conf.d</b></dt> 
<dd>directory containing additional configuration files for the pipe metrics</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmdapipe</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>event processing and generation, interactions with <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), client context handling, command execution</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>access controls, user and group diagnostics</td> </tr> <tr> <td style="border-right-style: solid;">appl2</td> <td><i>configfile</i> handling, bad command argument diagnostics, <b><a href="/docs/linux/man/2-select/">select</a></b>(2) handling</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b>pmval</b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3), <b><a href="/docs/linux/man/3-getgrent/">getgrent</a></b>(3), <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
