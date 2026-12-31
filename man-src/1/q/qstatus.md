---

title: "qstatus(1)"
name: "qstatus"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qstatus/"
description: "qstatus – Grid Engine qstatus script"
---

<p>qstatus – Grid Engine qstatus script</p> <h2>SYNOPSIS</h2>
<pre><code>qstatus [-acghjlmnot] [-s SORT_FIELD_LIST] [USER]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents <b>qstatus</b>, a script to reformat the output of the Grid Engine command <i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1).</p>
<p>The reformatted list is by default limited to the actual user account. This can be changed to request a job list of any user by supplying the username <i>USER</i> as the last argument, or requesting an output for all users by the <b>-a</b> switch (see below).</p> <h3>Options</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>Display the jobs of all users. May not be used when there is a dedicated user specified. This also implies the output of the owner of the jobs.</dd> 
<dt><b>-c</b></dt> 
<dd>Calculate a statistic of the listed jobs.</dd> 
<dt><b>-g</b></dt> 
<dd>Group output by owner. Only applicable if the owner is listed, either by the <b>-o</b> switch or implied by <b>-a</b>. This is a short form of ‘<b>-s</b> <b>owner</b>,<b>running</b>’. Can't be used together with the <b>-s</b> option.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help.</dd> 
<dt><b>-j</b></dt> 
<dd>Include jobs which are suspended.</dd> 
<dt><b>-l</b></dt> 
<dd>Suppress the output of the list of jobs. Maybe useful in case you are only interested in the statistic with the <b>-c</b> switch.</dd> 
<dt><b>-m</b></dt> 
<dd>Display the machine instead of the name of the queue the job is running in under the column ‘running in’. Only meaningful for SGE 6.0 or above.</dd> 
<dt><b>-n</b></dt> 
<dd>Suppress the listing of the individual owner, mostly useful when all jobs are listed. Takes precedence over any other implied options. If used together with <b>-o</b>, only the later one is relevant.</dd> 
<dt><b>-o</b></dt> 
<dd>List the owner of the individual job. Takes precedence over any other implied option. If used together with <b>-n</b>, only the later one is relevant.</dd> 
<dt><b>-r</b></dt> 
<dd>Display times relative to submit- or start-times, as appropriate.</dd> 
<dt><b>-s <i>SORT_FIELD_LIST</i></b></dt> 
<dd>Sort the output according to the given columns. The <i>SORT_FIELD_LIST</i> has the format <i>SORT_FIELD_LIST</i>=<i>SORT_FIELD</i>[,<i>SORT_FIELD</i>]* where <i>SORT_FIELD</i> can be one of <b>job</b>, <b>name</b>, <b>none</b>, <b>owner</b>, <b>running</b>, <b>slots</b>, <b>time</b>.</dd>
</dl> <p>The option <b>none</b> will supersede any other column names and set the complete sort order to none.</p>
<p>The column <b>owner</b> can only be used if the owner of the job is displayed at all. Otherwise it will be ignored.</p>
<p>The sort by <b>running</b> will only be used for the running jobs, not for the waiting ones.</p>
<p>This will overwrite the default sort order, which is:</p>
 <dl> 
<dt>running jobs:</dt> 
<dd><b>running</b></dd> 
<dt>waiting jobs:</dt> 
<dd><b>none</b></dd>
</dl> <p>If the option <b>-g</b> is specified, the default sort order is changed to:</p>
 <dl> 
<dt>running jobs:</dt> 
<dd><b>owner</b>,<b>running</b></dd> 
<dt>waiting jobs:</dt> 
<dd><b>owner</b>  </dd>
</dl> <dl> 
<dt><b>-t</b></dt> 
<dd>Append task ID to the jobname for array tasks. This option has no meaning for non-array jobs.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Reuti.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;reuti@staff.uni-marburg.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010 Philipps-University of Marburg. <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License ⟨URL: http://www.gnu.org/licenses/gpl.html ⟩. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-qstat/">qstat</a></i>(1) of Grid Engine.</p> <h2>BUGS</h2>
<p>Does not support the PBS or Torque resource manager. The Awk script used probably isn't portable and may require GNU Awk version 3 or higher.</p>
