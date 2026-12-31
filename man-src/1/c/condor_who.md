---

title: "condor_who(1)"
name: "condor_who"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_who/"
description: "Display information about owners of jobs and jobs running on an execute machine"
---

<p>condor_who – HTCondor Manual</p>
<p>Display information about owners of jobs and jobs running on an execute machine</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_who [help options ] [daemon options ] [address options ] [display options ]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_who</i> queries and displays information about the user that owns the jobs running on a machine. It is intended to be run on an execute machine.</p>
<p>The options that may be supplied to <i>condor_who</i> belong to four groups:</p> <ul> <li><b>Help options</b> provide information about the <i>condor_who</i> tool.</li> <li><b>Daemon options</b> display information about HTCondor daemons rather than running jobs, and do not query the <i>condor_startd</i>.</li> <li><b>Address options</b> allow destination specification for query.</li> <li><b>Display options</b> control the formatting and which of the queried information to display.</li>
</ul><p>At any time, only one <b>help option</b>, one <b>daemon option</b> and one <b>address option</b> may be specified. Any number of <b>display options</b> may be specified.</p>
<p><i>condor_who</i> obtains its information about jobs by talking to one or more <i>condor_startd</i> daemons. So, <i>condor_who</i> must identify the command port of any <i>condor_startd</i> daemons. An <b>address option</b> provides this information. If no <b>address option</b> is given on the command line, then <i>condor_who</i> searches using this ordering:</p> <dl> 
<dt>1.</dt> 
<dd>A defined value of the environment variable <b>CONDOR_CONFIG</b> specifies the directory where log and address files are to be scanned for needed information.</dd> 
<dt>2.</dt> 
<dd>With the aim of finding all <i>condor_startd</i> daemons, <i>condor_who</i> utilizes the same algorithm it would using the <b>-allpids</b> option. The Linux <i>ps</i> or the Windows <i>tasklist</i> program obtains all PIDs. As Linux root or Windows administrator, the Linux <i>lsof</i> or the Windows <i>netstat</i> identifies open sockets and from there the PIDs of listen sockets. Correlating the two lists of PIDs results in identifying the command ports of all <i>condor_startd</i> daemons.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>(help option) Display usage information</dd> 
<dt><b>-daemons</b></dt> 
<dd>(daemon option) Display information about the daemons running on the specified machine, including the daemon's PID, IP address and command port. In this mode <i>condor_who</i> does not query <i>condor_startd</i> daemons for running jobs.</dd> 
<dt><b>-quickdaemons</b></dt> 
<dd>(daemon option) Query the <i>condor_master</i> for its readiness ClassAd and display it. If the <i>condor_master</i> is not running, report the last known <i>condor_master</i> address and the <i>condor_master</i> exit code instead. Like <b>-daemons</b>, this option does not query the <i>condor_startd</i> for running jobs.</dd> 
<dt><b>-wait-for-ready[:</b><i>seconds</i><b>]</b> <i>expression</i></dt> 
<dd>(daemon option) Query the <i>condor_master</i> for its readiness ClassAd and wait up to <i>seconds</i> seconds for the given ClassAd <i>expression</i> to evaluate to <i>true</i> against that ad. The short form <b>-wait</b> is equivalent. If the optional <i>seconds</i> timeout is omitted, <i>condor_who</i> will not wait and will simply report the current value of <i>expression</i>. As with <b>-quickdaemons</b>, the <i>condor_startd</i> is not queried for jobs.</dd> 
<dt><b>-diagnostic</b></dt> 
<dd>(help option) Display extra information helpful for debugging</dd> 
<dt><b>-verbose</b></dt> 
<dd>(help option) Display PIDs and addresses of daemons</dd> 
<dt><b>-address</b> <i>hostaddress</i></dt> 
<dd>(address option) Identify the <i>condor_startd</i> host address to query</dd> 
<dt><b>-allpids</b></dt> 
<dd>(address option) Query all local <i>condor_startd</i> daemons</dd> 
<dt><b>-logdir</b> <i>directoryname</i></dt> 
<dd>(address option) Specifies the directory containing log and address files that <i>condor_who</i> will scan to search for command ports of <i>condor_start</i> daemons to query</dd> 
<dt><b>-pid</b> <i>PID</i></dt> 
<dd>(address option) Use the given <i>PID</i> to identify the <i>condor_startd</i> daemon to query</dd> 
<dt><b>-long</b></dt> 
<dd>(display option) Display entire ClassAds</dd> 
<dt><b>-jobs</b></dt> 
<dd>(display option) Display the job ClassAds running on the <i>condor_startd</i> rather than the slot ClassAds. Useful with <b>-long</b> to inspect job attributes as seen by the execute machine.</dd> 
<dt><b>-startd</b></dt> 
<dd>(display option) Display the <i>condor_startd</i> daemon ClassAd rather than the slot ClassAds.</dd> 
<dt><b>-constraint</b> <i>expression</i></dt> 
<dd>(display option) Restrict the displayed ClassAds to those for which the ClassAd <i>expression</i> evaluates to <i>true</i>.</dd> 
<dt><b>-limit</b> <i>number</i></dt> 
<dd>(display option) Limit the number of ClassAds returned by the <i>condor_startd</i> to at most <i>number</i>.</dd> 
<dt><b>-snapshot[:</b><i>details</i><b>]</b></dt> 
<dd>(display option) Request a snapshot of the <i>condor_startd</i>'s internal state, including slot ClassAds that would not normally be advertised (for example, slots without a running job). The optional <i>details</i> argument is passed to the <i>condor_startd</i> to select which internal ClassAds are returned; the default is <b>1</b>. Most useful in combination with <b>-long</b>.</dd> 
<dt><b>-statistics</b> <i>WhichStatistics</i></dt> 
<dd>(display option) Identifies which Statistics attributes to include in the <i>condor_startd</i> ClassAd. <i>WhichStatistics</i> is specified using the same syntax as defined for STATISTICS_TO_PUBLISH &lt;href=&quot;../admin-manual/configuration/global.html#STATISTICS_TO_PUBLISH&quot;&gt;.</dd> 
<dt><b>-wide</b></dt> 
<dd>(display option) Displays fields without truncating them in order to fit screen width</dd> 
<dt><b>-format</b> <i>fmt attr</i></dt> 
<dd>(display option) Display attribute <i>attr</i> in format <i>fmt</i>. To display the attribute or expression the format must contain a single <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style conversion specifier. Attributes must be from the resource ClassAd. Expressions are ClassAd expressions and may refer to attributes in the resource ClassAd. If the attribute is not present in a given ClassAd and cannot be parsed as an expression, then the format option will be silently skipped. %r prints the unevaluated, or raw values. The conversion specifier must match the type of the attribute or expression. %s is suitable for strings such as <b>Name</b>, %d for integers such as <b>LastHeardFrom</b>, and %f for floating point numbers such as LoadAvg &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#LoadAvg&quot;&gt;. %v identifies the type of the attribute, and then prints the value in an appropriate format. %V identifies the type of the attribute, and then prints the value in an appropriate format as it would appear in the <b>-long</b> format. As an example, strings used with %V will have quote marks. An incorrect format will result in undefined behavior. Do not use more than one conversion specifier in a given format. More than one conversion specifier will result in undefined behavior. To output multiple attributes repeat the <b>-format</b> option once for each desired attribute. Like <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b>-style formats, one may include other text that will be reproduced directly. A format without any conversion specifiers may be specified, but an attribute is still required. Include a backslash followed by an 'n' to specify a line break.</dd> 
<dt><b>-autoformat[:jlhVrTY,tng]</b> <i>attr1 [attr2 ...]</i> or <b>-af[:jlhVrTY,tng]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(display option) Display attribute(s) or expression(s) formatted in a default way according to attribute types. This option takes an arbitrary number of attribute names as arguments, and prints out their values, with a space between each value and a newline character after the last value. It is like the <b>-format</b> option without format strings. <p>It is assumed that no attribute names begin with a dash character, so that the next word that begins with dash is the start of the next option. The <b>autoformat</b> option may be followed by a colon character and formatting qualifiers to deviate the output formatting from the default:</p> <p><b>j</b> print the job ID as the first field,</p> <p><b>l</b> label each field,</p> <p><b>h</b> print column headings before the first line of output,</p> <p><b>V</b> use %V rather than %v for formatting (string values are quoted),</p> <p><b>r</b> print &quot;raw&quot;, or unevaluated values,</p> <p><b>T</b> use %T formatting. Use for elapsed time values in seconds,</p> <p><b>Y</b> use %Y formatting. Use for unix timestamp values,</p> <p><b>,</b> add a comma character after each field,</p> <p><b>t</b> add a tab character before each field instead of the default space character,</p> <p><b>n</b> add a newline character after each field,</p> <p><b>g</b> add a newline character between ClassAds, and suppress spaces before each field.</p> <p>Use <b>-af:h</b> to get tabular values with headings.</p> <p>Use <b>-af:lrng</b> to get -long equivalent format.</p> <p>The newline and comma characters may not be used together. The <b>l</b> and <b>h</b> characters may not be used together.</p> </dd> 
<dt><b>-aaf[:VrTY]</b> <i>attr1 [attr2 ...]</i></dt> 
<dd>(output option) Like <b>-autoformat</b>, but instead of replacing the standard output columns, appends the specified attribute(s) as additional columns after whatever standard format or <b>-print-format* file is in</b> <b>effect.</b> <b>Accepts the **-autoformat</b> V, r, T or Y format qualifiers which will affect only the appended columns. This option allows adding extra information to the default <i>condor_status</i> output without losing the standard columns. Appended columns will use the column separator and row terminator characters from the format that is appended to.</dd> 
<dt><b>-print-format</b> <i>file</i></dt> 
<dd>Read output formatting information from the given custom print format file. see /classads/print-formats for more information about custom print format files.</dd> 
<dt><b>-banner-format</b> <i>file</i></dt> 
<dd>Read startd banner formatting information from the given custom print format file. see /classads/print-formats for more information about custom print format files.</dd> 
<dt><b>-ospool</b></dt> 
<dd>Show ospool glide-in information in the output and banner.</dd>
</dl>
<h2>EXAMPLES</h2>
<p>Example 1 Sample output from the local machine, which is running a single HTCondor job. Note that the output of the <b>PROGRAM</b> field will be truncated to fit the display, similar to the artificial truncation shown in this example output.</p> 
<pre>$ condor_who
OWNER                    CLIENT            SLOT JOB RUNTIME    PID    PROGRAM
smith1@crane.cs.wisc.edu crane.cs.wisc.edu    2 320.0 0+00:00:08 7776 D:\scratch\condor\execut
</pre>
<dl> 
<dt><b>Example 2 Sample output from a machine on a SLURM cluster that is running a glide-in</b></dt> 
<dd>which is running 9 user jobs.</dd>
</dl>
<pre>bash-5.1$ condor_who -allpids -ospool
Batch System : SLURM
Batch Job    : 331297
Birthdate    : 2025-03-27 14:45:19
Temp Dir     : /var/lib/condor/execute/osuser/glidein_dir/tmp
Startd : glidein_xxx@bigiron.wisc.edu PID 1596342 has 9 job(s) running:
PROJECT               USER        AP_HOSTNAME         JOBID         RUNTIME    MEMORY    DISK      CPUs EFCY PID     STARTER
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.11   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613124 1602401
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.32   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613127 1602402
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.34   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613123 1602403
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.36   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613119 1602404
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.39   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613148 1602409
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.44   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613154 1602411
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.45   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613529 1602414
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.48   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613528 1602415
UWMadison_CHTCFellows smith1      crane.cs.wisc.edu   15611212.49   0+01:42:14  128.0 MB    2.0 MB    1 0.00 1613575 1602419
</pre>
<p>Example 3 Verbose sample output.</p> 
<pre>$ condor_who -verbose
LOG directory &quot;D:\scratch\condor\master\test/log&quot;
Daemon       PID      Exit       Addr                     Log, Log.Old
------       ---      ----       ----                     ---, -------
Collector    6788                &lt;192.0.2.32:7977&gt; CollectorLog, CollectorLog.old
Credd        8148                &lt;192.0.2.32:9620&gt; CredLog, CredLog.old
Master       5976                &lt;192.0.2.32:64980&gt; MasterLog,
Match MatchLog, MatchLog.old
Negotiator   6600 NegotiatorLog, NegotiatorLog.old
Schedd       6336                &lt;192.0.2.32:64985&gt; SchedLog, SchedLog.old
Shadow ShadowLog,
Slot1 StarterLog.slot1,
Slot2        7272                &lt;192.0.2.32:65026&gt; StarterLog.slot2,
Slot3 StarterLog.slot3,
Slot4 StarterLog.slot4,
SoftKill SoftKillLog,
Startd       7416                &lt;192.0.2.32:64984&gt; StartLog, StartLog.old
Starter StarterLog,
TOOL                                                      TOOLLog,
OWNER                    CLIENT            SLOT JOB RUNTIME    PID    PROGRAM
smith1@crane.cs.wisc.edu crane.cs.wisc.edu    2 320.0 0+00:01:28 7776 D:\scratch\condor\execut
</pre>
<h2>EXIT STATUS</h2>
<p><i>condor_who</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
