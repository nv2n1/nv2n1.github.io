---

title: "qsched(1)"
name: "qsched"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qsched/"
description: "qsched, process-scheduler-log – show scheduling information on resource reservation"
---

<p>qsched, process-scheduler-log – show scheduling information on resource reservation</p> <h2>SYNTAX</h2>
<p><b>qsched</b> [<b>-u <i>user</i></b>|<b>--user=<i>user</i></b>] [<b>-a</b>|<b>--all</b>] [<b>-j <i>jid_list</i></b>|<b>--jid=<i>jid_list</i></b>] [<b>-f</b>|<b>--full</b>] [<b>-s</b> <b>j</b>|<b>--sort=j</b>] [<b>-q</b>|<b>--queues</b>] [<b>-d</b>|<b>--debug</b>] [<b>-h</b>|<b>--help</b>] <br/> <b>process-scheduler-log</b> [<b>-v</b>]</p> <h2>DESCRIPTION</h2>
<p><b>qsched</b> reports resources being reserved for jobs on the basis of the <i>schedule</i> file, which is processed by <b>process-scheduler-log</b>, which runs continuously. Generating <i>schedule</i> requires setting <b>MONITOR=1</b> in the <b>params</b> parameter of the scheduler (see <i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5)).</p>
<p><b>process-scheduler-log</b> should simply be started in the background as it does not currently daemonize itself. Alternatively, it could be run under <i><a href="/docs/linux/man/1-daemonize/">daemonize</a></i>(1), or adapted to run as a global load sensor (see <i><a href="/docs/linux/man/8-sge_execd/">sge_execd</a></i>(8)). It needs <i>SGE_ROOT</i> and <i>SGE_CELL</i> set in the environment when it starts.</p>
<p><b>qsched</b> and <b>process-scheduler-log</b> both potentially need editing to configure for the local installation, particularly the definition of <b>$trim_string</b> in <b>qsched</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b>| <b>--all</b></dt> 
<dd>View jobs belonging to all users (synonym for <b>-u user</b><i>)</i> View jobs belonging to <i>user</i>.</dd> 
<dt><b>-d </b>| <b>--debug</b></dt> 
<dd>Print debugging information.</dd> 
<dt><b>-f </b>| <b>--full</b></dt> 
<dd>Print all available data for each job.</dd> 
<dt><b>-h </b>| <b>--help</b></dt> 
<dd>Print help information.</dd> 
<dt><b>-j </b><i>jid_list </i><b>| --jid=</b><i>jid_list</i></dt> 
<dd><i>jid_list</i> is a comma-separated list of job ids to view.</dd> 
<dt><b>-q | --queues</b></dt> 
<dd>Sort output by queue.</dd> 
<dt><b>-s j</b> <b>| --sort=j</b></dt> 
<dd>Sort output by job id.</dd> 
<dt><b>-u user | --user=</b><i>user</i></dt> 
<dd>View jobs belonging to <i>user</i>.</dd> 
<dt><b>-v</b></dt> 
<dd>Print information on standard output. <b>-u *</b>).</dd>
</dl>
<p>The default is to sort by start time.</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/run/sgeprocschedlog.pid</i></dt> 
<dd>Contains the process id of <i>process-scheduler-log</i>.</dd> 
<dt><i>${SGE_ROOT}/${SGE_CELL}/common/act_qmaster</i></dt> 
<dd>Consulted to check that the qmaster is active.</dd> 
<dt><i>${SGE_ROOT}/${SGE_CELL}/common/schedule</i></dt> 
<dd>Normal schedule monitoring file.</dd> 
<dt><i>${SGE_ROOT}/${SGE_CELL}/common/schedule.last</i></dt> 
<dd>Contents of last complete scheduling interval seen in <i>schedule</i> file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-sched_conf/">sched_conf</a></i>(5), <i><a href="/docs/linux/man/1-daemonize/">daemonize</a></i>(1)</p> <h2>AUTHOR</h2>
<p>Mark Dixon &lt;m.c.dixon@leeds.ac.uk&gt; <br/> Man page by Dave Love &lt;d.love@liverpool.ac.uk&gt;</p>
