---

title: "pmie(1)"
name: "pmie"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmie/"
description: "pmie – inference engine for performance metrics"
---

<p><b>pmie</b> - inference engine for performance metrics</p> <h2>SYNOPSIS</h2>
<pre><code>pmie [-bCdeFfPqvVWxXz?] [-a archive] [-A align] [-c config] [-D debug] [-h host] [-l logfile] [-m note] [-j stompfile] [-n pmnsfile] [-o format] [-O offset] [-S starttime] [-t interval] [-T endtime] [-U username] [-Z timezone] [filename ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmie</b> accepts a collection of arithmetic, logical, and rule expressions to be evaluated at specified frequencies. The base data for the expressions consists of performance metrics values delivered in real-time from any host running the Performance Metrics Collection Daemon (PMCD), or using historical data from Performance Co-Pilot (PCP) archives.</p>
<p>As well as computing arithmetic and logical values, <b>pmie</b> can execute actions (popup alarms, write system log messages, and launch programs) in response to specified conditions. Such actions are extremely useful in detecting, monitoring and correcting performance related problems.</p>
<p>The expressions to be evaluated are read from configuration files specified by one or more <i>filename</i> arguments. In the absence of any <i>filename</i>, expressions are read from standard input.</p>
<p>Output from <b>pmie</b> is directed to standard output and standard error as follows:</p>
<dl> 
<dt><b>stdout</b></dt> 
<dd>Expression values printed in the verbose <b>-v</b> mode and the output of <b>print</b> actions.</dd> 
<dt><b>stderr</b></dt> 
<dd>Error and warning messages for any syntactic or semantic problems during expression parsing, and any semantic or performance metrics availability problems during expression evaluation.</dd>
</dl> <h2>OPTIONS</h2>
<p>The available command line options are:</p>
<dl> 
<dt><b>-a</b> <i>archive</i>, <b>--archive</b>=<i>archive</i></dt> 
<dd><i>archive</i> which is a comma-separated list of names, each of which may be the base name of an archive or the name of a directory containing one or more archives written by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1). Multiple instances of the <b>-a</b> flag may appear on the command line to specify a list of sets of archives. In this case, it is required that only one set of archives be present for any one host. Also, any explicit host names occurring in a <b>pmie</b> expression must match the host name recorded in one of the archive labels. In the case of multiple sets of archives, timestamps recorded in the archives are used to ensure temporal consistency.</dd> 
<dt><b>-A</b> <i>align</i>, <b>--align</b>=<i>align</i></dt> 
<dd>Force the initial time window to be aligned on the boundary of a natural time unit <i>align</i>. Refer to <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for a complete description of the syntax for <i>align</i>.</dd> 
<dt><b>-b</b>, <b>--buffer</b></dt> 
<dd>Output will be line buffered and standard output is attached to standard error. This is most useful for background execution in conjunction with the <b>-l</b> option. The <b>-b</b> option is always used for <b>pmie</b> instances launched from <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1).</dd> 
<dt><b>-c</b> <i>config</i>, <b>--config</b>=<i>config</i></dt> 
<dd>An alternative to specifying <i>filename</i> at the end of the command line.</dd> 
<dt><b>-C</b>, <b>--check</b></dt> 
<dd>Parse the configuration file(s) and exit before performing any evaluations. Any errors in the configuration file are reported.</dd> 
<dt><b>-d</b>, <b>--interact</b></dt> 
<dd>Normally <b>pmie</b> would be launched as a non-interactive process to monitor and manage the performance of one or more hosts. Given the <b>-d</b> flag however, execution is interactive and the user is presented with a menu of options. Interactive mode is useful mainly for debugging new expressions.</dd> 
<dt><b>-e</b>, <b>--timestamp</b></dt> 
<dd>When used with <b>-V</b>, <b>-v</b> or <b>-W</b>, this option forces timestamps to be reported with each expression. The timestamps are in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format, enclosed in parenthesis and appear after the expression name and before the expression value, e.g. <pre>	expr_1 (Tue Feb  6 19:55:10 2001): 12</pre> </dd> 
<dt><b>-f</b>, <b>--foreground</b></dt> 
<dd>If the <b>-l</b> option is specified and there is no <b>-a</b> option (i.e. real-time monitoring) then <b>pmie</b> is run as a daemon in the background (in all other cases foreground is the default). The <b>-f</b> (and <b>-F</b>, see below) options force <b>pmie</b> to be run in the foreground, independent of any other options.</dd> 
<dt><b>-F</b>, <b>--systemd</b></dt> 
<dd>Like <b>-f</b>, the <b>-F</b> option runs <b>pmie</b> in the foreground, but also does some housekeeping (like create a pid file, change user id and notify <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) when <b>pmie</b> has started or is shutting down). This is intended for use when <b>pmie</b> is launched from <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) and the daemonising has already been done. The <b>-f</b> and <b>-F</b> options are mutually exclusive.</dd> 
<dt><b>-h</b> <i>host</i>, <b>--host</b>=<i>host</i></dt> 
<dd>By default performance data is fetched from the local host (in real-time mode) or the host for the first named set of archives on the command line (in archive mode). The <i>host</i> argument overrides this default. It does not override hosts explicitly named in the expressions being evaluated. The <i>host</i> argument is interpreted as a connection specification for <i>pmNewContext</i>, and is later mapped to the remote pmcd's self-reported host name for reporting purposes. See also the %h vs. %c substitutions in rule action strings below.</dd> 
<dt><b>-j</b> <i>file</i></dt> 
<dd>An alternative STOMP protocol configuration is loaded from <i>stompfile</i>. If this option is not used, and the <i>stomp</i> action is used in any rule, the default location <i>$PCP_SYSCONF_DIR/pmie/config/stomp</i> will be used.</dd> 
<dt><b>-l</b> <i>logfile</i>, <b>--logfile</b>=<i>logfile</i></dt> 
<dd>Standard error is sent to <i>logfile</i>.</dd> 
<dt><b>-m</b> <i>note</i>, <b>--note</b>=<i>note</i></dt> 
<dd>Used to indicate where <b>pmie</b> has been launched from, e.g. <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1) and <b>pmie_daily</b>(1) use <b>-m pmie_check</b> and this is used by <b>pmie</b> to determine if it needs to be restarted should the PMCD hostname change, as described in the HOSTNAME CHANGES section below.</dd> 
<dt><b>-n</b> <i>pmnsfile</i>, <b>--namespace</b>=<i>pmnsfile</i></dt> 
<dd>An alternative Performance Metrics Name Space (PMNS) is loaded from the file <i>pmnsfile</i>.</dd> 
<dt><b>-o</b> <i>format</i>, <b>--format</b>=<i>format</i></dt> 
<dd>When precessing performance data from an archive, the <b>-o</b> option may be used to specify an alternate output <i>format</i> when a rule action is executed. See the <b>DIFFERENCES IN HOST AND ARCHIVE MODES</b> section for a description of how the output <i>format</i> may be constructed.</dd> 
<dt><b>-O</b> <i>origin</i>, <b>--origin</b>=<i>origin</i></dt> 
<dd>Specify the <i>origin</i> of the time window. See <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for complete description of this option.</dd> 
<dt><b>-P</b>, <b>--primary</b></dt> 
<dd>Identifies this as the primary <b>pmie</b> instance for a host. See the ``AUTOMATIC RESTART'' section below for further details.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppresses diagnostic messages that would be printed to standard output by default, especially the &quot;evaluator exiting&quot; message as this can confuse scripts.</dd> 
<dt><b>-S</b> <i>starttime</i>, <b>--start</b>=<i>starttime</i></dt> 
<dd>Specify the <i>starttime</i> of the time window. See <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for complete description of this option.</dd> 
<dt><b>-t</b> <i>interval</i>, <b>--interval</b>=<i>interval</i></dt> 
<dd>The <i>interval</i> argument follows the syntax described in <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), and in the simplest form may be an unsigned integer (the implied units in this case are seconds). The value is used to determine the sample interval for expressions that do not explicitly set their sample interval using the <b>pmie</b> variable delta described below. The default is 10.0 seconds.</dd> 
<dt><b>-T</b> <i>endtime</i>, <b>--finish</b>=<i>endtime</i></dt> 
<dd>Specify the <i>endtime</i> of the time window. See <b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1) for complete description of this option.</dd> 
<dt><b>-U</b> <i>username</i>, <b>--username</b>=<i>username</i></dt> 
<dd>User account under which to run <b>pmie</b>. The default is the current user account for interactive use. When run as a daemon, the unprivileged &quot;pcp&quot; account is used in current versions of PCP, but in older versions the superuser account (&quot;root&quot;) was used by default.</dd> 
<dt><b>-v</b></dt> 
<dd>Unless one of the verbose options <b>-V</b>, <b>-v</b> or <b>-W</b> appears on the command line, expressions are evaluated silently, the only output is as a result of any actions being executed. In the verbose mode, specified using the <b>-v</b> flag, the value of each expression is printed as it is evaluated. The values are in canonical units; bytes in the dimension of ``space'', seconds in the dimension of ``time'' and events in the dimension of ``count''. See <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for details of the supported dimension and scaling mechanisms for performance metrics. The verbose mode is useful in monitoring the value of given expressions, evaluating derived performance metrics, passing these values on to other tools for further processing and in debugging new expressions.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>This option has the same effect as the <b>-v</b> option, except that the name of the host and instance (if applicable) are printed as well as expression values.</dd> 
<dt><b>-W</b></dt> 
<dd>This option has the same effect as the <b>-V</b> option described above, except that for boolean expressions, only those names and values that make the expression true are printed. These are the same names and values accessible to rule actions as the %h, %i, %c and %v bindings, as described below.</dd> 
<dt><b>-x</b>, <b>--secret-agent</b></dt> 
<dd>Execute in domain agent mode. This mode is used within the Performance Co-Pilot product to derive values for summary metrics, see <b><a href="/docs/linux/man/1-pmdasummary/">pmdasummary</a></b>(1). Only restricted functionality is available in this mode (expressions with actions may <b>not</b> be used).</dd> 
<dt><b>-X</b>, <b>--secret-applet</b></dt> 
<dd>Run in secret applet mode (thin client).</dd> 
<dt><b>-z</b>, <b>--hostzone</b></dt> 
<dd>Change the reporting timezone to the timezone of the host that is the source of the performance metrics, as identified via either the <b>-h</b> option or the first named set of archives (as described above for the <b>-a</b> option).</dd> 
<dt><b>-Z</b> <i>timezone</i>, <b>--timezone</b>=<i>timezone</i></dt> 
<dd>Change the reporting timezone to <i>timezone</i> in the format of the environment variable <b>TZ</b> as described in <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display usage message and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example expressions demonstrate some of the capabilities of the inference engine.</p>
<p>The directory <i>$PCP_DEMOS_DIR/pmie</i> contains a number of other annotated examples of <b>pmie</b> expressions.</p>
<p>The variable delta controls expression evaluation frequency. Specify that subsequent expressions be evaluated once a second, until further notice:</p>

<pre>delta = 1 sec;
</pre>
<p>If the total context switch rate exceeds 10000 per second per CPU, then display an alarm notifier:</p>

<pre>kernel.all.pswitch / hinv.ncpu &gt; 10000 count/sec
-&gt; alarm &quot;high context switch rate %v&quot;;
</pre>
<p>If the high context switch rate is sustained for 10 consecutive samples, then launch <b><a href="/docs/linux/man/1-top/">top</a></b>(1) in an <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1) window to monitor processes, but do this at most once every 5 minutes:</p>

<pre>all_sample (
    kernel.all.pswitch @0..9 &gt; 10 Kcount/sec * hinv.ncpu
) -&gt; shell 5 min &quot;xterm -e 'top'&quot;;
</pre>
<p>The following rules are evaluated once every 20 seconds:</p>

<pre>delta = 20 sec;
</pre>
<p>If any disk is performing more than 60 I/Os per second, then print a message identifying the busy disk to standard output and launch <b>dkvis</b>(1):</p>

<pre>some_inst (
    disk.dev.total &gt; 60 count/sec
) -&gt; print &quot;busy disks:&quot; &quot; %i&quot; &amp;
     shell 5 min &quot;dkvis&quot;;
</pre>
<p>Refine the preceding rule to apply only between the hours of 9am and 5pm, and to require 3 of 4 consecutive samples to exceed the threshold before executing the action:</p>

<pre>$hour &gt;= 9 &amp;&amp; $hour &lt;= 17 &amp;&amp;
some_inst (
  75 %_sample (
    disk.dev.total @0..3 &gt; 60 count/sec
  )
) -&gt; print &quot;disks busy for 20 sec:&quot; &quot; [%h]%i&quot;;
</pre>
<p>The following two rules are evaluated once every 10 minutes:</p>

<pre>delta = 10 min;
</pre>
<p>If either the / or the /usr filesystem is more than 95% full, display an alarm popup, but not if it has already been displayed during the last 4 hours:</p>

<pre>filesys.free #'/dev/root' /
    filesys.capacity #'/dev/root' &lt; 0.05
-&gt; alarm 4 hour &quot;root filesystem (almost) full&quot;;
filesys.free #'/dev/usr' /
    filesys.capacity #'/dev/usr' &lt; 0.05
-&gt; alarm 4 hour &quot;/usr filesystem (almost) full&quot;;
</pre>
<p>The following rule requires a machine that supports the lmsensors metrics. If the machine environment temperature rises more than 2 degrees over a 10 minute interval, write an entry in the system log:</p>

<pre>lmsensors.coretemp_isa.temp1 @0 - lmsensors.coretemp_isa.temp1 @1 &gt; 2
-&gt; alarm &quot;temperature rising fast&quot; &amp;
   syslog &quot;machine room temperature rise alarm&quot;;
</pre>
<p>And something interesting if you have performance problems with your Oracle database:</p>

<pre>// back to 30sec evaluations
delta = 30 sec;
sid = &quot;ptg1&quot;;		# $ORACLE_SID setting
lid = &quot;223&quot;;		# latch ID from v$latch
lru = &quot;#'$sid/$lid cache buffers lru chain'&quot;;
host = &quot;:moomba.melbourne.sgi.com&quot;;
gets = &quot;oracle.latch.gets $host $lru&quot;;
total = &quot;oracle.latch.gets $host $lru +
         oracle.latch.misses $host $lru +
         oracle.latch.immisses $host $lru&quot;;
$total &gt; 100 &amp;&amp; $gets / $total &lt; 0.2
-&gt; alarm &quot;high lru latch contention in database $sid&quot;;
</pre>
<p>The following <b>ruleset</b> will emit exactly one message depending on the availability and value of the 1-minute load average.</p>

<pre>delta = 1 minute;
ruleset
     kernel.all.load #'1 minute' &gt; 10 * hinv.ncpu -&gt;
         print &quot;extreme load average %v&quot;
else kernel.all.load #'1 minute' &gt; 2 * hinv.ncpu -&gt;
         print &quot;moderate load average %v&quot;
unknown -&gt;
         print &quot;load average unavailable&quot;
otherwise -&gt;
         print &quot;load average OK&quot;
;
</pre>
<p>The following rule will emit a message when some filesystem is more than 75% full and is filling at a rate that if sustained would fill the filesystem to 100% in less than 30 minutes.</p>

<pre>some_inst (
    100 * filesys.used / filesys.capacity &gt; 75 &amp;&amp;
    filesys.used + 30min * (rate filesys.used) &gt; filesys.capacity
) -&gt; print &quot;filesystem will be full within 30 mins:&quot; &quot; %i&quot;;
</pre>
<p>If the metric mypmda.errors counts errors then the following rule will emit a message if the rate of errors exceeds 1 per second provided the error count is less than 100.</p>

<pre>mypmda.errors &gt; 1 &amp;&amp; instant mypmda.errors &lt; 100
-&gt; print &quot;high error rate: %v&quot;;
</pre> <h2>QUICK START</h2>
<p>The <b>pmie</b> specification language is powerful and large.</p>
<p>To expedite rapid development of <b>pmie</b> rules, the <b><a href="/docs/linux/man/1-pmieconf/">pmieconf</a></b>(1) tool provides a facility for generating a <b>pmie</b> configuration file from a set of generalized <b>pmie</b> rules. The supplied set of rules covers a wide range of performance scenarios.</p>
<p>The <i>Performance Co-Pilot User's and Administrator's Guide</i> provides a detailed tutorial-style chapter covering <b>pmie</b>.</p> <h2>EXPRESSION SYNTAX</h2>
<p>This description is terse and informal. For a more comprehensive description see the <i>Performance Co-Pilot User's and Administrator's Guide</i>.</p>
<p>A <b>pmie</b> specification is a sequence of semicolon terminated expressions.</p>
<p>The sequence ``//'' introduces a comment and all text from here to the end of the current input line will be ignored.</p>
<p>Basic operators are modeled on the arithmetic, relational and Boolean operators of the C programming language. Precedence rules are as expected, although the use of parentheses is encouraged to enhance readability and remove ambiguity.</p>
<p>Operands are performance metric names (see <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5)) and the normal literal constants.</p>
<p>Operands involving performance metrics may produce sets of values, as a result of enumeration in the dimensions of <b>hosts</b>, <b>instances</b> and <b>time</b>. Special qualifiers may appear after a performance metric name to define the enumeration in each dimension. For example,</p>
<p> <br/> kernel.percpu.cpu.user :foo :bar #cpu0 @0..2 <br/>
</p>
<p>defines 6 values corresponding to the time spent executing in user mode on CPU 0 on the hosts ``foo'' and ``bar'' over the last 3 consecutive samples. The default interpretation in the absence of <b>:</b> (host), <b>#</b> (instance) and <b>@</b> (time) qualifiers is all instances at the most recent sample time for the default source of PCP performance metrics.</p>
<p>Host and instance names that do not follow the rules for variables in programming languages, i.e. alphabetic optionally followed by alphanumerics, should be enclosed in single quotes.</p>
<p>Expression evaluation follows the law of ``least surprises''. Where performance metrics have the semantics of a counter, <b>pmie</b> will automatically convert to a rate based upon consecutive samples and the time interval between these samples. All numeric expressions are evaluated in double precision, and where appropriate, automatically scaled into canonical units of ``bytes'', ``seconds'' and ``counts''. Note that metrics defined over extra units like ``temperature'' or ``voltage'' are not scaled into canonical units.</p>
<p>A <b>rule</b> is a special form of expression that specifies a condition or logical expression, a special operator (<b>-&gt;</b>) and actions to be performed when the condition is found to be true.</p>
<p>The following table summarizes the basic <b>pmie</b> operators:</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Operators</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">+ - * /</td> <td>Arithmetic</td> </tr> <tr> <td style="border-right-style: solid;">&lt; &lt;= == &gt;= &gt; !=</td> <td>Relational (value comparison)</td> </tr> <tr> <td style="border-right-style: solid;">! &amp;&amp; ||</td> <td>Boolean</td> </tr> <tr> <td style="border-right-style: solid;">-&gt;</td> <td>Rule</td> </tr> <tr> <td style="border-right-style: solid;"><b>rising</b></td> <td>Boolean, false to true transition</td> </tr> <tr> <td style="border-right-style: solid;"><b>falling</b></td> <td>Boolean, true to false transition</td> </tr> <tr> <td style="border-right-style: solid;"><b>rate</b></td> <td>Explicit rate conversion (rarely required)</td> </tr> <tr> <td style="border-right-style: solid;"><b>instant</b></td> <td>No automatic rate conversion (rarely required)</td> </tr>
</table>
<p>All operators are supported for numeric-valued operands and expressions. For string-valued operands, namely literal string constants enclosed in double quotes or metrics with a data type of string (<b>PM_TYPE_STRING</b>), <b>only</b> the operators <b>==</b> and <b>!=</b> are supported.</p>
<p>The <b>rate</b> and <b>instant</b> operators are the logical inverse of one another, so an arithmetic expression <i>expr</i> is equal to <b>rate instant</b> <i>expr</i>. The more useful cases involve using <b>rate</b> with a metric that is not a counter to determine the rate of change over time or <b>instant</b> with a metric that is a counter to determine if the current value is above or below some threshold.</p>
<p>Aggregate operators may be used to aggregate or summarize along one dimension of a set-valued expression. The following aggregate operators map from a logical expression to a logical expression of lower dimension.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Operators</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">some_inst some_host some_sample</td> <td style="border-right-style: solid;">Existential</td> <td>True if at least one set member is true in the associated dimension</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">all_inst all_host all_sample</td> <td style="border-right-style: solid;">Universal</td> <td>True if all set members are true in the associated dimension</td> </tr> <tr> <td style="border-right-style: solid;"><i>N</i><b>%_inst </b><i>N</i><b>%_host </b><i>N</i><b>%_sample</b></td> <td style="border-right-style: solid;">Percentile</td> <td>True if at least <i>N</i> percent of set members are true in the associated dimension</td> </tr>
</table>
<p>The following instantial operators may be used to filter or limit a set-valued logical expression, based on regular expression matching of instance names. The logical expression must be a set involving the dimension of instances, and the regular expression is of the form used by <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1) or the Extended Regular Expressions of <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3).</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Operators</td> <td style="text-align: center;">Explanation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">match_inst</td> <td>For each value of the logical expression that is ``true'', the result is ``true'' if the associated instance name matches the regular expression. Otherwise the result is ``false''.</td> </tr> <tr> <td style="border-right-style: solid;">nomatch_inst</td> <td>For each value of the logical expression that is ``true'', the result is ``true'' if the associated instance name does <b>not</b> match the regular expression. Otherwise the result is ``false''.</td> </tr>
</table>
<p>For example, the expression below will be ``true'' for disks attached to controllers 2 or 3 performing more than 20 operations per second:</p>
<pre>match_inst &quot;^dks[23]d&quot; disk.dev.total &gt; 20;
</pre>
<p>The following aggregate operators map from an arithmetic expression to an arithmetic expression of lower dimension.</p>

<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Operators</td> <td style="text-align: center; border-right-style: solid;">Type</td> <td style="text-align: center;">Explanation</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">min_inst min_host min_sample</td> <td style="border-right-style: solid;">Extrema</td> <td>Minimum value across all set members in the associated dimension</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">max_inst max_host max_sample</td> <td style="border-right-style: solid;">Extrema</td> <td>Maximum value across all set members in the associated dimension</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">sum_inst sum_host sum_sample</td> <td style="border-right-style: solid;">Aggregate</td> <td>Sum of values across all set members in the associated dimension</td> </tr> <tr> <td style="border-right-style: solid;">avg_inst avg_host avg_sample</td> <td style="border-right-style: solid;">Aggregate</td> <td>Average value across all set members in the associated dimension</td> </tr>
</table>
<p>The aggregate operators count_inst, count_host and count_sample map from a logical expression to an arithmetic expression of lower dimension by counting the number of set members for which the expression is true in the associated dimension.</p>
<p>For action rules, the following actions are defined:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">Operators</td> <td style="text-align: center;">Explanation</td> </tr> <tr> <td style="border-right-style: solid;">alarm</td> <td>Raise a visible alarm with <b>xconfirm</b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">print</td> <td>Display on standard output</td> </tr> <tr> <td style="border-right-style: solid;">shell</td> <td>Execute with <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1)</td> </tr> <tr> <td style="border-right-style: solid;">stomp</td> <td>Send a STOMP message to a JMS server</td> </tr> <tr> <td style="border-right-style: solid;">syslog</td> <td>Append a message to system log file</td> </tr>
</table>
<p>Multiple actions may be separated by the &amp; and | operators to specify respectively sequential execution (both actions are executed) and alternate execution (the second action will only be executed if the execution of the first action returns a non-zero error status.</p>
<p>Arguments to actions are an optional suppression time, and then one or more expressions (a string is an expression in this context). Strings appearing as arguments to an action may include the following special selectors that will be replaced at the time the action is executed.</p>
<dl> 
<dt><b>%h</b></dt> 
<dd>Host name(s) that make the left-most top-level expression in the condition true.</dd> 
<dt><b>%c</b></dt> 
<dd>Connection specification string(s) or files for a PCP tool to reach the hosts or archives that make the left-most top-level expression in the condition true.</dd> 
<dt><b>%i</b></dt> 
<dd>Instance(s) that make the left-most top-level expression in the condition true.</dd> 
<dt><b>%v</b></dt> 
<dd>One value from the left-most top-level expression in the condition for each host and instance pair that makes the condition true.</dd>
</dl>
<p>Note that expansion of the special selectors is done by repeating the whole argument once for each unique binding to any of the qualifying special selectors. For example if a rule were true for the host <b>mumble</b> with instances <b>grunt</b> and <b>snort</b>, and for host <b>fumble</b> the instance <b>puff</b> makes the rule true, then the action</p>
<pre>...
-&gt; shell myscript &quot;Warning: %h:%i busy &quot;;
</pre><p>will execute <b>myscript</b> with the argument string &quot;Warning: mumble:grunt busy Warning: mumble:snort busy Warning: fumble:puff busy&quot;.</p><p>By comparison, if the action</p>
<pre>...
-&gt; shell myscript &quot;Warning! busy:&quot; &quot; %h:%i&quot;;
</pre><p>were executed under the same circumstances, then <b>myscript</b> would be executed with the argument string &quot;Warning! busy: mumble:grunt mumble:snort fumble:puff&quot;.</p><p>The semantics of the expansion of the special selectors leads to a common usage pattern in an action, where one argument is a constant (contains no special selectors) the second argument contains the desired special selectors with minimal separator characters, and an optional third argument provides a constant postscript (e.g. to terminate any argument quoting from the first argument). If necessary post-processing (e.g. in <b>myscript</b>) can provide the necessary enumeration over each unique expansion of the string containing just the special selectors.</p>
<p>For complex conditions, the bindings to these selectors is not obvious. It is strongly recommended that <b>pmie</b> be used in the debugging mode (specify the <b>-W</b> command line option in particular) during rule development.</p> <h2>BOOLEAN EXPRESSIONS</h2>
<p><b>pmie</b> expressions that have the semantics of a Boolean, e.g. foo.bar &gt; 10 or <b>some_inst</b> ( my.table &lt; 0 ) are assigned the values <b>true</b> or <b>false</b> or <b>unknown</b>. A value is <b>unknown</b> if one or more of the underlying metric values is unavailable, e.g. <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on the host cannot be contacted, the metric is not in the PCP archive, no values are currently available, insufficient values have been fetched to allow a rate converted value to be computed or insufficient values have been fetched to instantiate the required number of samples in the temporal domain.</p>
<p>Boolean operators follow the normal rules of Kleene logic (aka 3-valued logic) when combining values that include <b>unknown</b>:</p>
<table style="border-style: solid;"> <tr> <td colspan="2" rowspan="3" style="text-align: center; border-right-style: solid;">A <b>and</b> B</td> <td colspan="3" style="text-align: center;">B</td> </tr> <tr> <td colspan="3" style="text-align: center;"></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr> <tr> <td rowspan="5" style="text-align: center; border-right-style: solid;">A</td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center;"></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>false</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center;"></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>unknown</b></td> <td style="text-align: center; border-right-style: solid;"><b>unknown</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr>
</table>
<table style="border-style: solid;"> <tr> <td colspan="2" rowspan="3" style="text-align: center; border-right-style: solid;">A <b>or</b> B</td> <td colspan="3" style="text-align: center;">B</td> </tr> <tr> <td colspan="3" style="text-align: center;"></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr> <tr> <td rowspan="5" style="text-align: center; border-right-style: solid;">A</td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center;"><b>true</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center;"></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center; border-right-style: solid;"></td> <td style="text-align: center;"></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>unknown</b></td> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center; border-right-style: solid;"><b>unknown</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;">A</td> <td style="text-align: center;"><b>not</b> A</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>true</b></td> <td style="text-align: center;"><b>false</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: center; border-right-style: solid;"><b>false</b></td> <td style="text-align: center;"><b>true</b></td> </tr> <tr> <td style="text-align: center; border-right-style: solid;"><b>unknown</b></td> <td style="text-align: center;"><b>unknown</b></td> </tr>
</table> <h2>RULESETS</h2>
<p>The <b>ruleset</b> clause is used to define a set of rules and actions that are evaluated in order until some action is executed, at which point the remaining rules and actions are skipped until the <b>ruleset</b> is again scheduled for evaluation. The keyword <b>else</b> is used to separate rules. After one or more regular rules (with a predicate and an action), a <b>ruleset</b> may include an optional <br/> <b>unknown</b> -&gt; action <br/> clause, optionally followed by a <br/> <b>otherwise</b> -&gt; action <br/> clause.</p>
<p>If all of the predicates in the rules evaluate to <b>unknown</b> and an <b>unknown</b> clause has been specified then action associated with the <b>unknown</b> clause will be executed.</p>
<p>If no rule predicate is <b>true</b> and the <b>unknown</b> action is either not specified or not executed and an <b>otherwise</b> clause has been specified, then the action associated with the <b>otherwise</b> clause will be executed.</p> <h2>SCALE FACTORS</h2>
<p>Scale factors may be appended to arithmetic expressions and force linear scaling of the value to canonical units. Simple scale factors are constructed from the keywords: <b>nanosecond</b>, <b>nanosec</b>, <b>nsec</b>, <b>microsecond</b>, <b>microsec</b>, <b>usec</b>, <b>millisecond</b>, <b>millisec</b>, <b>msec</b>, <b>second</b>, <b>sec</b>, <b>minute</b>, <b>min</b>, <b>hour</b>, <b>byte</b>, <b>Kbyte</b>, <b>Mbyte</b>, <b>Gbyte</b>, <b>Tbyte</b>, <b>count</b>, <b>Kcount</b> and <b>Mcount</b>, and the operator /, for example ``<b>Kbytes / hour</b>''.</p>
<p>Metrics defined over extra units like ``temperature'' or ``voltage'' may have a very wide variety of possible scales, but there is no support in <b>pmie</b> for keywords to effect scaling, so expressions must use explicit scaling, e.g. <br/> <b>this.temp.celsius</b> &gt;= (<b>other.temp.fahrenheit</b> - 32) * 5 / 9 <br/>
</p> <h2>MACROS</h2>
<p>Macros are defined using expressions of the form:</p>
<p> <br/> <i>name</i> = <i>constexpr</i>; <br/>
</p>
<p>Where <i>name</i> follows the normal rules for variables in programming languages, i.e. alphabetic optionally followed by alphanumerics. <i>constexpr</i> must be a constant expression, either a string (enclosed in double quotes) or an arithmetic expression optionally followed by a scale factor.</p>
<p>Macros are expanded when their name, prefixed by a dollar ($) appears in an expression, and macros may be nested within a <i>constexpr</i> string.</p>
<p>The following reserved macro names are understood.</p>
<dl> 
<dt><b>minute</b></dt> 
<dd>Current minute of the hour.</dd> 
<dt><b>hour</b></dt> 
<dd>Current hour of the day, in the range 0 to 23.</dd> 
<dt><b>day</b></dt> 
<dd>Current day of the month, in the range 1 to 31.</dd> 
<dt><b>month</b></dt> 
<dd>Current month of the year, in the range 0 (January) to 11 (December).</dd> 
<dt><b>year</b></dt> 
<dd>Current year.</dd> 
<dt><b>day_of_week</b></dt> 
<dd>Current day of the week, in the range 0 (Sunday) to 6 (Saturday).</dd> 
<dt><b>delta</b></dt> 
<dd>Sample interval in effect for this expression.</dd>
</dl>
<p>Dates and times are presented in the reporting time zone (see description of <b>-Z</b> and <b>-z</b> command line options above).</p> <h2>AUTOMATIC RESTART</h2>
<p>It is often useful for <b>pmie</b> processes to be started and stopped when the local host is booted or shutdown, or when they have been detected as no longer running (when they have unexpectedly exited for some reason). Refer to <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1) for details on automating this process.</p>
<p>Optionally, each system running <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) may also be configured to run a ``primary'' <b>pmie</b> instance. This <b>pmie</b> instance is launched by <b>$PCP_RC_DIR/pmie</b>, and is affected by the files <i>$PCP_SYSCONF_DIR/pmie/control</i>, <i>$PCP_SYSCONF_DIR/pmie/control</i>.d (use <b><a href="/docs/linux/man/8-chkconfig/">chkconfig</a></b>(8), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) or similar platform-specific commands to activate or disable the primary <b>pmie</b> instance) and <i>$PCP_VAR_DIR/config/pmie/config.default</i> (the default initial configuration file for the primary <b>pmie</b>).</p>
<p>The primary <b>pmie</b> instance is identified by the <b>-P</b> option. There may be at most one ``primary'' <b>pmie</b> instance on each system. The primary <b>pmie</b> instance (if any) must be running on the same host as the <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) to which it connects (if any), so the <b>-h</b> and <b>-P</b> options are mutually exclusive.</p> <h2>EVENT MONITORING</h2>
<p>It is common for production systems to be monitored in a central location. Traditionally on UNIX systems this has been performed by the system log facilities - see <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1), and <b>syslogd</b>(1). On Windows, communication with the system event log is handled by <b>pcp-eventlog</b>(1).</p>
<p><b>pmie</b> fits into this model when rules use the <i>syslog</i> action. Note that if the action string begins with -p (priority) and/or -t (tag) then these are extracted from the string and treated in the same way as in <b><a href="/docs/linux/man/1-logger/">logger</a></b>(1) and <b>pcp-eventlog</b>(1).</p>
<p>However, it is common to have other event monitoring frameworks also, into which you may wish to incorporate performance events from <b>pmie</b>. You can often use the <i>shell</i> action to send events to these frameworks, as they usually provide their a program for injecting events into the framework from external sources.</p>
<p>A final option is use of the <i>stomp</i> (Streaming Text Oriented Messaging Protocol) action, which allows <b>pmie</b> to connect to a central JMS (Java Messaging System) server and send events to the PMIE topic. Tools can be written to extract these text messages and present them to operations people (via desktop popup windows, etc). Use of the <i>stomp</i> action requires a stomp configuration file to be setup, which specifies the location of the JMS server host, port number, and username/password.</p>
<p>The format of this file is as follows:</p>

<pre>host=messages.sgi.com   # this is the JMS server (required)
port=61616              # and its listening here (required)
timeout=2               # seconds to wait for server (optional)
username=joe            # (required)
password=j03ST0MP       # (required)
topic=PMIE              # JMS topic for pmie messages (optional)
</pre>
<p>The timeout value specifies the time (in seconds) that <b>pmie</b> should wait for acknowledgements from the JMS server after sending a message (as required by the STOMP protocol). Note that on startup, <b>pmie</b> will wait indefinitely for a connection, and will not begin rule evaluation until that initial connection has been established. Should the connection to the JMS server be lost at any time while <b>pmie</b> is running, <b>pmie</b> will attempt to reconnect on each subsequent truthful evaluation of a rule with a <i>stomp</i> action, but not more than once per minute. This is to avoid contributing to network congestion. In this situation, where the STOMP connection to the JMS server has been severed, the <i>stomp</i> action will return a non-zero error value.</p> <h2>DIFFERENCES IN HOST AND ARCHIVE MODES</h2>
<p>When running in host mode, the <b>delta</b> interval for each rule determines a real-time delay between rule evaluation, so <b>pmie</b> spends most if its time sleeping and waiting for the next scheduled rule evaluation.</p>
<p>When running in archive mode, <b>pmie</b> uses the <b>delta</b> interval for each rule to determine how frequently the rules are evaluated against the archive data, but unlike host mode there are no real-time delays as the archive is ``replayed'' as fast as possible.</p>
<p>In archive mode when a rule predicate evaluates <b>true</b> then the action is modified, so that rather than posting to <i>syslog</i> or raising a visible <i>alarm</i> or running a <i>shell</i> command or sending a <i>stomp</i> message, <b>pmie</b> prints the name of the action, the timestamp from the archive when the rule predicate triggering the action was <b>true</b> and all of the arguments that would have been passed to the real action in host mode.</p>
<p>For example, given the rule: <br/> <br/> delta = 10 sec; <br/> kernel.all.nprocs &gt; 10 * hinv.ncpu -&gt; print &quot;lotsaprocs:&quot; &quot; %v&quot;; <br/> when run against an archive, the output appears as: <br/> <br/>
</p>
<pre>print Mon Sep  4 00:10:21 2017: lotsaprocs: 1292
print Mon Sep  4 00:10:31 2017: lotsaprocs: 1294
print Mon Sep  4 00:10:41 2017: lotsaprocs: 1291
...</pre><p>The rationale is that the context in which the action would have been executed (in host mode) was at a time in the past and the possibly on a different host (if the archive was collected from one host, but <b>pmie</b> is being run on a different host). So flooding <i>syslog</i> with misleading messages or an avalanche visual alarms or a lot of STOMP messages or a shell command that might not even work on the host where <b>pmie</b> is being run, are all examples of ``badness'' to be avoided. Rather the output is text in a regular format suitable for post-processing with a range of filters and performance analysis tools.</p>
<p>The output format can be changed using the <b>-o</b> option which consists of literal characters with the following embedded ``meta-field'' tokens:</p>
<dl> 
<dt><b>%a</b></dt> 
<dd>The name of the action, e.g. <b>print</b>, <b>syslog</b>, etc.</dd> 
<dt><b>%d</b></dt> 
<dd>The date and time in <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format when the action would have been executed.</dd> 
<dt><b>%f</b></dt> 
<dd>The name of the configuration file containing the action being executed, else <b>&lt;stdin&gt;</b> if the rules were read from standard input.</dd> 
<dt><b>%l</b></dt> 
<dd>The (approximate) line number in the configuration file for the action being executed.</dd> 
<dt><b>%m</b></dt> 
<dd>The message component of the action.</dd> 
<dt><b>%u</b></dt> 
<dd>The date and time when the action would have been executed in extended <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) format with microsecond precision for the time.</dd> 
<dt><b>%%</b></dt> 
<dd>A literal percent character.</dd>
</dl>
<p>The default output format is equivalent to a <i>format</i> of <b>%a %d: %m</b>.</p> <h2>SIGNALS</h2>
<p>If <b>pmie</b> is sent a SIGHUP signal, the <i>logfile</i> will be closed, unlinked and re-opened. This is used by <b>pmie_daily</b>(1) to achieve nightly log rotation.</p>
<p>Most of the time <b>pmie</b> is sleeping, waiting until the next set of rules needs to be evaluated. Sending <b>pmie</b> a SIGUSR1 signal will cause the details for the next set of rules to be dumped on <i>logfile</i>, including how long the current sleep is and how much time remains. The scheduling of rules is not changed by this action.</p> <h2>HOSTNAME CHANGES</h2>
<p>The hostname of the PMCD that is providing metrics to <b>pmie</b> is used in several ways.</p>
<p>PMCD's hostname is user internally to provide a value for the %h substitutions in rule action strings.</p>
<p>For <b>pmie</b> instances using a local PMCD that are launched and managed by <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1) and <b>pmie_daily</b>(1), (or the <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) services that use these scripts), the local hostname may also be used to construct the name of a directory where the <b>pmie</b> logs for one host are stored, e.g. <b>$PCP_LOG_DIR/pmie/<i>&lt;hostname&gt;</i><b></b></b><b>.</b></p>
<p>The hostname of the PMCD host may change during boot time when the system transitions from a temporary hostname to a persistent hostname, or by explicit administrative action anytime after the system has been booted. When this happens, <b>pmie</b> may need to take special action, specifically if the <b>pmie</b> instance was launched from <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1) or <b>pmie_daily</b>(1), then <b>pmie</b> must exit. Under normal circumstances <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) or <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) will launch a new <b>pmie</b> shortly thereafter, and this new <b>pmie</b> instance will be operating in the context of the new hostname for the host where PMCD is running.</p> <h2>BUGS</h2>
<p>The lexical scanner and parser will attempt to recover after an error in the input expressions. Parsing resumes after skipping input up to the next semi-colon (;), however during this skipping process the scanner is ignorant of comments and strings, so an embedded semi-colon may cause parsing to resume at an unexpected place. This behavior is largely benign, as until the initial syntax error is corrected, <b>pmie</b> will not attempt any expression evaluation.</p> <h2>FILES</h2>
<dl> 
<dt><i>$PCP_DEMOS_DIR/pmie/*</i></dt> 
<dd>annotated example rules</dd> 
<dt><i>$PCP_VAR_DIR/pmns/*</i></dt> 
<dd>default PMNS specification files</dd> 
<dt><i>$PCP_TMP_DIR/pmie</i></dt> 
<dd><b>pmie</b> maintains files in this directory to identify the running <b>pmie</b> instances and to export runtime information about each instance - this data forms the basis of the pmcd.pmie performance metrics</dd> 
<dt><i>$PCP_PMIECONTROL_PATH</i></dt> 
<dd>the default set of <b>pmie</b> instances to start at boot time - refer to <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1) for details</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5).</p>
<p>When executing shell actions, <b>pmie</b> overrides two variables - IFS and PATH - in the environment of the child process. IFS is set to &quot;\t\n&quot;. The PATH is set to a combination of a default path for all platforms (&quot;/usr/sbin:/sbin:/usr/bin:/bin&quot;) and several configurable components. These are (in this order): <b>$PCP_BIN_DIR</b>, <b>$PCP_BINADM_DIR</b> and <b>$PCP_PLATFORM_PATHS</b>.</p>
<p>When executing popup alarm actions, <b>pmie</b> will use the value of <b>$PCP_XCONFIRM_PROG</b> as the visual notification program to run. This is typically set to <b><a href="/docs/linux/man/1-pmconfirm/">pmconfirm</a></b>(1), a cross-platform dialog box.</p> <h2>UNIX SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-logger/">logger</a></b>(1).</p> <h2>WINDOWS SEE ALSO</h2>
<p><b>pcp-eventlog</b>(1).</p> <h2>DEBUGGING OPTIONS</h2>
<p>The <b>-D</b> or <b>--debug</b> option enables the output of additional diagnostics on <i>stderr</i> to help triage problems, although the information is sometimes cryptic and primarily intended to provide guidance for developers rather than for end-users. <i>debug</i> is a comma separated list of debugging options; use <b><a href="/docs/linux/man/1-pmdbg/">pmdbg</a></b>(1) with the <b>-l</b> option to obtain a list of the available debugging options and their meaning.</p>
<p>Debugging options specific to <b>pmie</b> are as follows:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl0</td> <td>lexical scanning during parsing of the configuration file</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl1</td> <td>configuration file parsing and expression tree construction</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">appl2</td> <td>expression evaluation</td> </tr> <tr> <td style="border-right-style: solid;">appl3</td> <td>status file operations</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmconfirm/">pmconfirm</a></b>(1), <b><a href="/docs/linux/man/1-pmie_check/">pmie_check</a></b>(1), <b><a href="/docs/linux/man/1-pmieconf/">pmieconf</a></b>(1), <b>pmie_daily</b>(1), <b><a href="/docs/linux/man/1-pminfo/">pminfo</a></b>(1), <b>pmlogdump</b>(1), <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1), <b>pmval</b>(1), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p> <h2>USER GUIDE</h2>
<p>For a more complete description of the <b>pmie</b> language, refer to the <b>Performance Co-Pilot Users and Administrators Guide</b>. This is available online from: <br/>
</p>
<pre><b>https://pcp.readthedocs.io/en/latest/UAG/PerformanceMetricsInferenceEngine.html</b></pre>
