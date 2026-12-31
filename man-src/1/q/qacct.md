---

title: "qacct(1)"
name: "qacct"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qacct/"
description: "qacct – report and account for Grid Engine usage"
---

<p>qacct – report and account for Grid Engine usage</p> <h2>SYNOPSIS</h2>
<pre><code>qacct [-ar [ar_id]] [-A Account] [-b BeginTime] [-d Days] [-e EndTime] [-g [GroupId|GroupName]] [-h [HostName]] [-help] [-j [job_id|job_name|pattern]] [-l attr=val,...] [-m] [-o [Owner]] [-u [Owner]] [-pe [PEname]] [-q [wc_queue]] [-slots [SlotNumber]] [-t task_id_range_list] [-P [Project]] [-D [Department]] [-f AcctFileName] [-E]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>qacct</i> utility scans the accounting data file (see <i><a href="/docs/linux/man/5-accounting/">accounting</a></i>(5)) and produces a summary of information for wall-clock time, CPU time, and system time for the categories of host name, queue name, group name, owner name, job name, job ID, and for the queues meeting the resource requirements as specified with the <b>-l</b> switch. Combinations of each category are permitted. Alternatively, all or specific jobs can be listed with the <b>-j</b> switch. For example the search criteria could include summarizing for a queue and an owner, but not for two queues in the same request.</p>
<p>Note that results including parallel jobs depend on the value of <b>accounting_summary</b> in the parallel environment definition (see <i><a href="/docs/linux/man/5-sge_pe/">sge_pe</a></i>(5)). If it is false, there is an accounting record for slave tasks as well as master tasks so that, for example, there is a contribution to CPU time from each task. Note that the slot count reported for each task is the total for the job, not that allocated to the slave.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ar</b> [<i>ar_id</i>]</dt> 
<dd>The ID of the advance reservation for which usage is summarized. If <i>ar_id</i> is not given, accounting data are listed for each advance reservation separately.</dd> 
<dt><b>-A</b><b> </b><i>Account</i><b></b></dt> 
<dd>The account for jobs to be summarized.</dd> 
<dt><b>-b</b> <i>BeginTime</i></dt> 
<dd>The earliest start time for jobs to be summarized, in the format [[<i>CC</i>]<i>YY</i>]<i>MMDDhhmm</i>[.<i>SS</i>]. See also the <b>-d</b> option. If <i>CC</i> is not specified, a <i>YY</i> of &lt;70 means 20<i>YY</i>. If the <b>-E</b> option is specified, this specifies the earliest job end time instead.</dd> 
<dt><b>-d</b> <i>Days</i></dt> 
<dd>The number of days for which to summarize and print accounting information. If used together with the <b>-b </b><i>BeginTime</i> option (see above), jobs started (or, with the <b>-E</b> option, finished) within <i>BeginTime</i> to <i>BeginTime</i>+<i>Days</i> are counted. If used together with <b>-e</b> <i>EndTime</i> (see below) option, selection is from <i>EndTime</i>-<i>Days</i>. With neither, consider the last <i>Days</i>.</dd> 
<dt><b>-e</b> <i>EndTime</i></dt> 
<dd>The latest start time for jobs to be summarized, in the format [[<i>CC</i>]<i>YY</i>]<i>MMDDhhmm</i>[.<i>SS</i>]. See also the <b>-d</b> option. If <i>CC</i> is not specified, a <i>YY</i> of &lt;70 means 20<i>YY</i>. If the <b>-E</b> option is specified, this specifies the latest job end time instead.</dd> 
<dt>[<b>-f</b> <i>AcctFileName</i>]</dt> 
<dd>The accounting file to be used. &quot;-&quot; means use standard input. If omitted, the system default accounting file is processed.</dd> 
<dt><b>-g</b> [<i>GroupId</i>|<i>GroupName</i>]</dt> 
<dd>The numeric system group id or the group alphanumeric name of the job owners to be included in the accounting. If <i>GroupId</i>/<i>GroupName</i> is omitted, all groups are accounted.</dd> 
<dt><b>-h</b> [<i>HostName</i>]</dt> 
<dd>The case-insensitive name of the host upon which accounting information is requested. If the name is omitted, totals for each host are listed separately.</dd> 
<dt><b>-help</b></dt> 
<dd>Display help information for the <i>qacct</i> command.</dd> 
<dt><b>-j</b> [<i>job_id</i>|<i>job_name</i>|<i>pattern</i>]</dt> 
<dd>The name, an expression for matching names, or ID of the job during execution for which accounting information is printed. If neither a name nor an ID is given, all jobs are listed. <br/> This option changes the output format of <i>qacct</i>. If activated, CPU times are no longer accumulated but &quot;raw&quot; per-job accounting information is printed in a formatted form instead. CPU time (seconds), integrated memory usage (GB seconds), total i/o (bytes), i/o wait time (seconds), and maximum virtual memory (bytes).</dd> 
<dt><b>-l </b><i>attr</i><b>=</b><i>val</i><b>,...</b></dt> 
<dd>A resource requirement specification which must be met by the queues in which the jobs being accounted were executing. The resource request is very similar to the one described in <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1).</dd> 
<dt><b>-m</b></dt> 
<dd>Ignore slave tasks of parallel jobs. Only relevant when when <b>accounting_summary</b> is false, and probably only useful with <b>-j</b> to prune the output.</dd> 
<dt><b>-o</b> [<i>Owner</i>] | <b>-u</b> [<i>Owner</i>]</dt> 
<dd>The name of the owner of the jobs for which accounting statistics are assembled. If the optional <i>Owner</i> argument is omitted, a listing of the accounting statistics of all job owners present in the accounting file is produced. <b>-u</b> and <b>-o</b> are synonyms.</dd> 
<dt><b>-pe</b> [<i>PEname</i>]</dt> 
<dd>The name of the parallel environment for which usage is summarized. If <i>PEname</i> is not given, accounting data are listed for each parallel environment separately.</dd> 
<dt><b>-q</b> [<i>wc_queue_name</i>]</dt> 
<dd>An expression for queues for which usage is summarized. All queue instances matching the expression will be listed. If no expression is specified, a cluster queue summary will be given.</dd> 
<dt><b>-slots</b> [<i>SlotNumber</i>]</dt> 
<dd>The number of queue slots for which usage is summarized. If <i>SlotNumber</i> is not given, accounting data are listed for each number of queue slots separately.</dd> 
<dt><b>-t </b><i>task_id_range_list</i><b></b></dt> 
<dd>Only available together with the <b>-j</b> option described above. <p>The <b>-t</b> switch specifies the array job task range, for which accounting information should be printed. Syntax and semantics of <i>task_id_range_list</i> are identical to that one described under the <b>-t</b> option to <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1). Please see there also for further information on array jobs.</p> </dd> 
<dt><b>-P</b> [<i>Project</i>]</dt> 
<dd>The name of the project for which usage is summarized. If <i>Project</i> is not given, accounting data are listed for each relevant project separately.</dd> 
<dt><b>-D</b> [<i>Department</i>]</dt> 
<dd>The name of the department for which usage is summarized. If <i>Department</i> is not given, accounting data are listed for each relevant department separately.</dd> 
<dt><b>-E</b></dt> 
<dd>When selecting times with <b>-b</b>, <b>-e</b>, <b>-d</b>, use the job end time rather than the start time to select. This may be useful because the accounting record is written at the job end.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>SGE_ROOT</b></dt> 
<dd>Specifies the location of the Grid Engine standard configuration files.</dd> 
<dt><b>SGE_CELL</b></dt> 
<dd>If set, specifies the default Grid Engine cell. To address a Grid Engine cell <i>qacct</i> uses (in the order of precedence):  </dd>
</dl> <p>The name of the cell specified in the environment variable SGE_CELL, if it is set.</p><p>The name of the default cell, i.e. <b>default</b>.</p>
 <dl> 
<dt><b>SGE_DEBUG_LEVEL</b></dt> 
<dd>If set, specifies that debug information should be written to stderr. In addition the level of detail in which debug information is generated is defined.</dd> 
<dt><b>SGE_QMASTER_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_qmaster&quot; instead to define that port.</dd> 
<dt><b>SGE_EXECD_PORT</b></dt> 
<dd>If set, specifies the tcp port on which <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8) is expected to listen for communication requests. Most installations will use a services map entry for the service &quot;sge_execd&quot; instead to define that port.</dd>
</dl> <h2>FILES</h2>
<pre><i>&lt;sge_root&gt;/&lt;cell&gt;/common/accounting</i>
	Grid Engine default accounting file
<i>&lt;xxqs_nam_sexx_root&gt;/&lt;cell&gt;/common/act_qmaster</i>
	Grid Engine master host file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qsub/">qsub</a></i>(1), <i><a href="/docs/linux/man/5-accounting/">accounting</a></i>(5), <i><a href="/docs/linux/man/8-sge_qmaster/">sge_qmaster</a></i>(8),</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
