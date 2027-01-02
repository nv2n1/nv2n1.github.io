---
title: "oarstat(1)"
name: "oarstat"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oarstat/"
description: "oarstat – show information about jobs"
---

<p>oarstat – show information about jobs</p> <h2>SYNOPSIS</h2>
<p>oarstat [-X|-Y|-J|-D|-f] [-j [jobid]|--array arrayid] [--sql SQL_properties] [-u [user]] [--array] [--compact] [--format num]</p><p>oarstat [-e|-p] [-j jobid | --array arrayid]</p><p>oarstat -s [-X|-Y|-J|-D] -j [jobid]</p><p>oarstat [-X|-Y|-J|-D] --gantt "YYYY-MM-DD hh:mm:ss, YYYY-MM-DD hh:mm:ss"</p><p>oarstat --accounting "YYYY-MM-DD, YYYY-MM-DD"</p><h2>DESCRIPTION</h2>
<p>This command is used to show information of jobs in OAR batch scheduler.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f, --full</b></dt> 
<dd>Very detailed display. Note that this option does nothing with machine parseable outputs (like <b>-J</b>), which contain all the available data.</dd> 
<dt><b>-j, --job</b> job_id</dt> 
<dd>Print information for the given job.</dd> 
<dt><b>-e, --events</b></dt> 
<dd>Print job events only. Machine parseable outputs are also available when used in conjunction with correct options (like <b>-J</b>).</dd> 
<dt><b>-p, --properties</b></dt> 
<dd>Print job properties in the same format as in the $OAR_RESOURCE_PROPERTIES_FILE file on the nodes. Machine parseable outputs are also available when used in conjunction with correct options (like <b>-J</b>). Please note that no properties will be displayed for jobs in &quot;Waiting&quot; state.</dd> 
<dt><b>-s, --state</b></dt> 
<dd>Print only the state of a given job. It makes a minimal query to the database, optimized for scripting. Must be used with -j.</dd> 
<dt><b>-u, --user</b> [login]</dt> 
<dd>Print information for the current user or the given one. If used with --accounting, print a more detailed accounting report for the user.</dd> 
<dt><b>--array</b> [array_id]</dt> 
<dd>Toggle the visualization of array job information. If an array_id is provided, print information relative to the subjobs of the given array job.</dd> 
<dt><b>-c, --compact</b></dt> 
<dd>Prints only one line for all the jobs belonging to a same array. The id is replaced by &lt;N&gt;@&lt;id&gt; where &quot;N&quot; is the number of jobs inside the array and &quot;id&quot; is the id of the array. The state is not relevant for an array of jobs (as some jobs may be waiting while others are running for example), so the state column always shows a dash.</dd> 
<dt><b>--sql</b></dt> 
<dd>Restricts display with the SQL where clause on the table jobs (ex: &quot;project = 'p1'&quot;)</dd> 
<dt><b>--format</b></dt> 
<dd>select the text output format. Available values are: <br/> 1: default <br/> 2: prints system messages <br/> 3: like default but with better naming for fields <p>The users can use the environment variable OAR_OARSTAT_OUTPUT_FORMAT to select the output format 1, 2 or 3.</p> </dd> 
<dt><b>-D, --DUMPER</b></dt> 
<dd>Print result in DUMPER format.</dd> 
<dt><b>-X, --XML</b></dt> 
<dd>Print result in XML format.</dd> 
<dt><b>-Y, --YAML</b></dt> 
<dd>Print result in YAML format.</dd> 
<dt><b>-J, --JSON</b></dt> 
<dd>Print result in JSON format.</dd> 
<dt><b>-g, --gantt</b> &quot;date_start,date_stop&quot;</dt> 
<dd>Print history of jobs and state of resources between two dates like &quot;2006-03-30 13:49:27, 2006-04-30 13:49:27&quot;</dd> 
<dt><b>--accounting</b> &quot;date_start,date_stop&quot;</dt> 
<dd>Shows accounting information between two dates like &quot;2006-03-30, 2006-04-30&quot;. <br/> If --user is also used, more details are shown for this particular user. <br/> Warning: the accounting table must be up to date. The update must be done at superuser level with the oaraccounting command.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print OAR version number.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help message.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>oarprint</b>(1), <b>oarsub</b>(1), <b>oardel</b>(1), <b>oarnodes</b>(1), <b>oarhold</b>(1), <b>oarresume</b>(1)</p> <h2>COPYRIGHTS</h2>
<pre> Copyright 2003-2020 Laboratoire d'Informatique de Grenoble (http://www.liglab.fr). This software is licensed under the GNU General Public License Version 2 or above. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
</pre>
