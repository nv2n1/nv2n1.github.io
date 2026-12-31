---

title: "condor_dagman(1)"
name: "condor_dagman"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_dagman/"
description: "Node scheduler for automating HTCondor job workflows."
---

<p>condor_dagman – HTCondor Manual</p>
<p>Node scheduler for automating HTCondor job workflows.</p>

 <h2>SYNOPSIS</h2>
<p>condor_dagman [-help | -version]</p><p>condor_dagman -p 0 -f -l . [OPTIONS] DAG_file [DAG_file...]</p><p>condor_dagman -p 0 -f -l . [-WaitForDebug] [-CsdVersion VersionString] [-AllowVersionMismatch] [-Batch-Name name] [-Dag DAG_file] [-Debug level] [-Dot] [-DryRun] [-Lockfile filename] [-Priority priority] [-SubmitMethod value] [-UseDagDir] [-AlwaysRunPost | -DontAlwaysRunPost] [-suppress_notification | -dont_suppress_notification] [-AutoRescue &lt;0|1&gt;] [-DoRescueFrom N] [-DoRecovery] [-RescueFile filename] [-load_save filename] [-MaxHold N] [-MaxIdle N] [-MaxJobs N] [-MaxPost N] [-MaxPre N]</p><h2>DESCRIPTION</h2>
<p>A meta node scheduler that automatically manages HTCondor user workflows that describe jobs as nodes in a Directed Acyclic Graph (DAG). All parts of the DAG (nodes, dependencies, visualizations, etc) are described in a DAG Description File (<b>*.dag</b>) using the DAG Description Language (DDL).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-help</b></dt> 
<dd>Display usage information.</dd> 
<dt><b>-version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-WaitForDebug</b></dt> 
<dd>Pause execution of DAGMan until debugger is attached. <p><b>Note:</b></p> </dd>
</dl> <p>Requires manual setting of <b>wait_for_debug</b> variable to <b>false</b> to continue execution.</p><dl> 
<dt><b>-CsdVersion</b> <i>VersionString</i></dt> 
<dd>Version of condor_submit_dag that produced the scheduler universe job representing this DAGMan instance.</dd> 
<dt><b>-AllowVersionMismatch</b></dt> 
<dd>Allow a version difference between <i>condor_dagman</i> itself and the <b>*.condor.sub</b> file produced by condor_submit_dag. <p><b>Warning:</b></p> </dd>
</dl> <p>This option should only be used if absolutely necessary because version mismatches can cause subtle problems when running DAGMan.</p><dl> 
<dt><b>-Batch-Name</b> <i>name</i></dt> 
<dd>Set the JobBatchName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobBatchName&quot;&gt; to <i>name</i> for all jobs placed to the AP by <i>condor_dagman</i>.</dd> 
<dt><b>-dag</b> <i>DAG_file</i></dt> 
<dd>Specify a file detailing a DAG structure for <i>condor_dagman</i> for manage.</dd> 
<dt><b>-Debug</b> <i>level</i></dt> 
<dd>Set the debug log level (see below).</dd> 
<dt><b>-Dot</b></dt> 
<dd>Exit immediately after producing the first DAG visual DOT &lt;href=&quot;../automated-workflows/dagman-reference.html#DOT&quot;&gt; file.</dd> 
<dt><b>-DryRun</b></dt> 
<dd>Inform <i>condor_dagman</i> to execute the DAG without actually placing any jobs to the AP.</dd> 
<dt><b>-Lockfile</b> <i>filename</i></dt> 
<dd>Path to a file to write <i>condor_dagman</i> process information. This prevents other <i>condor_dagman</i> executing the same DAG(s) from being executed in the same directory.</dd> 
<dt><b>-Priority</b> <i>priority</i></dt> 
<dd>Set the minimum JobPrio &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobPrio&quot;&gt; for jobs managed by <i>condor_dagman</i>.</dd> 
<dt><b>-SubmitMethod</b> <i>value</i></dt> 
<dd>Specify how <i>condor_dagman</i> will place managed jobs to the AP.</dd> 
<dt><b>-UseDagDir</b></dt> 
<dd>Inform <i>condor_dagman</i> to execute each specified DAG from their respective directories.</dd> 
<dt><b>-AlwaysRunPost</b></dt> 
<dd>Always execute <b>POST</b> scripts even upon failure of any <b>PRE</b> scripts.</dd> 
<dt><b>-DontAlwaysRunPost</b></dt> 
<dd>Only execute <b>POST</b> scripts after a node's list of jobs have completed (Success or Failure). Default.</dd> 
<dt><b>-suppress_notification</b></dt> 
<dd>Suppress email notifications for all managed jobs.</dd> 
<dt><b>-dont_suppress_notification</b></dt> 
<dd>Allow email notifications for any managed jobs that have notifications specified. Default.</dd> 
<dt><b>-AutoRescue</b> <i>&lt;0|1&gt;</i></dt> 
<dd>Automatically detect rescue DAG files upon startup and rescue from the most recent (highest number) rescue file discovered. <b>0</b> is <b>False</b>. Default <b>1</b> is <b>True</b>.</dd> 
<dt><b>-DoRescueFrom</b> <i>N</i></dt> 
<dd>Specify a specific rescue number to locate and restore state from.</dd> 
<dt><b>-RescueFile</b> <i>filename</i></dt> 
<dd>Specify a specific rescue file by name to restore state from.</dd> 
<dt><b>-DoRecovery</b></dt> 
<dd>Specify to startup in recovery mode (restore state from <b>*.nodes.log</b>).</dd> 
<dt><b>-load_save</b> <i>filename</i></dt> 
<dd>Specify a specific SAVE_POINT_FILE &lt;href=&quot;../automated-workflows/dagman-reference.html#SAVE_POINT_FILE&quot;&gt; to restore state from.</dd> 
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
</dl>
<h2>GENERAL REMARKS</h2>
<p><b>condor_dagman</b> is not intended to be ran manually unless to debug or test DAGMan for a specific reason. Instead to execute a DAG place a meta scheduler universe job to the local AP via condor_submit_dag or htcondor.</p>
<p>The following options that appear first are for <i>DaemonCore</i>:</p> <ul> <li><b>-p 0</b> : Causes DAGMan to run without a Socket.</li> <li><b>-f</b> : Run in foreground (i.e. not spawned by <b>condor_master</b>).</li> <li><b>-l .</b> : Sets the debug log directory to the execution directory.</li>
</ul>
<p>The following options from condor_submit_dag can also be provided to <b>condor_dagman</b> which will be used for submitting SUBDAG &lt;href=&quot;../automated-workflows/dagman-reference.html#SUBDAG&quot;&gt;'s:</p> <ul> <li><b>-dagman</b></li> <li><b>-f/-force</b></li> <li><b>-import_env</b></li> <li><b>-include_env</b> <i>Var1[,Var2...]</i></li> <li><b>-insert_env</b> <i>key=value[,key=value...]</i></li> <li><b>-notification</b></li> <li><b>-outfile_dir</b></li> <li><b>-update_submit</b></li> <li><b>-v/-verbose</b></li>
</ul>
<h3>Debug Level Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">level</td> <td>Details</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Never produce output except for usage info.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Very quiet. Only output severe errors.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>Normal output and error messages</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>(Default) Print warnings.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">4</td> <td>Internal debugging output.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">5</td> <td>Outer loop debugging.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">6</td> <td>Inner loop debugging.</td> </tr> <tr> <td style="border-right-style: solid;">7</td> <td>Output parsed DAG input lines.</td> </tr>
</table> <h3>Submit Method Values</h3>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Method</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Run condor_submit</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Direct place job(s) to local <i>condor_schedd</i></td> </tr>
</table> <h2>EXIT STATUS</h2>
<p>0 - Success</p>
<p>1 - Failure has occurred</p>
<p>2 - DAGMan aborted</p>
<p>3 - DAGMan restart</p> <h2>EXAMPLES</h2>
<p>Display installed <i>condor_dagman</i> version:</p> 
<pre>$ condor_dagman -version
</pre>
<p>Display <i>condor_dagman</i> usage:</p> 
<pre>$ condor_dagman -help
</pre>
<p>Manually run <b>sample.dag</b>:</p> 
<pre>$ condor_dagman -p 0 -f -l . sample.dag
</pre>
<p>Execute <i>condor_dagman</i> in a debugger:</p> 
<pre>$ condor_dagman -p 0 -f -l . -waitfordebug -dag sample.dag
</pre>
<h2>SEE ALSO</h2>
<p>condor_submit_dag</p> <h2>AVAILABILITY</h2>
<p>Linux, MacOS, Windows</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
