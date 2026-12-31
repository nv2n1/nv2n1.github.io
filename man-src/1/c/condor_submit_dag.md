---

title: "condor_submit_dag(1)"
name: "condor_submit_dag"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_submit_dag/"
description: "Place a node scheduler job with the local AP to manage job workflow described as a Direct Acyclic Graph (DAG)."
---

<p>condor_submit_dag – HTCondor Manual</p>
<p>Place a node scheduler job with the local AP to manage job workflow described as a Direct Acyclic Graph (DAG).</p>

 <h2>SYNOPSIS</h2>
<p>condor_submit_dag [-help | -version]</p><p>condor_submit_dag [OPTIONS] DAG_file [DAG_file...]</p><p>condor_submit_dag [-no_submit] [-v/-verbose] [-f/-force] [-dagman path] [-notification value] [-debug level] [-MaxIdle N] [-MaxJobs N] [-MaxPre N] [-MaxPost N] [-MaxHold N] [-suppress_notification | -dont_suppress_notification] [-SubmitMethod value] [-UseDagDir] [-outfile_dir path] [-config filename] [-Lockfile filename] [-insert_sub_file filename] [-a/-append command] [-batch-name name] [-AutoRescue &lt;0|1&gt;] [-DoRescueFrom N] [-load_save filename] [-DoRecovery] [-AllowVersionMismatch] [-no_recurse | -do_recurse] [-update_submit] [-import_env] [-include_env variable[,variable...]] [-insert_env key=value[;key=value...]] [-valgrind] [-DontAlwaysRunPost | -AlwaysRunPost] [-priority N] [-r/-remote schedd_name] [-schedd-daemon-ad-file filename] [-schedd-address-file filename] [-RescueFile filename]</p><h2>DESCRIPTION</h2>
<p>Automatically produce and place a scheduler universe &lt;href=&quot;../man-pages/htcondor-jdl.html#universe&quot;&gt; job to execute HTCondor's DAGMan workflow manager on a list of specified Directed Acyclic Graphs (DAGs) of HTCondor jobs. Extensive documentation is in the HTCondor DAGMan Workflows Section.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-no_submit</b></dt> 
<dd>Produce the HTCondor submit description file for DAGMan, but do not submit DAGMan as an HTCondor job.</dd> 
<dt><b>-v/-verbose</b></dt> 
<dd>Cause <i>condor_submit_dag</i> to give verbose error messages.</dd> 
<dt><b>-f/-force</b></dt> 
<dd>Don't fail to place DAGMan job to AP if previous execution files are discovered. Previous execution files (except the <b>*.dagman.out</b>) are cleaned up and old rescue files are renamed.</dd> 
<dt><b>-dagman</b> <i>path</i></dt> 
<dd>Specify a path to a <i>condor_dagman</i> executable to be executed rather than the installed one discovered in user's path.</dd> 
<dt><b>-MaxIdle</b> <i>N</i></dt> 
<dd>Set the maximum number of idle jobs allowed before placing more jobs to the AP. If not specified then this is set to the value of DAGMAN_MAX_JOBS_IDLE &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_MAX_JOBS_IDLE&quot;&gt;. <p><b>Note:</b></p> </dd>
</dl> <p><i>condor_dagman</i> can place jobs beyond this threshold in a single job placement cycle, but won't place more jobs until the detected number of idle jobs drops below the specified threshold again.</p><dl> 
<dt><b>-MaxJobs</b> <i>N</i></dt> 
<dd>Set the maximum number of nodes that have placed a list of jobs to the AP at any given moment. If not specified then this is set to the value of DAGMAN_MAX_JOBS_SUBMITTED &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_MAX_JOBS_SUBMITTED&quot;&gt;.</dd> 
<dt><b>-MaxPre</b> <i>N</i></dt> 
<dd>Set the maximum number of <b>PRE</b> scripts being executed at any given moment. If not specified then this value is set to DAGMAN_MAX_PRE_SCRIPTS &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_MAX_PRE_SCRIPTS&quot;&gt;.</dd> 
<dt><b>-MaxPost</b> <i>N</i></dt> 
<dd>Set the maximum number of <b>POST</b> scripts being executed at any given moment. If not specified then this value is set to DAGMAN_MAX_POST_SCRIPTS &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_MAX_POST_SCRIPTS&quot;&gt;.</dd> 
<dt><b>-MaxHold</b> <i>N</i></dt> 
<dd>Set the maximum number of <b>HOLD</b> scripts being executed at any given moment. If not specified then this value is set to DAGMAN_MAX_HOLD_SCRIPTS &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_MAX_HOLD_SCRIPTS&quot;&gt;.</dd> 
<dt><b>-notification</b> <i>value</i></dt> 
<dd>Set the e-mail notification &lt;href=&quot;../man-pages/htcondor-jdl.html#notification&quot;&gt; for DAGMan itself.</dd> 
<dt><b>-r/-remote</b> <i>schedd_name</i></dt> 
<dd>Specify a <i>condor_schedd</i> on a remote machine to place the DAGMan job. <p><b>Note:</b></p> </dd>
</dl> <p>Since DAGMan expects all necessary files to be present in it's working directory, all files used by DAGMan need to be present on the remote machine via some method like a shared filesystem.</p><dl> 
<dt><b>-debug</b> <i>level</i></dt> 
<dd>Set the DAGMan debug log level (see below for levels).</dd> 
<dt><b>-UseDagDir</b></dt> 
<dd>Inform DAGMan to execute each specified DAG from their respective directories.</dd> 
<dt><b>-outfile_dir</b> <i>path</i></dt> 
<dd>Specify the path to a directory for DAGMan's <b>*.dagman.out</b> debug log to be written.</dd> 
<dt><b>-config</b> <i>filename</i></dt> 
<dd>Specify an HTCondor configuration file to a specific DAGMan instance's execution. <p><b>Note:</b></p> </dd>
</dl> <p>Only one configuration file can be specified which will cause a failure if used in conjunction with the CONFIG &lt;href=&quot;../automated-workflows/dagman-reference.html#CONFIG&quot;&gt; command.</p><dl> 
<dt><b>-Lockfile</b> <i>filename</i></dt> 
<dd>Path to a file to write DAGMan's process information. This prevents other DAGMan processes executing the same DAG(s) from being executed in the same directory.</dd> 
<dt><b>-insert_sub_file</b> <i>filename</i></dt> 
<dd>Specify a file containing JDL submit commands to be inserted in the produced DAGMan job submit description (<b>*.condor.sub</b>). <p><b>Note:</b></p> </dd>
</dl> <p>Only one extra submit description file can be specified. So, the specified file will override any file specified via DAGMAN_INSERT_SUB_FILE &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_INSERT_SUB_FILE&quot;&gt;</p><dl> 
<dt><b>-a/-append</b> <i>command</i></dt> 
<dd>Specify JDL commands to insert into the produced DAGMan job submit description (<b>*.condor.sub</b>). Can be used multiple times to add multiple JDL commands. Commands with spaces in them must be enclosed in double quotes. <p><b>Note:</b></p> </dd>
</dl> <p>JDL commands specified via <b>-append</b> take precedence over any commands added via <b>-insert_sub_file</b> or DAGMAN_INSERT_SUB_FILE &lt;href=&quot;../admin-manual/configuration/dagman.html#DAGMAN_INSERT_SUB_FILE&quot;&gt;.</p><dl> 
<dt><b>-batch-name</b> <i>name</i></dt> 
<dd>Set the JobBatchName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobBatchName&quot;&gt; to <i>name</i> for DAGMan and all jobs managed by DAGMan.</dd> 
<dt><b>-AutoRescue</b> <i>&lt;0|1&gt;</i></dt> 
<dd>Automatically detect rescue DAG files upon startup and rescue from the most recent (highest number) rescue file discovered. <b>0</b> is <b>False</b>. Default <b>1</b> is <b>True</b>.</dd> 
<dt><b>-DoRescueFrom</b> <i>N</i></dt> 
<dd>Specify a specific rescue number to locate and restore state from.</dd> 
<dt><b>-RescueFile</b> <i>filename</i></dt> 
<dd>Specify a specific rescue file by name to restore state from.</dd> 
<dt><b>-load_save</b> <i>filename</i></dt> 
<dd>Specify a specific SAVE_POINT_FILE &lt;href=&quot;../automated-workflows/dagman-reference.html#SAVE_POINT_FILE&quot;&gt; to restore state from. If provided a path DAGMan will attempt to read that file following that path. Otherwise, DAGMan will check for the file in the DAG's <b>save_files</b> sub-directory.</dd> 
<dt><b>-DoRecovery</b></dt> 
<dd>Inform DAGMan to startup in recovery mode (restore state from <b>*.nodes.log</b>).</dd> 
<dt><b>-AllowVersionMismatch</b></dt> 
<dd>Allow a version difference between <i>condor_dagman</i> itself and the <b>*.condor.sub</b> file produced by condor_submit_dag. <p><b>Warning:</b></p> </dd>
</dl> <p>This option should only be used if absolutely necessary because version mismatches can cause subtle problems when running DAGMan.</p><dl> 
<dt><b>-no_recurse</b></dt> 
<dd>Don't recursively pre-produce SUBDAG &lt;href=&quot;../automated-workflows/dagman-reference.html#SUBDAG&quot;&gt;'s submit description files prior to placing root DAG to the AP.</dd> 
<dt><b>-do_recurse</b></dt> 
<dd>Recursively pre-produce all SUBDAG &lt;href=&quot;../automated-workflows/dagman-reference.html#SUBDAG&quot;&gt;'s submit description files prior to placing the root DAG to the AP.</dd> 
<dt><b>-update_submit</b></dt> 
<dd>Don't treat an existing DAGMan submit description file (<b>*.condor.sub</b>) as an error; rather update the file while preserving the <b>-maxjobs</b>, <b>-maxidle</b>, <b>-maxpre</b>, and <b>-maxpost</b> options (if specified).</dd> 
<dt><b>-import_env</b></dt> 
<dd>Inform <i>condor_submit_dag</i> to import the current shell environment into the produced DAGMan submit description file's environment &lt;href=&quot;../man-pages/htcondor-jdl.html#environment&quot;&gt; command.</dd> 
<dt><b>-include_env</b> <i>variable[,variable...]</i></dt> 
<dd>Specify a comma separated list of environment variables to add to the produced DAGMan submit description file's getenv &lt;href=&quot;../man-pages/htcondor-jdl.html#getenv&quot;&gt; command.</dd> 
<dt><b>-insert_env</b> <i>key=value[;key=value...]</i></dt> 
<dd>Specify a delimited string of <i>key=value</i> pairs to explicitly set into the produced DAGMan submit description file's environment &lt;href=&quot;../man-pages/htcondor-jdl.html#environment&quot;&gt; command. If the same <i>key</i> is specified multiple times then the last occurrences <i>value</i> takes precedence. <p><b>Note:</b></p> </dd>
</dl> <p>The base delimiter is a semicolon that can be overridden by setting the first character in the string to a valid delimiting character.</p> 
<pre>$ condor_submit_dag -insert_env |foo=0|bar=1|baz=2
</pre>
<dl> 
<dt><b>-valgrind</b></dt> 
<dd>Run DAGMan under <i>valgrind</i>. <p><b>Note:</b></p> </dd>
</dl> <p>This is option is intended for testing and development of DAGMan. The DAGMan execution speed is drastically reduced.</p><p><b>Warning:</b></p> <p>Failure will occur if necessary <i>valgrind</i> is not installed. <i>valgrind</i> is only available of Linux OS.</p><dl> 
<dt><b>-DontAlwaysRunPost</b></dt> 
<dd>Always execute <b>POST</b> scripts even upon failure of any <b>PRE</b> scripts.</dd> 
<dt><b>-AlwaysRunPost</b></dt> 
<dd>Only execute <b>POST</b> scripts after a node's list of jobs have completed (Success or Failure). Default.</dd> 
<dt><b>-priority</b> <i>N</i></dt> 
<dd>Set the minimum JobPrio &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobPrio&quot;&gt; for jobs managed by DAGMan.</dd> 
<dt><b>-schedd-daemon-ad-file</b> <i>filename</i></dt> 
<dd>Specifies a full path to a daemon ad file for a specific <i>condor_schedd</i> to place the DAGMan job.</dd> 
<dt><b>-schedd-address-file</b> <i>filename</i></dt> 
<dd>Specifies a full path to an address file for a specific <i>condor_schedd</i> to place the DAGMan job.</dd> 
<dt><b>-suppress_notification</b></dt> 
<dd>Suppress email notifications for all jobs managed by DAGMan.</dd> 
<dt><b>-dont_suppress_notification</b></dt> 
<dd>Allow email notifications for any jobs managed by DAGMan that have notifications specified. Default.</dd> 
<dt><b>-SubmitMethod</b> <i>value</i></dt> 
<dd>Specify how DAGMan will place managed jobs to the AP (see <i>value</i>s below).</dd>
</dl>
<h2>GENERAL REMARKS</h2>
<p><b>Note:</b></p> <p>All command line flags are case insensitive.</p><p>Some of the command line options also have corresponding configuration values. The values specified via the command line will take precedence over any configured values.</p>
<p>Some of the command line options are passed down to DAGMan to use when executing SUBDAG &lt;href=&quot;../automated-workflows/dagman-reference.html#SUBDAG&quot;&gt;s.</p> <h3>Debug Level Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">level</td> <td>Details</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Never produce output except for usage info.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Very quiet. Only output severe errors.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Normal output and error messages</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>(Default) Print warnings.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Internal debugging output.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>Outer loop debugging.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td>Inner loop debugging.</td> </tr> <tr> <td style="border-right-style: solid;">7</td> <td>Output parsed DAG input lines.</td> </tr>
</table> <h3>Submit Method Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Method</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Run condor_submit</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Direct place job(s) to local <i>condor_schedd</i></td> </tr>
</table> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure</p> <h2>EXAMPLES</h2>
<p>Execute a single DAG:</p> 
<pre>$ condor_submit_dag sample.dag
</pre>
<p>Execute a single DAG that has successfully completed once already:</p> 
<pre>$ condor_submit_dag -force sample.dag
</pre>
<p>Execute a DAG with a max threshold of 10 idle jobs:</p> 
<pre>$ condor_submit_dag -maxidle 10 sample.dag
</pre>
<p>Execute a DAG with a max limit of 10 <b>PRE</b> scripts and 5 <b>POST</b> scripts executing concurrently:</p> 
<pre>$ condor_submit_dag -maxpre 10 -maxpost 5 sample.dag
</pre>
<p>Execute multiple DAGs:</p> 
<pre>$ condor_submit_dag first.dag second.dag
</pre>
<p>Execute multiple DAGs in their respective directories:</p> 
<pre>$ condor_submit_dag -usedagdir subdir1/first.dag subdir2/second.dag
</pre>
<p>Execute DAG and notify user once DAG is complete:</p> 
<pre>$ condor_submit_dag -notification complete sample.dag
</pre>
<p>Execute DAG with a custom batch name:</p> 
<pre>$ condor_submit_dag -batch-name my-awesome-dag sample.dag
</pre>
<p>Execute DAG and restore state from specific rescue file:</p> 
<pre>$ condor_submit_dag -RescueFile simple.dag.rescue008 simple.dag
</pre>
<p>Execute DAG and restore state from specific rescue number 8:</p> 
<pre>$ condor_submit_dag -dorescuefrom 8 sample.dag
</pre>
<p>Execute DAG and restore state from save file post-analysis.save:</p> 
<pre>$ condor_submit_dag -load_save post-analysis.save sample.dag
</pre>
<p>Execute DAG and suppress all job e-mail notifications:</p> 
<pre>$ condor_submit_dag -suppress_notification sample.dag
</pre>
<h2>SEE ALSO</h2>
<p>None</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
