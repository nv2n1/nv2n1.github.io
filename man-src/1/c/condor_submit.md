---

title: "condor_submit(1)"
name: "condor_submit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_submit/"
description: "Queue jobs for execution under HTCondor"
---

<p>condor_submit – HTCondor Manual</p>
<p>Queue jobs for execution under HTCondor</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_submit [-terse ] [-verbose ] [-unused ] [-file submit_file] [-name schedd_name] [-remote schedd_name] [-addr &lt;ip:port&gt;] [-pool pool_name] [-disable ] [-password passphrase] [-debug ] [-append command ...][-batch-name batch_name] [-spool ] [-dump filename] [-interactive ] [-factory ] [-allow-crlf-script ] [-dry-run file] [-maxjobs number-of-jobs] [-single-cluster ] [&lt;submit-variable&gt;=&lt;value&gt; ] [submit description file ] [-queue queue_arguments]</code></pre><h2>DESCRIPTION</h2>
<p><i>condor_submit</i> is the program for submitting jobs for execution under HTCondor. <i>condor_submit</i> requires one or more submit description commands to direct the queuing of jobs. These commands may come from a file, standard input, the command line, or from some combination of these. One submit description may contain specifications for the queuing of many HTCondor jobs at once, contained in a job cluster. A cluster is a set of jobs specified in the submit description before the queue &lt;href=&quot;../man-pages/htcondor-jdl.html#queue&quot;&gt; command. It is advantageous to submit multiple jobs as a single cluster because you can then manage all the jobs in the cluster with a single condor_rm, or condor_q command.</p>
<p>The job ClassAd attribute ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; identifies a cluster.</p>
<p>The <i>submit description file</i> argument is the path and file name of the submit description file. If this optional argument is the dash character (<b>-</b>), then the commands are taken from standard input. If <b>-</b> is specified for the <i>submit description file</i>, <b>-verbose</b> is implied; this can be overridden by specifying <b>-terse</b>.</p>
<p>If no <i>submit description file</i> argument is given, and no <i>-queue</i> argument is given, commands are taken automatically from standard input.</p>
<p>Note that submission of jobs from a Windows machine requires a stashed password to allow HTCondor to impersonate the user submitting the job. To stash a password, use the <i>condor_store_cred</i> command. See the manual page for details.</p>
<p>For lengthy lines within the submit description file, the backslash (\) is a line continuation character. Placing the backslash at the end of a line causes the current line's command to be continued with the next line of the file. Submit description files may contain comments. A comment is any line beginning with a pound character (#).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-terse</b></dt> 
<dd>Terse output - display JobId ranges only.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Verbose output - display the created job ClassAd</dd> 
<dt><b>-unused</b></dt> 
<dd>As a default, causes no warnings to be issued about user-defined macros not being used within the submit description file. The meaning reverses (toggles) when the configuration variable WARN_ON_UNUSED_SUBMIT_FILE_MACROS &lt;href=&quot;../admin-manual/configuration/submit.html#WARN_ON_UNUSED_SUBMIT_FILE_MACROS&quot;&gt; is set to the non default value of <b>False</b>. Printing the warnings can help identify spelling errors of submit description file commands. The warnings are sent to stderr.</dd> 
<dt><b>-file</b> <i>submit_file</i></dt> 
<dd>Use <i>submit_file</i> as the submit description file. This is equivalent to providing <i>submit_file</i> as an argument without the preceding <i>-file</i>.</dd> 
<dt><b>-name</b> <i>schedd_name</i></dt> 
<dd>Submit to the specified <i>condor_schedd</i>. Use this option to submit to a <i>condor_schedd</i> other than the default local one. <i>schedd_name</i> is the value of the <b>Name</b> ClassAd attribute on the machine where the <i>condor_schedd</i> daemon runs.</dd> 
<dt><b>-remote</b> <i>schedd_name</i></dt> 
<dd>Submit to the specified <i>condor_schedd</i>, spooling all required input files over the network connection. <i>schedd_name</i> is the value of the <b>Name</b> ClassAd attribute on the machine where the <i>condor_schedd</i> daemon runs. This option is equivalent to using both <b>-name</b> and <b>-spool</b>.</dd> 
<dt><b>-addr</b> <i>&lt;ip:port&gt;</i></dt> 
<dd>Submit to the <i>condor_schedd</i> at the IP address and port given by the sinful string argument <i>&lt;ip:port&gt;</i>.</dd> 
<dt><b>-pool</b> <i>pool_name</i></dt> 
<dd>Look in the specified pool for the <i>condor_schedd</i> to submit to. This option is used with <b>-name</b> or <b>-remote</b>.</dd> 
<dt><b>-disable</b></dt> 
<dd>Disable file permission checks when submitting a job for read permissions on all input files, such as those defined by commands input &lt;href=&quot;../man-pages/htcondor-jdl.html#input&quot;&gt; and transfer_input_files &lt;href=&quot;../man-pages/htcondor-jdl.html#transfer_input_files&quot;&gt;, as well as write permission to output files, such as a log file defined by log &lt;href=&quot;../man-pages/htcondor-jdl.html#log&quot;&gt; and output files defined with output &lt;href=&quot;../man-pages/htcondor-jdl.html#output&quot;&gt; or transfer_output_files &lt;href=&quot;../man-pages/htcondor-jdl.html#transfer_output_files&quot;&gt;.</dd> 
<dt><b>-debug</b></dt> 
<dd>Cause debugging information to be sent to <b>stderr</b>, based on the value of the configuration variable TOOL_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#TOOL_DEBUG&quot;&gt;.</dd> 
<dt><b>-append</b> <i>command</i></dt> 
<dd>Augment the commands in the submit description file with the given <i>command</i>. This command will be considered to immediately precede the <b>queue</b> command within the submit description file, and come after all other previous commands. If the <i>command</i> specifies a <b>queue</b> command, as in the example <p><b>condor_submit mysubmitfile -append &quot;queue input in A, B, C&quot;</b></p> <p>then the entire <b>-append</b> command line option and its arguments are converted to</p> <p><b>condor_submit mysubmitfile -queue input in A, B, C</b></p> <p>The submit description file is not modified. Multiple commands are specified by using the <b>-append</b> option multiple times. Each new command is given in a separate <b>-append</b> option. Commands with spaces in them will need to be enclosed in double quote marks.</p> </dd> 
<dt><b>-batch-name</b> <i>batch_name</i></dt> 
<dd>Set the batch name for this submit. The batch name is displayed by <i>condor_q</i> <b>-batch</b>. It is intended for use by users to give meaningful names to their jobs and to influence how <i>condor_q</i> groups jobs for display. Use of this argument takes precedence over a batch name specified in the submit description file itself.</dd> 
<dt><b>-spool</b></dt> 
<dd>Spool all required input files, job event log, and proxy over the connection to the <i>condor_schedd</i>. After submission, modify local copies of the files without affecting your jobs. Any output files for completed jobs need to be retrieved with <i>condor_transfer_data</i>.</dd> 
<dt><b>-dump</b> <i>filename</i></dt> 
<dd>Sends all ClassAds to the specified file, instead of to the <i>condor_schedd</i>.</dd> 
<dt><b>-interactive</b></dt> 
<dd>Indicates that the user wants to run an interactive shell on an execute machine in the pool. This is equivalent to creating a submit description file of a vanilla universe sleep job, and then running <i>condor_ssh_to_job</i> by hand. Without any additional arguments, <i>condor_submit</i> with the -interactive flag creates a dummy vanilla universe job that sleeps, submits it to the local scheduler, waits for the job to run, and then launches <i>condor_ssh_to_job</i> to run a shell. If the user would like to run the shell on a machine that matches a particular requirements &lt;href=&quot;../man-pages/htcondor-jdl.html#requirements&quot;&gt; expression, the submit description file is specified, and it will contain the expression. Note that all policy expressions specified in the submit description file are honored, but any executable &lt;href=&quot;../man-pages/htcondor-jdl.html#executable&quot;&gt; or universe &lt;href=&quot;../man-pages/htcondor-jdl.html#universe&quot;&gt; commands are overwritten to be sleep and vanilla. The job ClassAd attribute <b>InteractiveJob</b> is set to <b>True</b> to identify interactive jobs for <i>condor_startd</i> policy usage.</dd> 
<dt><b>-factory</b></dt> 
<dd>Sends all of the jobs as a late materialization job factory. A job factory consists of a single cluster classad and a digest containing the submit commands necessary to describe the differences between jobs. If the <b>Queue</b> statement has itemdata, then the itemdata will be sent. Using this option is equivalent to using the max_materialize &lt;href=&quot;../man-pages/htcondor-jdl.html#max_materialize&quot;&gt; submit command.</dd> 
<dt><b>-allow-crlf-script</b></dt> 
<dd>Changes the check for an invalid line ending on the executable script's <b>#!</b> line from an ERROR to a WARNING. The <b>#!</b> line will be ignored by Windows, so it won't matter if it is invalid; but Unix and Linux will not run a script that has a Windows/DOS line ending on the first line of the script. So <i>condor_submit</i> will not allow such a script to be submitted as the job's executable unless this option is supplied.</dd> 
<dt><b>-dry-run</b> <i>file</i></dt> 
<dd>Parse the submit description file, sending the resulting job ClassAd to the file given by <i>file</i>, but do not submit the job(s). This permits observation of the job specification, and it facilitates debugging the submit description file contents. If <i>file</i> is <b>-</b>, the output is written to <b>stdout</b>.</dd> 
<dt><b>-maxjobs</b> <i>number-of-jobs</i></dt> 
<dd>If the total number of jobs specified by the submit description file is more than the integer value given by <i>number-of-jobs</i>, then no jobs are submitted for execution and an error message is generated. A 0 or negative value for the <i>number-of-jobs</i> causes no limit to be imposed.</dd> 
<dt><b>-single-cluster</b></dt> 
<dd>If the jobs specified by the submit description file causes more than a single cluster value to be assigned, then no jobs are submitted for execution and an error message is generated.</dd> 
<dt><b>&lt;submit-variable&gt;=&lt;value&gt;</b></dt> 
<dd>Defines a submit command or submit variable with a value, and parses it as if it was placed at the beginning of the submit description file. The submit description file is not changed. To correctly parse the <i>condor_submit</i> command line, this option must be specified without white space characters before and after the equals sign (<b>=</b>), or the entire option must be surrounded by double quote marks.</dd> 
<dt><b>-queue</b> <i>queue_arguments</i></dt> 
<dd>A command line specification of how many jobs to queue, which is only permitted if the submit description file does not have a <b>queue</b> command. The <i>queue_arguments</i> are the same as may be within a submit description file. The parsing of the <i>queue_arguments</i> finishes at the end of the line or when a dash character (<b>-</b>) is encountered. Therefore, its best placement within the command line will be at the end of the command line. <p>On a Unix command line, the shell expands file globs before parsing occurs.</p> </dd>
</dl>
<h2>SUBMIT DESCRIPTION FILE COMMANDS</h2>
<p>For the full list of submit description file commands, see <b>htcondor-jdl(1)</b>.</p> <h2>EXIT STATUS</h2>
<p><i>condor_submit</i> will exit with a status value of 0 (zero) upon success, and a non-zero value upon failure.</p> <h2>EXAMPLES</h2> <dl> 
<dt>•</dt> 
<dd>Submit Description File Example 1: This submit description file example queues 150 runs of program <i>foo</i> . HTCondor will not attempt to run the processes on machines which have less than 32 Megabytes of physical memory, and it will run them on machines which have at least 64 Megabytes, if such machines are available. Stdin, stdout, and stderr will refer to <b>in.0</b>, <b>out.0</b>, and <b>err.0</b> for the first run of this program (process 0). Stdin, stdout, and stderr will refer to <b>in.1</b>, <b>out.1</b>, and <b>err.1</b> for process 1, and so forth. A log file containing entries about where and when HTCondor runs, transfers file, if it's evicted, and when it terminates, among other things, the various processes in this cluster will be written into file <b>foo.log</b>.</dd>
</dl> 
<pre>####################
#
# Example 1: Show off some fancy features including
# use of pre-defined macros and logging.
#
####################
Universe       = vanilla
Executable     = foo
Rank           = Memory &gt;= 64
Request_Memory = 32 Mb
Request_Disk   = 100 Gb
Error   = err.$(Process)
Input   = in.$(Process)
Output  = out.$(Process)
Log = foo.log
Queue 150
</pre>
<dl> 
<dt>•</dt> 
<dd>Submit Description File Example 2: This example targets the <i>/bin/sleep</i> program to run only on a platform running a RHEL 9 operating system. The example presumes that the pool contains machines running more than one version of Linux, and this job needs the particular operating system to run correctly.</dd>
</dl> 
<pre>####################
#
# Example 2: Run on a RedHat 9 machine
#
####################
Universe     = vanilla
Executable   = /bin/sleep
Arguments    = 30
Requirements = (OpSysAndVer == &quot;RedHat9&quot;)
Request_Memory = 32 Mb
Request_Disk   = 100 Gb
Error   = err.$(Process)
Input   = in.$(Process)
Output  = out.$(Process)
Log     = sleep.log
Queue
</pre>
<dl> 
<dt>•</dt> 
<dd>Command Line example: The following command uses the <b>-append</b> option to add two commands before the job(s) is queued. A log file and an error log file are specified. The submit description file is unchanged.</dd>
</dl> 
<pre>$ condor_submit -a &quot;log = out.log&quot; -a &quot;error = error.log&quot; mysubmitfile
</pre>
<p>Note that each of the added commands is contained within quote marks because there are space characters within the command.</p>
<dl> 
<dt>•</dt> 
<dd><b>periodic_remove</b> example: A job should be removed from the queue, if the total suspension time of the job is more than half of the run time of the job. <p>Including the command</p> </dd>
</dl> 
<pre>periodic_remove = CumulativeSuspensionTime &gt;
                  ((RemoteWallClockTime - CumulativeSuspensionTime) / 2.0)
</pre>
<p>in the submit description file causes this to happen.</p><h2>GENERAL REMARKS</h2> <ul> <li>For security reasons, HTCondor will refuse to run any jobs submitted by user root (UID = 0) or by a user whose default group is group wheel (GID = 0). Jobs submitted by user root or a user with a default group of wheel will appear to sit forever in the queue in an idle state.</li> <li>All path names specified in the submit description file must be less than 256 characters in length, and command line arguments must be less than 4096 characters in length; otherwise, <i>condor_submit</i> gives a warning message but the jobs will not execute properly.</li> <li>Somewhat understandably, behavior gets bizarre if the user makes the mistake of requesting multiple HTCondor jobs to write to the same file, and/or if the user alters any files that need to be accessed by an HTCondor job which is still in the queue. For example, the compressing of data or output files before an HTCondor job has completed is a common mistake.</li>
</ul><h2>SEE ALSO</h2>
<p><b>htcondor-jdl(1)</b></p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
