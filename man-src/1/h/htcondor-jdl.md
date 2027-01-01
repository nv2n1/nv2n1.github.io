---
title: "htcondor-jdl(1)"
name: "htcondor-jdl"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htcondor-jdl/"
description: "htcondor-jdl – HTCondor Manual"
---

<p>htcondor-jdl – HTCondor Manual</p>

 <h2>DESCRIPTION</h2>
<p>The HTCondor Job Description Language (JDL) defines the commands used in submit description files passed to condor_submit. See <b><a href="/docs/linux/man/1-condor_submit/">condor_submit</a>(1)</b> for information about the <i>condor_submit</i> tool and its command-line options.</p> <h2>SUBMIT DESCRIPTION FILE COMMANDS</h2>
<p>Note: more information on submitting HTCondor jobs can be found here: /users-manual/submitting-a-job.</p>
<p>The <i>condor_submit</i> language supports multi-line values in commands. The syntax is the same as the configuration language (see more details here: admin-manual/introduction-to-configuration:multi-line values).</p>
<p>Each submit description file describes one or more clusters of jobs to be placed in the HTCondor execution pool. All jobs in a cluster must share the same executable, but they may have different input and output files, and different program arguments. The submit description file is generally the last command-line argument to <i>condor_submit</i>. If the submit description file argument is omitted, <i>condor_submit</i> will read the submit description from standard input.</p>
<p>The submit description file must contain at least one <i>executable</i> command and at least one <i>queue</i> command. All of the other commands have default actions.</p>
<p><b>Note:</b></p> <p>A submit file that contains more than one executable command will produce multiple clusters when submitted. This is not generally recommended, and is not allowed for submit files that are run as DAG node jobs by condor_dagman.</p><p>The commands which can appear in the submit description file are numerous. They are listed here in alphabetical order by category.</p>
<p>BASIC COMMANDS</p> <dl> 
<dt><b>argumentsarguments = &lt;argument_list&gt;</b></dt> 
<dd>List of arguments to be supplied to the executable as part of the command line. <p>In the <b>java</b> universe, the first argument must be the name of the class containing <b>main</b>.</p> <p>There are two permissible formats for specifying arguments, identified as the old syntax and the new syntax. The old syntax supports white space characters within arguments only in special circumstances; when used, the command line arguments are represented in the job ClassAd attribute Args &lt;href=&quot;../classad-attributes/job-classad-attributes.html#Args&quot;&gt;. The new syntax supports uniform quoting of white space characters within arguments; when used, the command line arguments are represented in the job ClassAd attribute Arguments &lt;href=&quot;../classad-attributes/job-classad-attributes.html#Arguments&quot;&gt;.</p> <p><b>Old Syntax</b></p> <p>In the old syntax, individual command line arguments are delimited (separated) by space characters. To allow a double quote mark in an argument, it is escaped with a backslash; that is, the two character sequence \&quot; becomes a single double quote mark within an argument.</p> <p>Further interpretation of the argument string differs depending on the operating system. On Windows, the entire argument string is passed verbatim (other than the backslash in front of double quote marks) to the Windows application. Most Windows applications will allow spaces within an argument value by surrounding the argument with double quotes marks. In all other cases, there is no further interpretation of the arguments.</p> <p>Example:</p> </dd>
</dl> 
<pre>arguments = one \&quot;two\&quot; 'three'
</pre>
<p>Produces in Unix vanilla universe:</p> 
<pre>argument 1: one
argument 2: &quot;two&quot;
argument 3: 'three'
</pre>
<p><b>New Syntax</b></p>
<p>Here are the rules for using the new syntax:</p> <dl> 
<dt>1.</dt> 
<dd>The entire string representing the command line arguments is surrounded by double quote marks. This permits the white space characters of spaces and tabs to potentially be embedded within a single argument. Putting the double quote mark within the arguments is accomplished by escaping it with another double quote mark.</dd> 
<dt>2.</dt> 
<dd>The white space characters of spaces or tabs delimit arguments.</dd> 
<dt>3.</dt> 
<dd>To embed white space characters of spaces or tabs within a single argument, surround the entire argument with single quote marks.</dd> 
<dt>4.</dt> 
<dd>To insert a literal single quote mark, escape it within an argument already delimited by single quote marks by adding another single quote mark.</dd>
</dl>
<p>Example:</p> 
<pre>arguments = &quot;3 simple arguments&quot;
</pre>
<p>Produces:</p> 
<pre>argument 1: 3
argument 2: simple
argument 3: arguments
</pre>
<p>Another example:</p> 
<pre>arguments = &quot;one 'two with spaces' 3&quot;
</pre>
<p>Produces:</p> 
<pre>argument 1: one
argument 2: two with spaces
argument 3: 3
</pre>
<p>And yet another example:</p> 
<pre>arguments = &quot;one &quot;&quot;two&quot;&quot; 'spacey ''quoted'' argument'&quot;
</pre>
<p>Produces:</p> 
<pre>argument 1: one
argument 2: &quot;two&quot;
argument 3: spacey 'quoted' argument
</pre>
<p>Notice that in the new syntax, the backslash has no special meaning. This is for the convenience of Windows users.</p>

<dl> 
<dt><b>environmentenvironment = &lt;parameter_list&gt;</b></dt> 
<dd>List of environment variables. <p>There are two different formats for specifying the environment variables: the old format and the new format. The old format is retained for backward-compatibility. It suffers from a platform-dependent syntax and the inability to insert some special characters into the environment.</p> <p>The new syntax for specifying environment values:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Put double quote marks around the entire argument string. This distinguishes the new syntax from the old. The old syntax does not have double quote marks around it. Any literal double quote marks within the string must be escaped by repeating the double quote mark.</dd> 
<dt>2.</dt> 
<dd>Each environment entry has the form</dd>
</dl> 
<pre>&lt;name&gt;=&lt;value&gt;
</pre>
<dl> 
<dt>3.</dt> 
<dd>Use white space (space or tab characters) to separate environment entries.</dd> 
<dt>4.</dt> 
<dd>To put any white space in an environment entry, surround the space and as much of the surrounding entry as desired with single quote marks.</dd> 
<dt>5.</dt> 
<dd>To insert a literal single quote mark, repeat the single quote mark anywhere inside of a section surrounded by single quote marks.</dd>
</dl>
<p>Example:</p> 
<pre>environment = &quot;one=1 two=&quot;&quot;2&quot;&quot; three='spacey ''quoted'' value'&quot;
</pre>
<p>Produces the following environment entries:</p> 
<pre>one=1
two=&quot;2&quot;
three=spacey 'quoted' value
</pre>
<p>Under the old syntax, there are no double quote marks surrounding the environment specification. Each environment entry remains of the form</p> 
<pre>&lt;name&gt;=&lt;value&gt;
</pre>
<p>Under Unix, list multiple environment entries by separating them with a semicolon (;). Under Windows, separate multiple entries with a vertical bar (|). There is no way to insert a literal semicolon under Unix or a literal vertical bar under Windows. Note that spaces are accepted, but rarely desired, characters within parameter names and values, because they are treated as literal characters, not separators or ignored white space. Place spaces within the parameter list only if required.</p>
<p>A Unix example:</p> 
<pre>environment = one=1;two=2;three=&quot;quotes have no 'special' meaning&quot;
</pre>
<p>This produces the following:</p> 
<pre>one=1
two=2
three=&quot;quotes have no 'special' meaning&quot;
</pre>
<p>If the environment is set with the <b>environment</b> command and <b>getenv</b> is also set, values specified with <b>environment</b> override values in the submitter's environment (regardless of the order of the <b>environment</b> and <b>getenv</b> commands).</p>
<dl> 
<dt><b>errorerror = &lt;pathname&gt;</b></dt> 
<dd>A path and file name used by HTCondor to capture any error messages the program would normally write to the screen (that is, this file becomes <b>stderr</b>). A path is given with respect to the file system of the machine on which the job is submitted. The file is written (by the job) in the remote scratch directory of the machine where the job is executed. When the job exits, the resulting file is transferred back to the machine where the job was submitted, and the path is utilized for file placement. If you specify a relative path, the final path will be relative to the job's initial working directory, and HTCondor will create directories as necessary to transfer the file. If not specified, the default value of <b>/dev/null</b> is used for submission to a Unix machine. If not specified, error messages are ignored for submission to a Windows machine. More than one job should not use the same error file, since this will cause one job to overwrite the errors of another. If HTCondor detects that the error and output files for a job are the same, it will run the job such that the output and error data is merged.</dd> 
<dt><b>executableexecutable = &lt;pathname&gt;</b></dt> 
<dd>An optional path and a required file name of the executable file for this job cluster. Only one <b>executable</b> command within a submit description file is guaranteed to work properly. More than one often works. <p>If no path or a relative path is used, then the executable file is presumed to be relative to the current working directory of the user as the <i>condor_submit</i> command is issued.</p> </dd> 
<dt><b>shellshell = &lt;shell command to run&gt;</b></dt> 
<dd>On Unix systems, instead of specifying <i>executable</i> and <i>args</i>, the shell command can give a full shell command to be run under /bin/sh, including shell special characters like pipes and redirects. Note that if any executables run by this shell need to be transferred to the job, HTCondor will not automatically add those to the transfer_input list, you will manually need to add those programs.</dd> 
<dt><b>batch_namebatch_name = &lt;batch_name&gt;</b></dt> 
<dd>Set the batch name for this submit. The batch name is displayed by <i>condor_q</i> <b>-batch</b>. It is intended for use by users to give meaningful names to their jobs and to influence how <i>condor_q</i> groups jobs for display. This value in a submit file can be overridden by specifying the <b>-batch-name</b> argument on the <i>condor_submit</i> command line.</dd> 
<dt><b>getenvgetenv = &lt;&lt;matchlist&gt; | True | False&gt;</b></dt> 
<dd>If <b>getenv</b> is set to <br/> <b>True</b>, then <i>condor_submit</i> will copy all of the user's current shell environment variables at the time of job submission into the job ClassAd. The job will therefore execute with the same set of environment variables that the user had at submit time. Defaults to <b>False</b>. A wholesale import of the user's environment is very likely to lead to problems executing the job on a remote machine unless there is a shared file system for users' home directories between the access point and execute machine. So rather than setting getenv to <b>True</b>, it is much better to set it to a list of environment variables to import. <p>Matchlist is a comma, semicolon or space separated list of environment variable names and name patterns that match or reject names. Matchlist members are matched case-insensitively to each name in the environment and those that match are imported. Matchlist members can contain <b>*</b> as wildcard character which matches anything at that position. Members can have two <b>*</b> characters if one of them is at the end. Members can be prefixed with <b>!</b> to force a matching environment variable to not be imported. The order of members in the Matchlist has no effect on the result. <b>getenv = true</b> is equivalent to <b>getenv = *</b></p> <p>Prior to HTCondor 8.9.7 <b>getenv</b> allows only <b>True</b> or <b>False</b> as values.</p> <p>Examples:</p> </dd>
</dl> 
<pre># import everything except PATH and INCLUDE (also path, include and other case-variants)
getenv = !PATH, !INCLUDE
# import everything with CUDA in the name
getenv = *cuda*
# Import every environment variable that starts with P or Q, except PATH
getenv = !path, P*, Q*
</pre>
<p>If the environment is set with the <b>environment</b> command and <b>getenv</b> is also set, values specified with <b>environment</b> override values in the submitter's environment (regardless of the order of the <b>environment</b> and <b>getenv</b> commands).</p>
<dl> 
<dt><b>inputinput = &lt;pathname&gt;</b></dt> 
<dd>HTCondor assumes that its jobs are long-running, and that the user will not wait at the terminal for their completion. Because of this, the standard files which normally access the terminal, (<b>stdin</b>, <b>stdout</b>, and <b>stderr</b>), must refer to files. Thus, the file name specified with <b>input</b> should contain any keyboard input the program requires (that is, this file becomes <b>stdin</b>). A path is given with respect to the file system of the machine on which the job is submitted. The file is transferred before execution to the remote scratch directory of the machine where the job is executed. If not specified, the default value of <b>/dev/null</b> is used for submission to a Unix machine. If not specified, input is ignored for submission to a Windows machine. <p>Note that this command does not refer to the command-line arguments of the program. The command-line arguments are specified by the <b>arguments</b> command.</p> </dd> 
<dt><b>loglog = &lt;pathname&gt;</b></dt> 
<dd>Use <b>log</b> to specify a file name where HTCondor will write a log file of what is happening with this job cluster, called a job event log. For example, HTCondor will place a log entry into this file when and where the job begins running, when it transfers files, if the job is evicted, and when the job completes. Most users find specifying a <b>log</b> file to be handy; its use is recommended. If no <b>log</b> entry is specified, HTCondor does not create a log for this cluster. If a relative path is specified, it is relative to the current working directory as the job is submitted or the directory specified by submit command <b>initialdir</b> on the access point.   </dd> 
<dt><b>notificationnotification = &lt;Always | Complete | Start | Error | Never&gt;</b></dt> 
<dd>Owners of HTCondor jobs are notified by e-mail when certain events occur, according to the value of this command: <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>When e-mail is sent</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Always</b></td> <td>When the job terminates.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Complete</b></td> <td>When the job terminates.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Start</b></td> <td>On first job start.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>Error</b></td> <td>Only if the job terminates abnormally (as defined by <b>JobSuccessExitCode</b>, if defined), or if the job is placed on hold because of a failure and not by user request.</td> </tr> <tr> <td style="border-right-style: solid;"><b>Never</b></td> <td>Never (the default); the owner will not receive e-mail regardless of what happens to the job.</td> </tr> </table> <p>The HTCondor User's manual documents statistics included in the e-mail.</p> </dd> 
<dt><b>notify_usernotify_user = &lt;email-address&gt;</b></dt> 
<dd>Used to specify the e-mail address to use when HTCondor sends e-mail about a job. If not specified, HTCondor defaults to using the e-mail address defined by</dd>
</dl> 
<pre>job-owner@UID_DOMAIN
</pre>
<p>where the configuration variable UID_DOMAIN &lt;href=&quot;../admin-manual/configuration/global.html#UID_DOMAIN&quot;&gt; is specified by the HTCondor site administrator. If UID_DOMAIN &lt;href=&quot;../admin-manual/configuration/global.html#UID_DOMAIN&quot;&gt; has not been specified, HTCondor sends the e-mail to:</p> 
<pre>job-owner@submit-machine-name
</pre>
<dl> 
<dt><b>outputoutput = &lt;pathname&gt;</b></dt> 
<dd>The <b>output</b> file captures any information the program would ordinarily write to the screen (that is, this file becomes <b>stdout</b>). A path is given with respect to the file system of the machine on which the job is submitted. The file is written (by the job) in the remote scratch directory of the machine where the job is executed. When the job exits, the resulting file is transferred back to the machine where the job was submitted, and the path is utilized for file placement. If you specify a relative path, the final path will be relative to the job's initial working directory, and HTCondor will create directories as necessary to transfer the file. If not specified, the default value of <b>/dev/null</b> is used for submission to a Unix machine. If not specified, output is ignored for submission to a Windows machine. Multiple jobs should not use the same output file, since this will cause one job to overwrite the output of another. If HTCondor detects that the error and output files for a job are the same, it will run the job such that the output and error data is merged. <p>Note that if a program explicitly opens and writes to a file, that file should not be specified as the <b>output</b> file.</p> </dd> 
<dt><b>prioritypriority = &lt;integer&gt;</b></dt> 
<dd>An HTCondor job priority can be any integer, with 0 being the default. Jobs with higher numerical priority will run before jobs with lower numerical priority. Note that this priority is on a per user basis. One user with many jobs may use this command to order his/her own jobs, and this will have no effect on whether or not these jobs will run ahead of another user's jobs. <p>Note that the priority setting in an HTCondor submit file will be overridden by <i>condor_dagman</i> if the submit file is used for a node in a DAG, and the priority of the node within the DAG is non-zero (see DAG Node Priorities for more details).</p> </dd> 
<dt>queuequeue [<b>&lt;int expr&gt;</b> ]</dt> 
<dd>Places zero or more copies of the job into the HTCondor queue.</dd> 
<dt><b>queue</b></dt> 
<dd>[<b>&lt;int expr&gt;</b> ] [<b>&lt;varname&gt;</b> ] <b>in</b> [<b>slice</b> ] <b>&lt;list of</b> <b>items&gt;</b> Places zero or more copies of the job in the queue based on items in a <b>&lt;list of items&gt;</b></dd> 
<dt><b>queue</b></dt> 
<dd>[<b>&lt;int expr&gt;</b> ] [<b>&lt;varname&gt;</b> ] <b>matching</b> [<b>files |</b> <b>dirs</b> ] [<b>slice</b> ] <b>&lt;list of items with file globbing&gt;</b>] Places zero or more copies of the job in the queue based on files that match a <b>&lt;list of items with file globbing&gt;</b></dd> 
<dt><b>queue</b></dt> 
<dd>[<b>&lt;int expr&gt;</b> ] [<b>&lt;list of varnames&gt;</b> ] <b>from</b> [<b>slice</b> ] <b>&lt;file name&gt; | &lt;list of items&gt;</b>] Places zero or more copies of the job in the queue based on lines from the submit file or from <b>&lt;file name&gt;</b> <p>The optional argument <i>&lt;int expr&gt;</i> specifies how many times to repeat the job submission for a given set of arguments. It may be an integer or an expression that evaluates to an integer, and it defaults to 1. All but the first form of this command are various ways of specifying a list of items. When these forms are used <i>&lt;int</i> <i>expr&gt;</i> jobs will be queued for each item in the list. The <i>in</i>, <i>matching</i> and <i>from</i> keyword indicates how the list will be specified.</p> </dd>
</dl> <ul> <li><i>in</i> The list of items is an explicit comma and/or space separated <b>&lt;list of items&gt;</b>. If the <b>&lt;list of items&gt;</b> begins with an open paren, and the close paren is not on the same line as the open, then the list continues until a line that begins with a close paren is read from the submit file.</li> <li><i>matching</i> Each item in the <b>&lt;list of items with file</b> <b>globbing&gt;</b> will be matched against the names of files and directories relative to the current directory, the set of matching names is the resulting list of items.</li>
</ul> <ul> <li><i>files</i> Only filenames will matched.</li> <li><i>dirs</i> Only directory names will be matched.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><i>from</i> <b>&lt;file name&gt; | &lt;list of items&gt;</b> Each line from <b>&lt;file</b> <b>name&gt;</b> or <b>&lt;list of items&gt;</b> is a single item, this allows for multiple variables to be set for each item. Lines from <b>&lt;file</b> <b>name&gt;</b> or <b>&lt;list of items&gt;</b> will be split on comma and/or space until there are values for each of the variables specified in <b>&lt;list of varnames&gt;</b>. The last variable will contain the remainder of the line. When the <b>&lt;list of items&gt;</b> form is used, the list continues until the first line that begins with a close paren, and lines beginning with pound sign ('#') will be skipped. When using the <b>&lt;file name&gt;</b> form, if the <b>&lt;file name&gt;</b> ends with |, then it will be executed as a script whatever the script writes to <b>stdout</b> will be the list of items.</dd>
</dl>
<p>The optional argument <i>&lt;varname&gt;</i> or <i>&lt;list of varnames&gt;</i> is the name or names of variables that will be set to the value of the current item when queuing the job. If no <i>&lt;varname&gt;</i> is specified the variable ITEM will be used. Leading and trailing whitespace be trimmed. The optional argument <i>&lt;slice&gt;</i> is a python style slice selecting only some of the items in the list of items. Negative step values are not supported.</p>
<p>A submit file may contain more than one <b>queue</b> statement, and if desired, any commands may be placed between subsequent <b>queue</b> commands, such as new <b>input</b>, <b>output</b>, <b>error</b>, <b>initialdir</b>, or <b>arguments</b> commands. This is handy when submitting multiple runs into one cluster with one submit description file.</p>
<dl> 
<dt><b>universeuniverse = &lt;vanilla | scheduler | local | grid | java | vm | parallel | docker | container&gt;</b></dt> 
<dd>Specifies which HTCondor universe to use when running this job. The HTCondor universe specifies an HTCondor execution environment. <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Universe</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>vanilla</b></td> <td>The default (except where the configuration variable DEFAULT_UNIVERSE &lt;href=&quot;../admin-manual/configuration/submit.html#DEFAULT_UNIVERSE&quot;&gt; defines it otherwise).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>scheduler</b></td> <td>For a job that is to run on the machine where the job is submitted. Intended for a job that acts as a metascheduler and will not be preempted.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>local</b></td> <td>For a job that is to run on the machine where the job is submitted. Runs the job immediately and will not preempt the job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>grid</b></td> <td>Forwards the job to an external job management system. Further specification is done with the <b>grid_resource</b> command.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>java</b></td> <td>For programs written to the Java Virtual Machine.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>vm</b></td> <td>Facilitates the execution of a virtual machine.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>parallel</b></td> <td>For parallel jobs (e.g. MPI) that require multiple machines in order to run.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>docker</b></td> <td>Runs a docker container as an HTCondor job.</td> </tr> <tr> <td style="border-right-style: solid;"><b>container</b></td> <td>Runs a container as an HTCondor job using a supported container runtime system on the Execution Point.</td> </tr> </table> </dd> 
<dt><b>max_materializemax_materialize = &lt;limit&gt;</b></dt> 
<dd>Submit jobs as a late materialization factory and instruct the <i>condor_schedd</i> to keep the given number of jobs materialized. Use this option to reduce the load on the <i>condor_schedd</i> when submitting a large number of jobs. The limit can be an expression but it must evaluate to a constant at submit time. A limit less than 1 will be treated as unlimited. The <i>condor_schedd</i> can be configured to have a materialization limit as well, the lower of the two limits will be used. (see users-manual/submitting-a-job:submitting lots of jobs for more details).</dd> 
<dt><b>max_idlemax_idle = &lt;limit&gt;</b></dt> 
<dd>Submit jobs as a late materialization factory and instruct the <i>condor_schedd</i> to keep the given number of non-running jobs materialized. Use this option to reduce the load on the <i>condor_schedd</i> when submitting a large number of jobs. The limit may be an expression but it must evaluate to a constant at submit time. Jobs in the Held state are considered to be Idle for this limit. A limit of less than 1 will prevent jobs from being materialized although the factory will still be submitted to the <i>condor_schedd</i>. (see users-manual/submitting-a-job:submitting lots of jobs for more details).</dd>
</dl>
<p>COMMANDS FOR MATCHMAKING</p> <dl> 
<dt><b>rankrank = &lt;ClassAd Float Expression&gt;</b></dt> 
<dd>A ClassAd Floating-Point expression that states how to rank machines which have already met the requirements expression. Essentially, rank expresses preference. A higher numeric value equals better rank. HTCondor will give the job the machine with the highest rank. For example,</dd>
</dl> 
<pre>request_memory = max({60, Target.TotalSlotMemory})
rank = Memory
</pre>
<p>asks HTCondor to find all available machines with more than 60 megabytes of memory and give to the job the machine with the most amount of memory. The HTCondor User's Manual contains complete information on the syntax and available attributes that can be used in the ClassAd expression.</p>
<dl> 
<dt><b>request_cpusrequest_cpus = &lt;num-cpus&gt;</b></dt> 
<dd>A requested number of CPUs (cores). If not specified, the number requested will be 1. If specified, the expression</dd>
</dl> 
<pre>&amp;&amp; (RequestCpus &lt;= Target.Cpus)
</pre>
<p>is appended to the <b>requirements</b> expression for the job.</p>
<p>For pools that enable dynamic <i>condor_startd</i> provisioning, specifies the minimum number of CPUs requested for this job, resulting in a dynamic slot being created with this many cores.</p>
<dl> 
<dt><b>request_diskrequest_disk = &lt;quantity&gt;</b></dt> 
<dd>The requested amount of disk space in KiB requested for this job. If not specified, it will be set to the job ClassAd attribute DiskUsage &lt;href=&quot;../classad-attributes/job-classad-attributes.html#DiskUsage&quot;&gt;. The expression</dd>
</dl> 
<pre>&amp;&amp; (RequestDisk &lt;= Target.Disk)
</pre>
<p>is appended to the <b>requirements</b> expression for the job.</p>
<p>For pools that enable dynamic <i>condor_startd</i> provisioning, a dynamic slot will be created with at least this much disk space.</p>
<p>Characters may be appended to a numerical value to indicate units. <b>K</b> or <b>KB</b> indicates KiB, 2^ 10 numbers of bytes. <b>M</b> or <b>MB</b> indicates MiB, 2^ 20 numbers of bytes. <b>G</b> or <b>GB</b> indicates GiB, 2^ 30 numbers of bytes. <b>T</b> or <b>TB</b> indicates TiB, 2^ 40 numbers of bytes.</p>
<dl> 
<dt><b>retry_request_diskretry_request_disk = &lt;quantity&gt; [, &lt;quantity2&gt; [...]]</b></dt> 
<dd>The amount of disk in Kb the job should request if it is evicted from a slot for using more than the original <b>request_disk</b> value. <p>The value can be a single quantity, or a comma separated list of quantities. If more than one quantity is specified, each must be larger than the previous one.</p> <p>Characters may be appended to a numerical value to indicate units. <b>K</b> or <b>KB</b> indicates KiB, 2^ 10 numbers of bytes. <b>M</b> or <b>MB</b> indicates MiB, 2^ 20 numbers of bytes. <b>G</b> or <b>GB</b> indicates GiB, 2^ 30 numbers of bytes. <b>T</b> or <b>TB</b> indicates TiB, 2^ 40 numbers of bytes.</p> </dd> 
<dt><b>request_memoryrequest_memory = &lt;quantity&gt;</b></dt> 
<dd>The amount of memory this job needs in Mb. If not specified, the value is set by the configuration variable JOB_DEFAULT_REQUESTMEMORY &lt;href=&quot;../admin-manual/configuration/submit.html#JOB_DEFAULT_REQUESTMEMORY&quot;&gt;. The actual amount of memory used by a job is represented by the job ClassAd attribute MemoryUsage &lt;href=&quot;../classad-attributes/job-classad-attributes.html#MemoryUsage&quot;&gt;. <p>Characters may be appended to a numerical value to indicate units. <b>K</b> or <b>KB</b> indicates KiB, 2^ 10 numbers of bytes. <b>M</b> or <b>MB</b> indicates MiB, 2^ 20 numbers of bytes. <b>G</b> or <b>GB</b> indicates GiB, 2^ 30 numbers of bytes. <b>T</b> or <b>TB</b> indicates TiB, 2^ 40 numbers of bytes.</p> <p>The expression</p> </dd>
</dl> 
<pre>&amp;&amp; (RequestMemory &lt;= Target.Memory)
</pre>
<p>is appended to the <b>requirements</b> expression for the job.</p>
<dl> 
<dt><b>retry_request_memoryretry_request_memory = &lt;quantity&gt; [, &lt;quantity2&gt; [...]]</b></dt> 
<dd>The amount of memory in Mb the job should request if it is evicted from a slot for using more than the original <b>request_memory</b> value. <p>The value can be a single quantity, or a comma separated list of quantities. If more than one quantity is specified, each must be larger than the previous one.</p> <p>Characters may be appended to a numerical value to indicate units. <b>K</b> or <b>KB</b> indicates KiB, 2^ 10 numbers of bytes. <b>M</b> or <b>MB</b> indicates MiB, 2^ 20 numbers of bytes. <b>G</b> or <b>GB</b> indicates GiB, 2^ 30 numbers of bytes. <b>T</b> or <b>TB</b> indicates TiB, 2^ 40 numbers of bytes.</p> <p>When <b>retry_request_memory</b> is specified, when the job is evicted from a slot for using too much memory, the memory request of the job will be adjusted to the next quantity and the job will run again rather than being held. When the job is already requesting the last quantity in the list, it will be held if it uses too much memory.</p> <p>In the case where a cluster of jobs usually uses a smaller amount of memory, but occasionally needs a larger amount of memory, this command will allow the majority of jobs to match with smaller memory slots, and perhaps allow more of them to match and start, without wasting the larger amount of memory only seldomly needed. So, if most jobs in a cluster can run with 1 GB of memory, but some need 4 GB, then a submit file with:</p> </dd>
</dl> 
<pre>request_memory = 1 GB
retry_request_memory = 4 GB
</pre>
<p>will start every job with 1 Gb of memory, and those that fail due to exceeding the memory will be automatically restarted with 4 GB of memory.</p>
<dl> 
<dt><b>retry_request_memory_increaseretry_request_memory_increase = &lt;quantity or expression&gt;</b></dt> 
<dd>The amount of memory in Mb that should be added to the current memory request when the job is evicted from a slot for using too much memory. When used along with <b>retry_request_memory_max</b>, the memory request will continue to increase util it hits the max value. If a job that is at the max value is evicted for using too much memory it will be put on hold. If this submit command is used without <b>retry_request_memory_max</b>, the memory request will only be increased once. <p>The increase can be either a quantity to add to the memory request, or an expression that uses RequestMemory &lt;href=&quot;../classad-attributes/job-classad-attributes.html#RequestMemory&quot;&gt;. For example, and note that because <b>RequestMemory * 4</b> is a classad expression, a unit suffix is not allowed after the <i>4</i>:</p> </dd>
</dl> 
<pre>request_memory = 1 GB
retry_request_memory_increase = RequestMemory * 4
retry_request_memory_max = 16 GB
</pre>
<dl> 
<dt><b>retry_request_memory_maxretry_request_memory_max = &lt;quantity&gt;</b></dt> 
<dd>The maximum amount of memory in Mb that should be requested by the job when a <b>retry_request_memory_increase</b> is specified. If this command is used without <b>retry_request_memory_increase</b> it behaves the same as <b>retry_request_memory</b> with a single quantity.</dd> 
<dt><b>request_gpusrequest_gpus = &lt;num-gpus&gt;</b></dt> 
<dd>A requested number of GPUs. If not specified, no GPUs will be requested. If specified one of the expressions below</dd>
</dl> 
<pre>&amp;&amp; (TARGET.GPUs &gt;= RequestGPUs)
   or
&amp;&amp; (countMatches(MY.RequireGPUs,TARGET.AvailableGPUs) &gt;= RequestGPUs)
</pre>
<p>is appended to the <b>requirements</b> expression for the job. The first expression above is used when there is no constraint on the GPU properties specified in the submit file. The second expression is used when require_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#require_gpus&quot;&gt; or one of the GPU property constraints such as gpus_minimum_memory &lt;href=&quot;../man-pages/htcondor-jdl.html#gpus_minimum_memory&quot;&gt; is used.</p>
<p>For pools that enable dynamic <i>condor_startd</i> provisioning, <b>request_gpus</b> specifies the minimum number of GPUs requested for this job, resulting in a dynamic slot being created with this many GPUs with the required properties.</p>
<dl> 
<dt><b>require_gpusrequire_gpus = &lt;constraint-expression&gt;</b></dt> 
<dd>A constraint on the properties of GPUs when used with a non-zero request_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#request_gpus&quot;&gt; value. This expression will be combined with constraints generated by the use of one or more of gpus_minimum_capability &lt;href=&quot;../man-pages/htcondor-jdl.html#gpus_minimum_capability&quot;&gt;, gpus_minimum_memory &lt;href=&quot;../man-pages/htcondor-jdl.html#gpus_minimum_memory&quot;&gt;, gpus_minimum_runtime &lt;href=&quot;../man-pages/htcondor-jdl.html#gpus_minimum_runtime&quot;&gt;, or gpus_maximum_capability &lt;href=&quot;../man-pages/htcondor-jdl.html#gpus_maximum_capability&quot;&gt;. If not specified, no constraint on GPUs will be added to the job. If specified and <b>request_gpus</b> is non-zero, the expression</dd>
</dl> 
<pre>&amp;&amp; (countMatches(MY.RequireGPUs, TARGET.AvailableGPUs) &gt;= RequestGPUs)
</pre>
<p>is appended to the <b>requirements</b> expression for the job. This expression cannot be evaluated by HTCondor prior to version 9.8.0. A warning to this will effect will be printed when <i>condor_submit</i> detects this condition.</p>
<p>For pools that enable dynamic <i>condor_startd</i> provisioning and are at least version 9.8.0, the constraint will be tested against the properties of AvailableGPUs and only those that match will be assigned to the dynamic slot.</p>
<p>request_GPUsrequest_GPUs</p>

<dl> 
<dt><b>request_&lt;name&gt;request_&lt;name&gt; = &lt;quantity&gt;</b></dt> 
<dd>The required amount of the custom machine resource identified by <b>&lt;name&gt;</b> that this job needs. The custom machine resource is defined in the machine's configuration. Machines that have available GPUs will define <b>&lt;name&gt;</b> to be <b>GPUs</b>. <b>&lt;name&gt;</b> must be at least two characters, and must not begin with <b>_</b>. If <b>&lt;name&gt;</b> is either <b>Cpu</b> or <b>Gpu</b> a warning will be printed since these are common typos.</dd> 
<dt><b>gpus_minimum_capabilitygpus_minimum_capability = &lt;version&gt; gpus_maximum_capabilitygpus_maximum_capability = &lt;version&gt;</b></dt> 
<dd>The mininum or maximum required Capability value of the GPU, inclusive. Specified as a floating point value (for example <b>8.5</b>). Use of one or more of these commands will create or modify the require_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#require_gpus&quot;&gt; expression unless that expression already references the GPU property <b>Capabilities</b>. When request_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#request_gpus&quot;&gt; is not used, these commands are ignored.</dd> 
<dt><b>gpus_minimum_memorygpus_minimum_memory = &lt;quantity&gt;</b></dt> 
<dd>The mininum quantity of GPU memory in MiB that a GPU must have in order to run the job. <p>Characters may be appended to a numerical value to indicate units. <b>K</b> or <b>KB</b> indicates KiB, 2^ 10 numbers of bytes. <b>M</b> or <b>MB</b> indicates MiB, 2^ 20 numbers of bytes. <b>G</b> or <b>GB</b> indicates GiB, 2^ 30 numbers of bytes. <b>T</b> or <b>TB</b> indicates TiB, 2^ 40 numbers of bytes.</p> <p>Use of this command will create or modify the require_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#require_gpus&quot;&gt; expression unless that expression already references the GPU property <b>GlobalMemoryMB</b>. When request_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#request_gpus&quot;&gt; is not used, this command is ignored.</p> </dd> 
<dt><b>gpus_minimum_runtimegpus_minimum_runtime = &lt;version&gt;</b></dt> 
<dd>The version of the GPU (usually CUDA) runtime used or required by this job, specified as <b>&lt;major&gt;.&lt;minor&gt;</b> (for example, <b>9.1</b>). If the minor version number is zero, you may specify only the major version number. A single version number of 1000 or higher is assumed to be the integer-coded version number using the Nvida convention of (<b>major * 1000 + (minor * 10)</b>). Use of this command will create or modify the require_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#require_gpus&quot;&gt; expression unless that expression already references the GPU property <b>MaxSupportedVersion</b>. When request_gpus &lt;href=&quot;../man-pages/htcondor-jdl.html#request_gpus&quot;&gt; is not used, this command is ignored.</dd> 
<dt><b>cuda_versioncuda_version = &lt;version&gt;</b></dt> 
<dd>The version of the CUDA runtime, if any, used or required by this job, specified as <b>&lt;major&gt;.&lt;minor&gt;</b> (for example, <b>9.1</b>). If the minor version number is zero, you may specify only the major version number. A single version number of 1000 or higher is assumed to be the integer-coded version number (<b>major * 1000 + (minor % 100)</b>). <p>This command has been superseded by gpus_minimum_runtime &lt;href=&quot;../man-pages/htcondor-jdl.html#gpus_minimum_runtime&quot;&gt;, but it will still work if machines advertise the <b>CUDAMaxSupportedVersion</b> attribute. This does <i>not</i> arrange for the CUDA runtime to be present, only for the job to run on a machine whose driver supports the specified version.</p> </dd> 
<dt><b>requirementsrequirements = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>The requirements command is a boolean ClassAd expression which uses C-like operators. In order for any job in this cluster to run on a given machine, this requirements expression must evaluate to true on the given machine. <p>For scheduler and local universe jobs, the requirements expression is evaluated against the <b>Scheduler</b> ClassAd which represents the the <i>condor_schedd</i> daemon running on the access point, rather than a remote machine. Like all commands in the submit description file, if multiple requirements commands are present, all but the last one are ignored. By default, <i>condor_submit</i> appends the following clauses to the requirements expression:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>Arch and OpSys are set equal to the Arch and OpSys of the submit machine. In other words: unless you request otherwise, HTCondor will give your job machines with the same architecture and operating system version as the machine running <i>condor_submit</i>.</dd> 
<dt>2.</dt> 
<dd>Cpus &gt;= RequestCpus, if the job ClassAd attribute RequestCpus &lt;href=&quot;../classad-attributes/job-classad-attributes.html#RequestCpus&quot;&gt; is defined.</dd> 
<dt>3.</dt> 
<dd>Disk &gt;= RequestDisk, if the job ClassAd attribute RequestDisk &lt;href=&quot;../classad-attributes/job-classad-attributes.html#RequestDisk&quot;&gt; is defined. Otherwise, Disk &gt;= DiskUsage is appended to the requirements. The DiskUsage &lt;href=&quot;../classad-attributes/job-classad-attributes.html#DiskUsage&quot;&gt; attribute is initialized to the size of the executable plus the size of any files specified in a <b>transfer_input_files</b> command. It exists to ensure there is enough disk space on the target machine for HTCondor to copy over both the executable and needed input files. The DiskUsage &lt;href=&quot;../classad-attributes/job-classad-attributes.html#DiskUsage&quot;&gt; attribute represents the maximum amount of total disk space required by the job in kilobytes. HTCondor automatically updates the DiskUsage &lt;href=&quot;../classad-attributes/job-classad-attributes.html#DiskUsage&quot;&gt; attribute approximately every 20 minutes while the job runs with the amount of space being used by the job on the execute machine.</dd> 
<dt>4.</dt> 
<dd>Memory &gt;= RequestMemory, if the job ClassAd attribute RequestMemory &lt;href=&quot;../classad-attributes/job-classad-attributes.html#RequestMemory&quot;&gt; is defined.</dd> 
<dt>5.</dt> 
<dd>If Universe is set to Vanilla, FileSystemDomain is set equal to the access point's FileSystemDomain.</dd>
</dl>
<p>View the requirements of a job which has already been submitted (along with everything else about the job ClassAd) with the command <i>condor_q -l</i>; see the command reference for condor_q. Also, see the HTCondor Users Manual for complete information on the syntax and available attributes that can be used in the ClassAd expression.</p>
<p>FILE TRANSFER COMMANDS</p> 

<dl> 
<dt><b>dont_encrypt_input_filesdont_encrypt_input_files = &lt; file1,file2,file... &gt;</b></dt> 
<dd>A comma and/or space separated list of input files that are not to be network encrypted when transferred with the file transfer mechanism. Specification of files in this manner overrides configuration that would use encryption. Each input file must also be in the list given by <b>transfer_input_files</b>. When a path to an input file or directory is specified, this specifies the path to the file on the submit side. A single wild card character (<b>*</b>) may be used in each file name.   </dd> 
<dt><b>dont_encrypt_output_filesdont_encrypt_output_files = &lt; file1,file2,file... &gt;</b></dt> 
<dd>A comma and/or space separated list of output files that are not to be network encrypted when transferred back with the file transfer mechanism. Specification of files in this manner overrides configuration that would use encryption. The output file(s) must also either be in the list given by <b>transfer_output_files</b> or be discovered and to be transferred back with the file transfer mechanism. When a path to an output file or directory is specified, this specifies the path to the file on the execute side. A single wild card character (<b>*</b>) may be used in each file name.</dd> 
<dt><b>encrypt_execute_directoryencrypt_execute_directory = &lt;True | False&gt;</b></dt> 
<dd>Defaults to <b>False</b>. If set to <b>True</b>, HTCondor will encrypt the contents of the remote scratch directory of the machine where the job is executed. This encryption is transparent to the job itself, but ensures that files left behind on the local disk of the execute machine, perhaps due to a system crash, will remain private. In addition, <i>condor_submit</i> will append to the job's <b>requirements</b> expression</dd>
</dl> 
<pre>&amp;&amp; (TARGET.HasEncryptExecuteDirectory)
</pre>
<p>to ensure the job is matched to a machine that is capable of encrypting the contents of the execute directory. This support is limited to Windows platforms that use the NTFS file system and Linux platforms with the <i>ecryptfs-utils</i> package installed.</p>

<dl> 
<dt><b>encrypt_input_filesencrypt_input_files = &lt; file1,file2,file... &gt;</b></dt> 
<dd>A comma and/or space separated list of input files that are to be network encrypted when transferred with the file transfer mechanism. Specification of files in this manner overrides configuration that would not use encryption. Each input file must also be in the list given by <b>transfer_input_files</b>. When a path to an input file or directory is specified, this specifies the path to the file on the submit side. A single wild card character (<b>*</b>) may be used in each file name. The method of encryption utilized will be as agreed upon in security negotiation; if that negotiation failed, then the file transfer mechanism must also fail for files to be network encrypted.   </dd> 
<dt><b>encrypt_output_filesencrypt_output_files = &lt; file1,file2,file... &gt;</b></dt> 
<dd>A comma and/or space separated list of output files that are to be network encrypted when transferred back with the file transfer mechanism. Specification of files in this manner overrides configuration that would not use encryption. The output file(s) must also either be in the list given by <b>transfer_output_files</b> or be discovered and to be transferred back with the file transfer mechanism. When a path to an output file or directory is specified, this specifies the path to the file on the execute side. A single wild card character (<b>*</b>) may be used in each file name. The method of encryption utilized will be as agreed upon in security negotiation; if that negotiation failed, then the file transfer mechanism must also fail for files to be network encrypted.</dd> 
<dt><b>erase_output_and_error_on_restarterase_output_and_error_on_restart = &lt; true | false&gt;</b></dt> 
<dd>If false, and <b>when_to_transfer_output</b> is <b>ON_EXIT_OR_EVICT</b>, HTCondor will append to the output and error logs rather than erase (truncate) them when the job restarts.</dd> 
<dt><b>max_transfer_input_mbmax_transfer_input_mb = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>This integer expression specifies the maximum allowed total size in MiB of the input files that are transferred for a job. This expression does not apply to grid universe or files transferred via file transfer plug-ins. The expression may refer to attributes of the job. The special value -1 indicates no limit. If not defined, the value set by configuration variable MAX_TRANSFER_INPUT_MB &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_TRANSFER_INPUT_MB&quot;&gt; is used. If the observed size of all input files at submit time is larger than the limit, the job will be immediately placed on hold with a HoldReasonCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonCode&quot;&gt; value of 32. If the job passes this initial test, but the size of the input files increases or the limit decreases so that the limit is violated, the job will be placed on hold at the time when the file transfer is attempted.</dd> 
<dt><b>max_transfer_output_mbmax_transfer_output_mb = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>This integer expression specifies the maximum allowed total size in MiB of the output files that are transferred for a job. This expression does not apply to grid universe or files transferred via file transfer plug-ins. The expression may refer to attributes of the job. The special value -1 indicates no limit. If not set, the value set by configuration variable MAX_TRANSFER_OUTPUT_MB &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_TRANSFER_OUTPUT_MB&quot;&gt; is used. If the total size of the job's output files to be transferred is larger than the limit, the job will be placed on hold with a HoldReasonCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonCode&quot;&gt; value of 33. The output will be transferred up to the point when the limit is hit, so some files may be fully transferred, some partially, and some not at all.   </dd> 
<dt><b>output_destinationoutput_destination = &lt;destination-URL&gt;</b></dt> 
<dd>When present, defines a URL that specifies both a plug-in and a destination for the transfer of the entire output sandbox or a subset of output files as specified by the submit command <b>transfer_output_files</b>. The plug-in does the transfer of all the files in the sandbox, except for the standard output and standard error files. By default these two files go back To the access point. To also send these two to the <i>output_destination</i>, set output &lt;href=&quot;../man-pages/htcondor-jdl.html#output&quot;&gt; and/or error &lt;href=&quot;../man-pages/htcondor-jdl.html#error&quot;&gt; to the same value as the <i>output_destination</i>. Only one of this command or output_directory &lt;href=&quot;../man-pages/htcondor-jdl.html#output_directory&quot;&gt; may be used. The HTCondor Administrator's manual has full details.</dd> 
<dt><b>output_directoryoutput_directory = &lt;dir&gt;</b></dt> 
<dd>When present, defines the directory where the entire output sandbox or a subset of output files as specified by the submit command transfer_output_files &lt;href=&quot;../man-pages/htcondor-jdl.html#transfer_output_files&quot;&gt; will be transferred to. Only one of this command or output_destination &lt;href=&quot;../man-pages/htcondor-jdl.html#output_destination&quot;&gt; may be used. To specify a separate sub-directory for each job, &lt;dir&gt; can include $() expansions For example:</dd>
</dl> 
<pre>output_directory = /path/to/output/$INT(ClusterId,%05d)/$(JobId)
</pre>
<p>Will transfer the output into a separate directory for each submission, with a separate subdirectory for each job. <b>$INT(ClusterId,%05d)</b> prints the ClusterId with a minimum of 5 digits using leading 0's, so if the ClusterId of the submission is 95, the output directories will be</p> 
<pre>/path/to/output/00095/95.0/
/path/to/output/00095/95.1/
...
</pre>
<dl> 
<dt><b>should_transfer_filesshould_transfer_files = &lt;YES | NO | IF_NEEDED &gt;</b></dt> 
<dd>The <b>should_transfer_files</b> setting is used to define if HTCondor should transfer files to and from the remote machine where the job runs. The file transfer mechanism is used to run jobs on machines which do not have a shared file system with the submit machine. <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>Behavior</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>YES</b></td> <td>Always transfer files for the job.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>NO</b></td> <td>Disables HTCondor's file transfer mechanism.</td> </tr> <tr> <td style="border-right-style: solid;"><b>IF_NEEDED</b></td> <td>Does not transfer files for the job if it is matched with a resource in the same FileSystemDomain &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#FileSystemDomain&quot;&gt; as the access point (and therefore, on a machine with the same shared file system). If the job is matched with a remote resource in a different FileSystemDomain &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#FileSystemDomain&quot;&gt;, HTCondor will transfer the necessary files.</td> </tr> </table> <p>For more information about this and other settings related to transferring files, see the HTCondor User's manual section on the file transfer mechanism.</p> <p><b>Note:</b></p> </dd>
</dl> <p><b>should_transfer_files</b> is not supported for jobs submitted to the grid universe.</p><dl> 
<dt><b>skip_filechecksskip_filechecks = &lt;True | False&gt;</b></dt> 
<dd>When <b>True</b>, file permission checks for the submitted job are disabled. When <b>False</b>, file permissions are checked; this is the behavior when this command is not present in the submit description file. File permissions are checked for read permissions on all input files, such as those defined by commands <b>input</b> and <b>transfer_input_files</b>, and for write permission to output files, such as a log file defined by <b>log</b> and output files defined with <b>output</b> or <b>transfer_output_files</b>.</dd> 
<dt><b>skip_if_dataflowskip_if_dataflow = &lt;True | False&gt;</b></dt> 
<dd>A boolean value that defaults to <b>False</b>. When <b>True</b>, marks this job as a dataflow job. Dataflow jobs are marked as completed and skipped if all of their output files exist and have newer modification dates than all of the input files, similar to how the &quot;make&quot; program works.</dd> 
<dt><b>stream_errorstream_error = &lt;True | False&gt;</b></dt> 
<dd>If <b>True</b>, then <b>stderr</b> is streamed back to the machine from which the job was submitted. If <b>False</b>, <b>stderr</b> is stored locally and transferred back when the job completes. This command is ignored if the job ClassAd attribute TransferErr &lt;href=&quot;../classad-attributes/job-classad-attributes.html#TransferErr&quot;&gt; is <b>False</b>. The default value is <b>False</b>. This command must be used in conjunction with <b>error</b>, otherwise <b>stderr</b> will sent to <b>/dev/null</b> on Unix machines and ignored on Windows machines.</dd> 
<dt><b>stream_inputstream_input = &lt;True | False&gt;</b></dt> 
<dd>If <b>True</b>, then <b>stdin</b> is streamed from the machine on which the job was submitted. The default value is <b>False</b>. The command is only relevant for jobs submitted to the vanilla or java universes, and it is ignored by the grid universe. This command must be used in conjunction with <b>input</b>, otherwise <b>stdin</b> will be <b>/dev/null</b> on Unix machines and ignored on Windows machines.</dd> 
<dt><b>stream_outputstream_output = &lt;True | False&gt;</b></dt> 
<dd>If <b>True</b>, then <b>stdout</b> is streamed back to the machine from which the job was submitted. If <b>False</b>, <b>stdout</b> is stored locally and transferred back when the job completes. This command is ignored if the job ClassAd attribute TransferOut &lt;href=&quot;../classad-attributes/job-classad-attributes.html#TransferOut&quot;&gt; is <b>False</b>. The default value is <b>False</b>. This command must be used in conjunction with <b>output</b>, otherwise <b>stdout</b> will sent to <b>/dev/null</b> on Unix machines and ignored on Windows machines.</dd> 
<dt><b>transfer_executabletransfer_executable = &lt;True | False&gt;</b></dt> 
<dd>This command is applicable to jobs submitted to the grid and vanilla universes. If <b>transfer_executable</b> is set to <b>False</b>, then HTCondor looks for the executable on the remote machine, and does not transfer the executable over. This is useful for an already pre-staged executable. The default value is <b>True</b>.</dd> 
<dt><b>transfer_input_filestransfer_input_files = &lt; file1,file2,file... &gt;</b></dt> 
<dd>A comma-delimited list of all the files and directories to be transferred into the working directory for the job, before the job is started. By default, the file specified in the <b>executable</b> command and any file specified in the <b>input</b> command (for example, <b>stdin</b>) are transferred. <p>When a path to an input file or directory is specified, this specifies the path to the file on the submit side. The file is placed in the job's temporary scratch directory on the execute side, and it is named using the base name of the original path. For example, <b>/path/to/input_file</b> becomes <b>input_file</b> in the job's scratch directory.</p> <p>When a directory is specified, the behavior depends on whether there is a trailing path separator character. When a directory is specified with a trailing path separator, it is as if each of the items within the directory were listed in the transfer list. Therefore, the contents are transferred, but the directory itself is not. When there is no trailing path separator, the directory itself is transferred with all of its contents inside it. On platforms such as Windows where the path separator is not a forward slash (/), a trailing forward slash is treated as equivalent to a trailing path separator. An example of an input directory specified with a trailing forward slash is <b>input_data/</b>.</p> <p>For grid universe jobs other than HTCondor-C, the transfer of directories is not currently supported.</p> <p>Symbolic links to files are transferred as the files they point to. Transfer of symbolic links to directories is not currently supported.</p> <p>For vanilla and vm universe jobs only, a file may be specified by giving a URL, instead of a file name. The implementation for URL transfers requires both configuration and available plug-in.</p> <p>If you have a plugin which handles <b>https://</b> URLs (and HTCondor ships with one enabled), HTCondor supports pre-signing S3 URLs. This allows you to specify S3 URLs for this command, for <b>transfer_output_remaps</b>, and for <b>output_destination</b>. By pre-signing the URLs on the submit node, HTCondor avoids transferring your S3 credentials to the execute node. You must specify <b>aws_access_key_id_file</b> and <b>aws_secret_access_key_file</b>; you may specify <b>aws_region</b>, if necessary; see below. To use the S3 service provided by AWS, use S3 URLs of the following forms:</p> </dd>
</dl> 
<pre># For older buckets that aren't region-specific.
s3://&lt;bucket&gt;/&lt;key&gt;
# For newer, region-specific buckets.
s3://&lt;bucket&gt;.s3.&lt;region&gt;.amazonaws.com/&lt;key&gt;
</pre>
<p>To use other S3 services, where <b>&lt;host&gt;</b> must contain a <b>.</b>:</p> 
<pre>s3://&lt;host&gt;/&lt;key&gt;
# If necessary
aws_region = &lt;region&gt;
</pre>
<p>You may specify the corresponding access key ID and secret access key with <b>s3_access_key_id_file</b> and <b>s3_secret_access_key_file</b> if you prefer (which may reduce confusion, if you're not using AWS).</p>
<p>If you must access S3 using temporary credentials, you may specify the temporary credentials using <b>aws_access_key_id_file</b> and <b>aws_secret_access_key_file</b> for the files containing the corresponding temporary token, and <b>+EC2SessionToken</b> for the file containing the session token.</p>
<p>Temporary credentials have a limited lifetime. If you are using S3 only to download input files, the job must start before the credentials expire. If you are using S3 to upload output files, the job must finish before the credentials expire. HTCondor does not know when the credentials will expire; if they do so before they are needed, file transfer will fail.</p>
<p>HTCondor does not presently support transferring entire buckets or directories from S3.</p>
<p>HTCondor supports Google Cloud Storage URLs -- <b>gs://</b> -- via Google's &quot;interoperability&quot; API. You may specify <b>gs://</b> URLs as if they were <b>s3://</b> URLs, and they work the same way. You may specify the corresponding access key ID and secret access key with <b>gs_access_key_id_file</b> and <b>gs_secret_access_key_file</b> if you prefer (which may reduce confusion).</p>
<p>Note that (at present), you may not provide more than one set of credentials for <b>s3://</b> or <b>gs://</b> file transfer; this implies that all such URLs download from or upload to the same service.</p>
<dl> 
<dt><b>public_input_filespublic_input_files = &lt;file, file2&gt;</b></dt> 
<dd>A list of files on the AP that HTCondor should use a pre-configured HTTP server on the AP to transfer. These files will not be encrypted, and will be publicly fetchable by anyone who knows their name.</dd> 
<dt><b>transfer_output_filestransfer_output_files = &lt; file1,file2,file... &gt;</b></dt> 
<dd>This command forms an explicit list of output files and directories to be transferred back from the temporary working directory on the execute machine to the access point. If there are multiple files, they must be delimited with commas. Setting <b>transfer_output_files</b> to the empty string (&quot;&quot;) means that no files are to be transferred. <p>For HTCondor-C jobs and all other non-grid universe jobs, if <b>transfer_output_files</b> is not specified, HTCondor will automatically transfer back all files in the job's temporary working directory which have been modified or created by the job. Subdirectories are not scanned for output, so if output from subdirectories is desired, the output list must be explicitly specified. For grid universe jobs other than HTCondor-C, desired output files must also be explicitly listed. Another reason to explicitly list output files is for a job that creates many files, and the user wants only a subset transferred back.</p> <p>For grid universe jobs other than with grid type <b>condor</b>, to have files other than standard output and standard error transferred from the execute machine back to the access point, do use <b>transfer_output_files</b>, listing all files to be transferred. These files are found on the execute machine in the working directory of the job.</p> <p>When a path to an output file or directory is specified, it specifies the path to the file on the execute side. As a destination on the submit side, the file is placed in the job's initial working directory, and it is named using the base name of the original path. For example, <b>path/to/output_file</b> becomes <b>output_file</b> in the job's initial working directory. The name and path of the file that is written on the submit side may be modified by using <b>transfer_output_remaps</b>. Note that this remap function only works with files but not with directories.</p> <p>When a directory is specified, the behavior depends on whether there is a trailing path separator character. When a directory is specified with a trailing path separator, it is as if each of the items within the directory were listed in the transfer list. Therefore, the contents are transferred, but the directory itself is not. When there is no trailing path separator, the directory itself is transferred with all of its contents inside it. On platforms such as Windows where the path separator is not a forward slash (/), a trailing forward slash is treated as equivalent to a trailing path separator. An example of an input directory specified with a trailing forward slash is <b>input_data/</b>.</p> <p>For grid universe jobs other than HTCondor-C, the transfer of directories is not currently supported.</p> <p>Symbolic links to files are transferred as the files they point to. Transfer of symbolic links to directories is not currently supported.</p> </dd> 
<dt><b>transfer_checkpoint_filestransfer_checkpoint_files = &lt; file1,file2,file3... &gt;</b></dt> 
<dd>If present, this command defines the list of files and/or directories which constitute the job's checkpoint. When the job successfully checkpoints -- see <b>checkpoint_exit_code</b> -- these files will be transferred to the submit node's spool. <p>If this command is absent, the output is transferred instead.</p> <p>If no files or directories are specified, nothing will be transferred. This is generally not useful.</p> <p>The list is interpreted like <b>transfer_output_files</b>, but there is no corresponding <b>remaps</b> command.</p>   </dd> 
<dt><b>checkpoint_destinationcheckpoint_destination = &lt;destination-URL&gt;</b></dt> 
<dd>When present, defines a URL that specifies both a plug-in and a destination for the transfer of the entire checkpoint of a job. The plug-in does the transfer of files, and no files are sent back to the access point.</dd> 
<dt><b>preserve_relative_pathspreserve_relative_paths = &lt; True | False &gt;</b></dt> 
<dd>For vanilla and Docker -universe jobs (and others that use the shadow), this command modifies the behavior of the file transfer commands. When set to true, the destination for an entry that is a relative path in a file transfer list becomes its relative path, not its basename. For example, <b>input_data/b</b> (and its contents, if it is a directory) will be transferred to <b>input_data/b</b>, not <b>b</b>. This applies to the input, output, and checkpoint lists. <p>Trailing slashes are ignored when <b>preserve_relative_paths</b> is set.</p> </dd> 
<dt><b>transfer_output_remapstransfer_output_remaps = &lt; &quot; name = newname ; name2 = newname2 ... &quot;&gt;</b></dt> 
<dd>This specifies the name (and optionally path) to use when downloading output files from the completed job. Normally, output files are transferred back to the initial working directory with the same name they had in the execution directory. This gives you the option to save them with a different path or name. If you specify a relative path, the final path will be relative to the job's initial working directory, and HTCondor will create directories as necessary to transfer the file. <p><i>name</i> describes an output file name produced by your job, and <i>newname</i> describes the file name it should be downloaded to. Multiple remaps can be specified by separating each with a semicolon. If you wish to remap file names that contain equals signs or semicolons, these special characters may be escaped with a backslash. You cannot specify directories to be remapped.</p> <p>Note that whether an output file is transferred is controlled by <b>transfer_output_files</b>. Listing a file in <b>transfer_output_remaps</b> is not sufficient to cause it to be transferred.</p> </dd> 
<dt><b>transfer_pluginstransfer_plugins = &lt; tag=plugin ; tag2,tag3=plugin2 ... &gt;</b></dt> 
<dd>Specifies the file transfer plugins (see ../admin-manual/file-and-cred-transfer) that should be transferred along with the input files prior to invoking file transfer plugins for files specified in <i>transfer_input_files</i>. <i>tag</i> should be a URL prefix that is used in <i>transfer_input_files</i>, and <i>plugin</i> is the path to a file transfer plugin that will handle that type of URL transfer.</dd> 
<dt><b>when_to_transfer_outputwhen_to_transfer_output = &lt; ON_EXIT | ON_EXIT_OR_EVICT | ON_SUCCESS &gt;</b></dt> 
<dd> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td>When output files are transferred</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ON_EXIT</b></td> <td>When the job completes (exits on its own). If a job is evicted and started again, the subsequent execution will start with only the executable and input files in the scratch directory sandbox.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ON_EXIT_OR_EVICT</b></td> <td>When the job completes (exits on its own) and when the job is evicted. When the job is evicted, HTCondor will transfer the output files to a temporary directory on the submit node (determined by the SPOOL &lt;href=&quot;../admin-manual/configuration/global.html#SPOOL&quot;&gt; configuration variable). When the job restarts, these files will be transferred instead of the input files.</td> </tr> <tr> <td style="border-right-style: solid;"><b>ON_SUCCESS</b></td> <td>Only when the job completes successfully. Success is defined by the <b>success_exit_code</b> command, which must be set, even if the successful value is the default <b>0</b>. This prevents the job from going on hold if it does not produce all of the output files when it fails.</td> </tr> </table> <p>If <b>transfer_output_files</b> is not set, HTCondor considers all new files in the sandbox's top-level directory to be the output; subdirectories and their contents will not be transferred.</p> <p>In all three cases, the job will go on hold if <b>transfer_output_files</b> specifies a file which does not exist at transfer time.</p> </dd> 
<dt><b>aws_access_key_id_fileaws_access_key_id_file = file_name OR s3_access_key_id_files3_access_key_id_file = file_name</b></dt> 
<dd>One of these commands is required if you specify an <b>s3://</b> URL; they specify the file containing the access key ID (and only the access key ID) used to pre-sign the URLs. Use only one.</dd> 
<dt><b>aws_secret_access_key_fileaws_secret_access_key_file = file_name OR s3_secret_access_key_files3_secret_access_key_file = file_name</b></dt> 
<dd>One of these commands is required if you specify an <b>s3://</b> URL; they specify the file containing the secret access key (and only the secret access key) used to pre-sign the URLs. Use only one.</dd> 
<dt><b>aws_regionaws_region = &lt;name of aws region&gt;</b></dt> 
<dd>Optional if you specify an S3 URL (and ignored otherwise), this command specifies the region to use if one is not specified in the URL.</dd> 
<dt><b>gs_access_key_id_filegs_access_key_id_file = path to key file</b></dt> 
<dd>Required if you specify a <b>gs://</b> URLs, this command specifies the file containing the access key ID (and only the access key ID) used to pre-sign the URLs.</dd> 
<dt><b>gs_secret_access_key_filegs_secret_access_key_file = path to secret access key file</b></dt> 
<dd>Required if you specify a <b>gs://</b> URLs, this command specifies the file containing the secret access key (and only the secret access key) used to pre-sign the URLs.</dd>
</dl>
<p>POLICY COMMANDS</p> <dl> 
<dt><b>allowed_execute_durationallowed_execute_duration = &lt;integer&gt;</b></dt> 
<dd>The longest time for which a job may be executing in seconds. Jobs which exceed this duration will go on hold, with hold code 47. (see codes-other-values/hold-reason-codes:Hold Reason Codes ) <p>This time does not include file-transfer time. Jobs which self-checkpoint have this long to write out each checkpoint.</p> <p>This attribute is intended to help minimize the time wasted by jobs which may erroneously run forever.</p> </dd> 
<dt><b>allowed_job_durationallowed_job_duration = &lt;integer&gt;</b></dt> 
<dd>The longest time for which a job may continuously be in the running state, in seconds. Jobs which exceed this duration will go on hold, with hold code 46. (see codes-other-values/hold-reason-codes:Hold Reason Codes ) Exiting the running state resets the job duration used by this command. <p>This command is intended to help minimize the time wasted by jobs which may erroneously run forever.</p> </dd> 
<dt><b>max_retriesmax_retries = &lt;integer&gt;</b></dt> 
<dd>The maximum number of retries allowed for this job (must be non-negative). If the job fails (does not exit with the <b>success_exit_code</b> exit code) it will be retried up to <b>max_retries</b> times (unless retries are ceased because of the <b>retry_until</b> command). If <b>max_retries</b> is not defined, and either <b>retry_until</b> or <b>success_exit_code</b> is, the value of DEFAULT_JOB_MAX_RETRIES &lt;href=&quot;../admin-manual/configuration/submit.html#DEFAULT_JOB_MAX_RETRIES&quot;&gt; will be used for the maximum number of retries. <p>The combination of the <b>max_retries</b>, <b>retry_until</b>, and <b>success_exit_code</b> commands causes an appropriate <b>OnExitRemove</b> expression to be automatically generated. If retry command(s) and <b>on_exit_remove</b> are both defined, the <b>OnExitRemove</b> expression will be generated by OR'ing the expression specified in <b>OnExitRemove</b> and the expression generated by the retry commands.</p> </dd> 
<dt><b>retry_untilretry_until = &lt;Integer | ClassAd Boolean Expression&gt;</b></dt> 
<dd>An integer value or boolean expression that prevents further retries from taking place, even if <b>max_retries</b> have not been exhausted. If <b>retry_until</b> is an integer, the job exiting with that exit code will cause retries to cease. If <b>retry_until</b> is a ClassAd expression, the expression evaluating to <b>True</b> will cause retries to cease. For example, if you only want to retry exit codes 17, 34, and 81:</dd>
</dl> 
<pre>max_retries = 5
retry_until = !member( ExitCode, {17, 34, 81} )
</pre>
<dl> 
<dt><b>success_exit_codesuccess_exit_code = &lt;integer&gt;</b></dt> 
<dd>The exit code that is considered successful for this job. Defaults to 0 if not defined. <p><b>Note</b>: non-zero values of success_exit_code should generally not be used for DAG node jobs, unless <b>when_to_transfer_output</b> is set to <b>ON_SUCCESS</b> in order to avoid failed jobs going on hold.</p> <p>At the present time, <i>condor_dagman</i> does not take into account the value of <b>success_exit_code</b>. This means that, if <b>success_exit_code</b> is set to a non-zero value, <i>condor_dagman</i> will consider the job failed when it actually succeeds. For single-proc DAG node jobs, this can be overcome by using a POST script that takes into account the value of <b>success_exit_code</b> (although this is not recommended). For multi-proc DAG node jobs, there is currently no way to overcome this limitation.</p> </dd> 
<dt><b>checkpoint_exit_codecheckpoint_exit_code = &lt;integer&gt;</b></dt> 
<dd>The exit code which indicates that the executable has exited after successfully taking a checkpoint. The checkpoint will transferred and the executable restarted. See users-manual/self-checkpointing-applications:Self-Checkpointing Applications for details.</dd> 
<dt><b>holdhold = &lt;True | False&gt;</b></dt> 
<dd>If <b>hold</b> is set to <b>True</b>, then the submitted job will be placed into the Hold state. Jobs in the Hold state will not run until released by <i>condor_release</i>. Defaults to <b>False</b>.</dd> 
<dt><b>keep_claim_idlekeep_claim_idle = &lt;integer&gt;</b></dt> 
<dd>An integer number of seconds that a job requests the <i>condor_schedd</i> to wait before releasing its claim after the job exits or after the job is removed. <p>The process by which the <i>condor_schedd</i> claims a <i>condor_startd</i> is somewhat time-consuming. To amortize this cost, the <i>condor_schedd</i> tries to reuse claims to run subsequent jobs, after a job using a claim is done. However, it can only do this if there is an idle job in the queue at the moment the previous job completes. Sometimes, and especially for the node jobs when using DAGMan, there is a subsequent job about to be submitted, but it has not yet arrived in the queue when the previous job completes. As a result, the <i>condor_schedd</i> releases the claim, and the next job must wait an entire negotiation cycle to start. When this submit command is defined with a non-negative integer, when the job exits, the <i>condor_schedd</i> tries as usual to reuse the claim. If it cannot, instead of releasing the claim, the <i>condor_schedd</i> keeps the claim until either the number of seconds given as a parameter, or a new job which matches that claim arrives, whichever comes first. The <i>condor_startd</i> in question will remain in the Claimed/Idle state, and the original job will be &quot;charged&quot; (in terms of priority) for the time in this state.</p> </dd> 
<dt><b>leave_in_queueleave_in_queue = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>When the ClassAd Expression evaluates to <b>True</b>, the job does not leave the queue upon completion. This allows the user of a remotely spooled job to retrieve output files in cases where HTCondor would have removed them as part of the cleanup associated with completion. The job will only leave the queue when the expression evaluates to <b>False</b>. <b>leave_in_queue</b> normally defaults to <b>False</b>. When a job is submitted with spooled data files, <b>leave_in_queue</b> defaults to an expression that keeps the job in the queue until it is removed (e.g. with condor_rm), the spooled data files are retrieved, or the job has been in Completed state for 10 days.</dd> 
<dt><b>next_job_start_delaynext_job_start_delay = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>This expression specifies the number of seconds to delay after starting up this job before the next job is started. The maximum allowed delay is specified by the HTCondor configuration variable MAX_NEXT_JOB_START_DELAY &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_NEXT_JOB_START_DELAY&quot;&gt;, which defaults to 10 minutes. This command does not apply to <b>scheduler</b> or <b>local</b> universe jobs. <p>This command has been historically used to implement a form of job start throttling from the job submitter's perspective. It was effective for the case of multiple job submission where the transfer of extremely large input data sets to the execute machine caused machine performance to suffer. This command is no longer useful, as throttling should be accomplished through configuration of the <i>condor_schedd</i> daemon.</p> </dd> 
<dt><b>on_exit_holdon_exit_hold = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>The ClassAd expression is checked when the job exits, and if <b>True</b>, places the job into the Hold state. If <b>False</b> (the default value when not defined), then nothing happens and the <b>on_exit_remove</b> expression is checked to determine if that needs to be applied. <p>For example: Suppose a job is known to run for a minimum of an hour. If the job exits after less than an hour, the job should be placed on hold and an e-mail notification sent, instead of being allowed to leave the queue.</p> </dd>
</dl> 
<pre>on_exit_hold = (time() - JobStartDate) &lt; (60 * $(MINUTE))
</pre>
<p>This expression places the job on hold if it exits for any reason before running for an hour. An e-mail will be sent to the user explaining that the job was placed on hold because this expression became <b>True</b>.</p>
<p><b>periodic_*</b> expressions take precedence over <b>on_exit_*</b> expressions, and <b>*_hold</b> expressions take precedence over a <b>*_remove</b> expressions.</p>
<p>Only job ClassAd attributes will be defined for use by this ClassAd expression. This expression is available for the vanilla, java, parallel, grid, local and scheduler universes.</p>
<dl> 
<dt><b>on_exit_hold_reasonon_exit_hold_reason = &lt;ClassAd String Expression&gt;</b></dt> 
<dd>When the job is placed on hold due to the <b>on_exit_hold</b> expression becoming <b>True</b>, this expression is evaluated to set the value of HoldReason &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReason&quot;&gt; in the job ClassAd. If this expression is <b>UNDEFINED</b> or produces an empty or invalid string, a default description is used.</dd> 
<dt><b>on_exit_hold_subcodeon_exit_hold_subcode = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>When the job is placed on hold due to the <b>on_exit_hold</b> expression becoming <b>True</b>, this expression is evaluated to set the value of HoldReasonSubCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonSubCode&quot;&gt; in the job ClassAd. The default subcode is 0. The HoldReasonCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonCode&quot;&gt; will be set to 3, which indicates that the job went on hold due to a job policy expression.</dd> 
<dt><b>on_exit_removeon_exit_remove = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>The ClassAd expression is checked when the job exits, and if <b>True</b> (the default value when undefined), then it allows the job to leave the queue normally. If <b>False</b>, then the job is placed back into the Idle state. If the user job runs under the vanilla universe, then the job restarts from the beginning. <p>For example, suppose a job occasionally segfaults, but chances are that the job will finish successfully if the job is run again with the same data. The <b>on_exit_remove</b> expression can cause the job to run again with the following command. Assume that the signal identifier for the segmentation fault is 11 on the platform where the job will be running.</p> </dd>
</dl> 
<pre>on_exit_remove = (ExitBySignal == False) || (ExitSignal != 11)
</pre>
<p>This expression lets the job leave the queue if the job was not killed by a signal or if it was killed by a signal other than 11, representing segmentation fault in this example. So, if the exited due to signal 11, it will stay in the job queue. In any other case of the job exiting, the job will leave the queue as it normally would have done.</p>
<p>As another example, if the job should only leave the queue if it exited on its own with status 0, this <b>on_exit_remove</b> expression works well:</p> 
<pre>on_exit_remove = (ExitBySignal == False) &amp;&amp; (ExitCode == 0)
</pre>
<p>If the job was killed by a signal or exited with a non-zero exit status, HTCondor would leave the job in the queue to run again.</p>
<p><b>periodic_*</b> expressions take precedence over <b>on_exit_*</b> expressions, and <b>*_hold</b> expressions take precedence over a <b>*_remove</b> expressions.</p>
<p>Only job ClassAd attributes will be defined for use by this ClassAd expression.</p>
<dl> 
<dt><b>periodic_holdperiodic_hold = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>This expression is checked periodically when the job is not in the Held state. If it becomes <b>True</b>, the job will be placed on hold. If unspecified, the default value is <b>False</b>. <p><b>periodic_*</b> expressions take precedence over <b>on_exit_*</b> expressions, and <b>*_hold</b> expressions take precedence over a <b>*_remove</b> expressions.</p> <p>Only job ClassAd attributes will be defined for use by this ClassAd expression. Note that, by default, this expression is only checked once every 60 seconds. The period of these evaluations can be adjusted by setting the PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_INTERVAL&quot;&gt;, MAX_PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_PERIODIC_EXPR_INTERVAL&quot;&gt;, and PERIODIC_EXPR_TIMESLICE &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_TIMESLICE&quot;&gt; configuration macros.</p> </dd> 
<dt><b>periodic_hold_reasonperiodic_hold_reason = &lt;ClassAd String Expression&gt;</b></dt> 
<dd>When the job is placed on hold due to the <b>periodic_hold</b> expression becoming <b>True</b>, this expression is evaluated to set the value of HoldReason &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReason&quot;&gt; in the job ClassAd. If this expression is <b>UNDEFINED</b> or produces an empty or invalid string, a default description is used.</dd> 
<dt><b>periodic_hold_subcodeperiodic_hold_subcode = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>When the job is placed on hold due to the <b>periodic_hold</b> expression becoming true, this expression is evaluated to set the value of HoldReasonSubCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonSubCode&quot;&gt; in the job ClassAd. The default subcode is 0. The HoldReasonCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonCode&quot;&gt; will be set to 3, which indicates that the job went on hold due to a job policy expression.</dd> 
<dt><b>periodic_releaseperiodic_release = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>This expression is checked periodically when the job is in the Held state. If the expression becomes <b>True</b>, the job will be released. If the job was held via <i>condor_hold</i> (i.e. HoldReasonCode &lt;href=&quot;../classad-attributes/job-classad-attributes.html#HoldReasonCode&quot;&gt; is <b>1</b>), then this expression is ignored. <p>Only job ClassAd attributes will be defined for use by this ClassAd expression. Note that, by default, this expression is only checked once every 60 seconds. The period of these evaluations can be adjusted by setting the PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_INTERVAL&quot;&gt;, MAX_PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_PERIODIC_EXPR_INTERVAL&quot;&gt;, and PERIODIC_EXPR_TIMESLICE &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_TIMESLICE&quot;&gt; configuration macros.</p> </dd> 
<dt><b>periodic_removeperiodic_remove = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>This expression is checked periodically. If it becomes <b>True</b>, the job is removed from the queue. If unspecified, the default value is <b>False</b>. <p>See the Examples section of this manual page for an example of a <b>periodic_remove</b> expression.</p> <p><b>periodic_*</b> expressions take precedence over <b>on_exit_*</b> expressions, and <b>*_hold</b> expressions take precedence over a <b>*_remove</b> expressions. So, the <b>periodic_remove</b> expression takes precedent over the <b>on_exit_remove</b> expression, if the two describe conflicting actions.</p> <p>Only job ClassAd attributes will be defined for use by this ClassAd expression. Note that, by default, this expression is only checked once every 60 seconds. The period of these evaluations can be adjusted by setting the PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_INTERVAL&quot;&gt;, MAX_PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_PERIODIC_EXPR_INTERVAL&quot;&gt;, and PERIODIC_EXPR_TIMESLICE &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_TIMESLICE&quot;&gt; configuration macros.</p> </dd> 
<dt><b>periodic_vacateperiodic_vacate = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>This expression is checked periodically for running jobs. If it becomes <b>True</b>, job is evicted from the machine it is running on, and return to the queue, in an Idle state. If unspecified, the default value is <b>False</b>. <p>Only job ClassAd attributes will be defined for use by this ClassAd expression. Note that, by default, this expression is only checked once every 60 seconds. The period of these evaluations can be adjusted by setting the PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_INTERVAL&quot;&gt;, MAX_PERIODIC_EXPR_INTERVAL &lt;href=&quot;../admin-manual/configuration/schedd.html#MAX_PERIODIC_EXPR_INTERVAL&quot;&gt;, and PERIODIC_EXPR_TIMESLICE &lt;href=&quot;../admin-manual/configuration/schedd.html#PERIODIC_EXPR_TIMESLICE&quot;&gt; configuration macros.</p> </dd>
</dl>
<p>COMMANDS FOR THE GRID</p> <dl> 
<dt><b>arc_applicationarc_application = &lt;XML-string&gt;</b></dt> 
<dd>For grid universe jobs of type <b>arc</b>, provides additional XML attributes under the <b>&lt;Application&gt;</b> section of the ARC ADL job description which are not covered by regular submit description file parameters.</dd> 
<dt><b>arc_data_stagingarc_data_staging = &lt;XML-string&gt;</b></dt> 
<dd>For grid universe jobs of type <b>arc</b>, provides additional XML attributes under the <b>&lt;DataStaging&gt;</b> section of the ARC ADL job description which are not covered by regular submit description file parameters.</dd> 
<dt><b>arc_resourcesarc_resources = &lt;XML-string&gt;</b></dt> 
<dd>For grid universe jobs of type <b>arc</b>, provides additional XML attributes under the <b>&lt;Resources&gt;</b> section of the ARC ADL job description which are not covered by regular submit description file parameters.</dd> 
<dt><b>arc_rtearc_rte = &lt; rte1 option,rte2 &gt;</b></dt> 
<dd>For grid universe jobs of type <b>arc</b>, provides a list of Runtime Environment names that the job requires on the ARC system. The list is comma-delimited. If a Runtime Environment name supports options, those can be provided after the name, separated by spaces. Runtime Environment names are defined by the ARC server.</dd> 
<dt><b>azure_admin_keyazure_admin_key = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>azure</b> jobs, specifies the path and file name of a file that contains an SSH public key. This key can be used to log into the administrator account of the instance via SSH.</dd> 
<dt><b>azure_admin_usernameazure_admin_username = &lt;account name&gt;</b></dt> 
<dd>For grid type <b>azure</b> jobs, specifies the name of an administrator account to be created in the instance. This account can be logged into via SSH.</dd> 
<dt><b>azure_auth_fileazure_auth_file = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>azure</b> jobs, specifies a path and file name of the authorization file that grants permission for HTCondor to use the Azure account. If it's not defined, then HTCondor will attempt to use the default credentials of the Azure CLI tools.</dd> 
<dt><b>azure_imageazure_image = &lt;image id&gt;</b></dt> 
<dd>For grid type <b>azure</b> jobs, identifies the disk image to be used for the boot disk of the instance. This image must already be registered within Azure.</dd> 
<dt><b>azure_locationazure_location = &lt;image id&gt;</b></dt> 
<dd>For grid type <b>azure</b> jobs, identifies the location within Azure where the instance should be run. As an example, one current location is <b>centralus</b>.</dd> 
<dt><b>azure_sizeazure_size = &lt;machine type&gt;</b></dt> 
<dd>For grid type <b>azure</b> jobs, the hardware configuration that the virtual machine instance is to run on.</dd> 
<dt><b>batch_extra_submit_argsbatch_extra_submit_args = &lt;command-line arguments&gt;</b></dt> 
<dd>Used for <b>batch</b> grid universe jobs. Specifies additional command-line arguments to be given to the target batch system's job submission command.</dd> 
<dt><b>batch_projectbatch_project = &lt;projectname&gt;</b></dt> 
<dd>Used for <b>batch</b> grid universe jobs. Specifies the name of the PBS/LSF/SGE/SLURM project, account, or allocation that should be charged for the resources used by the job.</dd> 
<dt><b>batch_queuebatch_queue = &lt;queuename&gt;</b></dt> 
<dd>Used for <b>batch</b> grid universe jobs. Specifies the name of the PBS/LSF/SGE/SLURM job queue into which the job should be submitted. If not specified, the default queue is used. For a multi-cluster SLURM configuration, which cluster to use can be specified by supplying the name after an <b>@</b> symbol. For example, to submit a job to the <b>debug</b> queue on cluster <b>foo</b>, you would use the value <b>debug@foo</b>.</dd> 
<dt><b>batch_runtimebatch_runtime = &lt;seconds&gt;</b></dt> 
<dd>Used for <b>batch</b> grid universe jobs. Specifies a limit in seconds on the execution time of the job. This limit is enforced by the PBS/LSF/SGE/SLURM scheduler.</dd> 
<dt><b>cloud_label_namescloud_label_names = &lt;name0,name1,name...&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies the case of tag names that will be associated with the running instance. This is only necessary if a tag name case matters. By default the list will be automatically generated.</dd> 
<dt><b>cloud_label_&lt;name&gt;cloud_label_&lt;name&gt; = &lt;value&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies a label and value to be associated with the running instance. The label name will be lower-cased; use <b>cloud_label_names</b> to change the case.</dd> 
<dt><b>delegate_job_GSI_credentials_lifetimedelegate_job_GSI_credentials_lifetime = &lt;seconds&gt;</b></dt> 
<dd>Specifies the maximum number of seconds for which delegated proxies should be valid. The default behavior when this command is not specified is determined by the configuration variable DELEGATE_JOB_GSI_CREDENTIALS_LIFETIME &lt;href=&quot;../admin-manual/configuration/security.html#DELEGATE_JOB_GSI_CREDENTIALS_LIFETIME&quot;&gt;, which defaults to one day. A value of 0 indicates that the delegated proxy should be valid for as long as allowed by the credential used to create the proxy. This setting currently only applies to proxies delegated for non-grid jobs and for HTCondor-C jobs. This variable has no effect if the configuration variable DELEGATE_JOB_GSI_CREDENTIALS &lt;href=&quot;../admin-manual/configuration/security.html#DELEGATE_JOB_GSI_CREDENTIALS&quot;&gt; is <b>False</b>, because in that case the job proxy is copied rather than delegated.</dd> 
<dt><b>ec2_access_key_idec2_access_key_id = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, identifies the file containing the access key.</dd> 
<dt><b>ec2_ami_idec2_ami_id = &lt;EC2 xMI ID&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, identifies the machine image. Services compatible with the EC2 Query API may refer to these with abbreviations other than <b>AMI</b>, for example <b>EMI</b> is valid for Eucalyptus.</dd> 
<dt><b>ec2_availability_zoneec2_availability_zone = &lt;zone name&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the Availability Zone that the instance should be run in. This command is optional, unless <b>ec2_ebs_volumes</b> is set. As an example, one current zone is <b>us-east-1b</b>.</dd> 
<dt><b>ec2_block_device_mappingec2_block_device_mapping = &lt;block-device&gt;:&lt;kernel-device&gt;,&lt;block-device&gt;:&lt;kernel-device&gt;, ...</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the block device to kernel device mapping. This command is optional.</dd> 
<dt><b>ec2_ebs_volumesec2_ebs_volumes = &lt;ebs name&gt;:&lt;device name&gt;,&lt;ebs name&gt;:&lt;device name&gt;,...</b></dt> 
<dd>For grid type <b>ec2</b> jobs, optionally specifies a list of Elastic Block Store (EBS) volumes to be made available to the instance and the device names they should have in the instance.</dd> 
<dt><b>ec2_elastic_ipec2_elastic_ip = &lt;elastic IP address&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, and optional specification of an Elastic IP address that should be assigned to this instance.</dd> 
<dt><b>ec2_iam_profile_arnec2_iam_profile_arn = &lt;IAM profile ARN&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, an Amazon Resource Name (ARN) identifying which Identity and Access Management (IAM) (instance) profile to associate with the instance.</dd> 
<dt><b>ec2_iam_profile_nameec2_iam_profile_name = &lt;IAM profile name&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, a name identifying which Identity and Access Management (IAM) (instance) profile to associate with the instance.</dd> 
<dt><b>ec2_instance_typeec2_instance_type = &lt;instance type&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, identifies the instance type. Different services may offer different instance types, so no default value is set.</dd> 
<dt><b>ec2_keypairec2_keypair = &lt;ssh key-pair name&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the name of an SSH key-pair that is already registered with the EC2 service. The associated private key can be used to <i>ssh</i> into the virtual machine once it is running.</dd> 
<dt><b>ec2_keypair_fileec2_keypair_file = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the complete path and file name of a file into which HTCondor will write an SSH key for use with ec2 jobs. The key can be used to <i>ssh</i> into the virtual machine once it is running. If <b>ec2_keypair</b> is specified for a job, <b>ec2_keypair_file</b> is ignored.</dd> 
<dt><b>ec2_parameter_namesec2_parameter_names = ParameterName1, ParameterName2, ...</b></dt> 
<dd>For grid type <b>ec2</b> jobs, a space or comma separated list of the names of additional parameters to pass when instantiating an instance.</dd> 
<dt><b>ec2_parameter_&lt;name&gt;ec2_parameter_&lt;name&gt; = &lt;value&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the value for the correspondingly named (instance instantiation) parameter. <b>&lt;name&gt;</b> is the parameter name specified in the submit command <b>ec2_parameter_names</b>, but with any periods replaced by underscores.</dd> 
<dt><b>ec2_secret_access_keyec2_secret_access_key = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the path and file name containing the secret access key.</dd> 
<dt><b>ec2_security_groupsec2_security_groups = group1, group2, ...</b></dt> 
<dd>For grid type <b>ec2</b> jobs, defines the list of EC2 security groups which should be associated with the job.</dd> 
<dt><b>ec2_security_idsec2_security_ids = id1, id2, ...</b></dt> 
<dd>For grid type <b>ec2</b> jobs, defines the list of EC2 security group IDs which should be associated with the job.</dd> 
<dt><b>ec2_spot_priceec2_spot_price = &lt;bid&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the spot instance bid, which is the most that the job submitter is willing to pay per hour to run this job.</dd> 
<dt><b>ec2_tag_namesec2_tag_names = &lt;name0,name1,name...&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies the case of tag names that will be associated with the running instance. This is only necessary if a tag name case matters. By default the list will be automatically generated.</dd> 
<dt><b>ec2_tag_&lt;name&gt;ec2_tag_&lt;name&gt; = &lt;value&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies a tag to be associated with the running instance. The tag name will be lower-cased; use <b>ec2_tag_names</b> to change the case.</dd> 
<dt><b>WantNameTagWantNameTag = &lt;True | False&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, a job may request that its 'name' tag be (not) set by HTCondor. If the job does not otherwise specify any tags, not setting its name tag will eliminate a call by the EC2 GAHP, improving performance.</dd> 
<dt><b>ec2_user_dataec2_user_data = &lt;data&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, provides a block of data that can be accessed by the virtual machine. If both <b>ec2_user_data</b> and <b>ec2_user_data_file</b> are specified for a job, the two blocks of data are concatenated, with the data from this <b>ec2_user_data</b> submit command occurring first.</dd> 
<dt><b>ec2_user_data_fileec2_user_data_file = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, specifies a path and file name whose contents can be accessed by the virtual machine. If both <b>ec2_user_data</b> and <b>ec2_user_data_file</b> are specified for a job, the two blocks of data are concatenated, with the data from that <b>ec2_user_data</b> submit command occurring first.</dd> 
<dt><b>ec2_vpc_ipec2_vpc_ip = &lt;a.b.c.d&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, that are part of a Virtual Private Cloud (VPC), an optional specification of the IP address that this instance should have within the VPC.</dd> 
<dt><b>ec2_vpc_subnetec2_vpc_subnet = &lt;subnet specification string&gt;</b></dt> 
<dd>For grid type <b>ec2</b> jobs, an optional specification of the Virtual Private Cloud (VPC) that this instance should be a part of.</dd> 
<dt><b>gce_accountgce_account = &lt;account name&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies the Google cloud services account to use. If this submit command isn't specified, then a random account from the authorization file given by <b>gce_auth_file</b> will be used.</dd> 
<dt><b>gce_auth_filegce_auth_file = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies a path and file name of the authorization file that grants permission for HTCondor to use the Google account. If this command is not specified, then the default file of the Google command-line tools will be used.</dd> 
<dt><b>gce_imagegce_image = &lt;image id&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, the identifier of the virtual machine image representing the HTCondor job to be run. This virtual machine image must already be register with GCE and reside in Google's Cloud Storage service.</dd> 
<dt><b>gce_json_filegce_json_file = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies the path and file name of a file that contains JSON elements that should be added to the instance description submitted to the GCE service.</dd> 
<dt><b>gce_machine_typegce_machine_type = &lt;machine type&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, the long form of the URL that describes the machine configuration that the virtual machine instance is to run on.</dd> 
<dt><b>gce_metadatagce_metadata = &lt;name=value,...,name=value&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, a comma separated list of name and value pairs that define metadata for a virtual machine instance that is an HTCondor job.</dd> 
<dt><b>gce_metadata_filegce_metadata_file = &lt;pathname&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies a path and file name of the file that contains metadata for a virtual machine instance that is an HTCondor job. Within the file, each name and value pair is on its own line; so, the pairs are separated by the newline character.</dd> 
<dt><b>gce_preemptiblegce_preemptible = &lt;True | False&gt;</b></dt> 
<dd>For grid type <b>gce</b> jobs, specifies whether the virtual machine instance should be preemptible. The default is for the instance to not be preemptible.</dd> 
<dt><b>grid_resourcegrid_resource = &lt;grid-type-string&gt; &lt;grid-specific-parameter-list&gt;</b></dt> 
<dd>For each <b>grid-type-string</b> value, there are further type-specific values that must specified. This submit description file command allows each to be given in a space-separated list. Allowable <b>grid-type-string</b> values are <b>arc</b>, <b>azure</b>, <b>batch</b>, <b>condor</b>, <b>ec2</b>, and <b>gce</b>. The HTCondor manual chapter on Grid Computing details the variety of grid types. <p>For a <b>grid-type-string</b> of <b>batch</b>, the single parameter is the name of the local batch system, and will be one of <b>pbs</b>, <b>lsf</b>, <b>slurm</b>, or <b>sge</b>.</p> <p>For a <b>grid-type-string</b> of <b>condor</b>, the first parameter is the name of the remote <i>condor_schedd</i> daemon. The second parameter is the name of the pool to which the remote <i>condor_schedd</i> daemon belongs.</p> <p>For a <b>grid-type-string</b> of <b>ec2</b>, one additional parameter specifies the EC2 URL.</p> <p>For a <b>grid-type-string</b> of <b>arc</b>, the single parameter is the name of the ARC resource to be used.</p> </dd> 
<dt><b>transfer_errortransfer_error = &lt;True | False&gt;</b></dt> 
<dd>For jobs submitted to the grid universe only. If <b>True</b>, then the error output (from <b>stderr</b>) from the job is transferred from the remote machine back to the access point. The name of the file after transfer is given by the <b>error</b> command. If <b>False</b>, no transfer takes place (from the remote machine to access point), and the name of the file is given by the <b>error</b> command. The default value is <b>True</b>.</dd> 
<dt><b>transfer_inputtransfer_input = &lt;True | False&gt;</b></dt> 
<dd>For jobs submitted to the grid universe only. If <b>True</b>, then the job input (<b>stdin</b>) is transferred from the machine where the job was submitted to the remote machine. The name of the file that is transferred is given by the <b>input</b> command. If <b>False</b>, then the job's input is taken from a pre-staged file on the remote machine, and the name of the file is given by the <b>input</b> command. The default value is <b>True</b>. <p>For transferring files other than <b>stdin</b>, see <b>transfer_input_files</b>.</p> </dd> 
<dt><b>transfer_outputtransfer_output = &lt;True | False&gt;</b></dt> 
<dd>For jobs submitted to the grid universe only. If <b>True</b>, then the output (from <b>stdout</b>) from the job is transferred from the remote machine back to the access point. The name of the file after transfer is given by the <b>output</b> command. If <b>False</b>, no transfer takes place (from the remote machine to access point), and the name of the file is given by the <b>output</b> command. The default value is <b>True</b>. <p>For transferring files other than <b>stdout</b>, see <b>transfer_output_files</b>,</p> </dd> 
<dt><b>use_x509userproxyuse_x509userproxy = &lt;True | False&gt;</b></dt> 
<dd>Set this command to <b>True</b> to indicate that the job requires an X.509 user proxy. If <b>x509userproxy</b> is set, then that file is used for the proxy. Otherwise, the proxy is looked for in the standard locations. If <b>x509userproxy</b> is set or if the job is a grid universe job of grid type <b>arc</b>, then the value of <b>use_x509userproxy</b> is forced to <b>True</b>. Defaults to <b>False</b>.</dd> 
<dt><b>x509userproxyx509userproxy = &lt;full-pathname&gt;</b></dt> 
<dd>Used to override the default path name for X.509 user certificates. The default location for X.509 proxies is the <b>/tmp</b> directory, which is generally a local file system. Setting this value would allow HTCondor to access the proxy in a shared file system (for example, AFS). HTCondor will use the proxy specified in the submit description file first. If nothing is specified in the submit description file, it will use the environment variable X509_USER_PROXY. If that variable is not present, it will search in the default location. Note that proxies are only valid for a limited time. Condor_submit will not submit a job with an expired proxy, it will return an error. Also, if the configuration parameter CRED_MIN_TIME_LEFT is set to some number of seconds, and if the proxy will expire before that many seconds, condor_submit will also refuse to submit the job. That is, if CRED_MIN_TIME_LEFT is set to 60, condor_submit will refuse to submit a job whose proxy will expire 60 seconds from the time of submission. <p><b>x509userproxy</b> is relevant when the <b>universe</b> is <b>vanilla</b>, or when the <b>universe</b> is <b>grid</b> and the type of grid system is one of <b>condor</b>, or <b>arc</b>. Defining a value causes the proxy to be delegated to the execute machine. Further, VOMS attributes defined in the proxy will appear in the job ClassAd.</p> </dd> 
<dt><b>use_scitokensuse_scitokens = &lt;True | False | Auto&gt;</b></dt> 
<dd>Set this command to <b>True</b> to indicate that the job requires a scitoken. If <b>scitokens_file</b> is set, then that file is used for the scitoken filename. Otherwise, the scitoken filename is looked for in the <b>BEARER_TOKEN_FILE</b> environment variable. If <b>scitokens_file</b> is set then the value of <b>use_scitokens</b> defaults to <b>True</b>. If the filename is not defined in on one of these two places, then <i>condor_submit</i> will fail with an error message. Set this command to <b>Auto</b> to indicate that the job will use a scitoken if <b>scitokens_file</b> or the <b>BEARER_TOKEN_FILE</b> environment variable is set, but it will not be an error if no file is specified. <p>This command is only useful for <b>grid</b> universe jobs. The scitoken will be used by the <i>condor_gridmanager</i> to authenticate to the remote CE; It has no effect on how any submit method authenticates to the <i>condor_schedd</i> to submit the initial grid universe job.</p> </dd> 
<dt><b>scitokens_filescitokens_file = &lt;full-pathname&gt;</b></dt> 
<dd>Used to set the path to the file containing the scitoken that the job needs, or to override the path to the scitoken contained in the <b>BEARER_TOKEN_FILE</b> environment variable. <p><b>scitokens_file</b> is relevant when the <b>universe</b> <b>grid</b> and the type of grid system is one of <b>condor</b>, or <b>arc</b>. Defining a value causes authentication to the remote system to be made using the given scitoken. Unlike <b>x509userproxy</b>, no attributes from the scitoken other than the filename will be copied into the job. Note that neither this nor <b>use_scitokens</b> will have any effect on how any job submission method authenticates to the <i>condor_schedd</i> to place the grid universe job initially.</p> </dd>
</dl>
<p>COMMANDS FOR PARALLEL, JAVA, and SCHEDULER UNIVERSES</p> <dl> 
<dt><b>hold_kill_sighold_kill_sig = &lt;signal-number&gt;</b></dt> 
<dd>For the scheduler universe only, <b>signal-number</b> is the signal delivered to the job when the job is put on hold with <i>condor_hold</i>. <b>signal-number</b> may be either the platform-specific name or value of the signal. If this command is not present, the value of <b>kill_sig</b> is used.</dd> 
<dt><b>jar_filesjar_files = &lt;file_list&gt;</b></dt> 
<dd>Specifies a list of additional JAR files to include when using the Java universe. JAR files will be transferred along with the executable and automatically added to the classpath.</dd> 
<dt><b>java_vm_argsjava_vm_args = &lt;argument_list&gt;</b></dt> 
<dd>Specifies a list of additional arguments to the Java VM itself, When HTCondor runs the Java program, these are the arguments that go before the class name. This can be used to set VM-specific arguments like stack size, garbage-collector arguments and initial property values.</dd> 
<dt><b>machine_countmachine_count = &lt;max&gt;</b></dt> 
<dd>For the parallel universe, a single value (<i>max</i>) is required. It is neither a maximum or minimum, but the number of machines to be dedicated toward running the job.</dd> 
<dt><b>remove_kill_sigremove_kill_sig = &lt;signal-number&gt;</b></dt> 
<dd>For the scheduler universe only, <b>signal-number</b> is the signal delivered to the job when the job is removed with <i>condor_rm</i>. <b>signal-number</b> may be either the platform-specific name or value of the signal. This example shows it both ways for a Linux signal:</dd>
</dl> 
<pre>remove_kill_sig = SIGUSR1
remove_kill_sig = 10
</pre>
<p>If this command is not present, the value of <b>kill_sig</b> is used.</p>
<p>COMMANDS FOR THE VM UNIVERSE</p> <dl> 
<dt><b>vm_diskvm_disk = file1:device1:permission1, file2:device2:permission2:format2, ...</b></dt> 
<dd>A list of comma separated disk files. Each disk file is specified by 4 colon separated fields. The first field is the path and file name of the disk file. The second field specifies the device. The third field specifies permissions, and the optional fourth field specifies the image format. If a disk file will be transferred by HTCondor, then the first field should just be the simple file name (no path information). <p>An example that specifies two disk files:</p> </dd>
</dl> 
<pre>vm_disk = /myxen/diskfile.img:sda1:w,/myxen/swap.img:sda2:w
</pre>
<dl> 
<dt><b>vm_checkpointvm_checkpoint = &lt;True | False&gt;</b></dt> 
<dd>A boolean value specifying whether or not to take checkpoints. If not specified, the default value is <b>False</b>. In the current implementation, setting both <b>vm_checkpoint</b> and <b>vm_networking</b> to <b>True</b> does not yet work in all cases. Networking cannot be used if a vm universe job uses a checkpoint in order to continue execution after migration to another machine.</dd> 
<dt><b>vm_macaddrvm_macaddr = &lt;MACAddr&gt;</b></dt> 
<dd>Defines that MAC address that the virtual machine's network interface should have, in the standard format of six groups of two hexadecimal digits separated by colons.</dd> 
<dt><b>vm_memoryvm_memory = &lt;MBytes-of-memory&gt;</b></dt> 
<dd>The amount of memory in MBytes that a vm universe job requires.</dd> 
<dt><b>vm_networkingvm_networking = &lt;True | False&gt;</b></dt> 
<dd>Specifies whether to use networking or not. In the current implementation, setting both <b>vm_checkpoint</b> and <b>vm_networking</b> to <b>True</b> does not yet work in all cases. Networking cannot be used if a vm universe job uses a checkpoint in order to continue execution after migration to another machine.</dd> 
<dt><b>vm_networking_typevm_networking_type = &lt;nat | bridge | user &gt;</b></dt> 
<dd>When <b>vm_networking</b> is <b>True</b>, this definition augments the job's requirements to match only machines with the specified networking. If not specified, then any available networking type matches.</dd> 
<dt><b>vm_no_output_vmvm_no_output_vm = &lt;True | False&gt;</b></dt> 
<dd>When <b>True</b>, prevents HTCondor from transferring output files back to the machine from which the vm universe job was submitted. If not specified, the default value is <b>False</b>.</dd> 
<dt><b>vm_typevm_type = &lt;xen | kvm&gt;</b></dt> 
<dd>Specifies the underlying virtual machine software that this job expects.</dd> 
<dt><b>xen_initrdxen_initrd = &lt;image-file&gt;</b></dt> 
<dd>When <b>xen_kernel</b> gives a file name for the kernel image to use, this optional command may specify a path to a ramdisk (<b>initrd</b>) image file. If the image file will be transferred by HTCondor, then the value should just be the simple file name (no path information).</dd> 
<dt><b>xen_kernelxen_kernel = &lt;included | path-to-kernel&gt;</b></dt> 
<dd>A value of <b>included</b> specifies that the kernel is included in the disk file. If not one of these values, then the value is a path and file name of the kernel to be used. If a kernel file will be transferred by HTCondor, then the value should just be the simple file name (no path information).</dd> 
<dt><b>xen_kernel_paramsxen_kernel_params = &lt;string&gt;</b></dt> 
<dd>A string that is appended to the Xen kernel command line.</dd> 
<dt><b>xen_rootxen_root = &lt;string&gt;</b></dt> 
<dd>A string that is appended to the Xen kernel command line to specify the root device. This string is required when <b>xen_kernel</b> gives a path to a kernel. Omission for this required case results in an error message during submission.</dd>
</dl>
<p>COMMANDS FOR THE DOCKER UNIVERSE</p> <dl> 
<dt><b>docker_imagedocker_image = &lt; image-name &gt;</b></dt> 
<dd>Defines the name of the Docker image that is the basis for the docker container.</dd> 
<dt><b>docker_network_typedocker_network_type = &lt; host | none | custom_admin_defined_value&gt;</b></dt> 
<dd>If docker_network_type is set to the string host, then the job is run using the host's network. If docker_network_type is set to the string none, then the job is run with no network. If this is not set, each job gets a private network interface. Some administrators may define site specific docker networks on a given execution point. When this is the case, additional values may be valid here.</dd> 
<dt><b>docker_pull_policydocker_pull_policy = &lt; always &gt;</b></dt> 
<dd>if docker_pull_policy is set to <i>always</i>, when a docker universe job starts on a execution point, the option &quot;--pull always&quot; will be passed to the docker run command. This only impacts EPs which already have a locally cached version of the image. With this option, docker will always check with the repo to see if the cached version is out of date. This requires more network connectivity, and may cause docker hub to throttle future pull requests. It is generally recommended to never mutate docker image tag name, and avoid needing this option.</dd> 
<dt><b>container_service_namescontainer_service_names = &lt;service-name&gt;[, &lt;service-name&gt;]*</b></dt> 
<dd>A string- or comma- separated list of <i>service name</i>s. Each <i>service-name</i> must have a corresponding <b>&lt;service-name&gt;_container_port</b> command specifying a port number (an integer from 0 to 65535). HTCondor will ask Docker to forward from a host port to the specified port inside the container. When Docker has done so, HTCondor will add an attribute to the job ad for each service, <b>&lt;service-name&gt;HostPort</b>, which contains the port number on the host forwarding to the corresponding service.</dd> 
<dt><b>&lt;service-name&gt;_container_port&lt;service-name&gt;_container_port = port_number</b></dt> 
<dd>See above.</dd> 
<dt><b>&lt;service-name&gt;_HostPort&lt;service-name&gt;_HostPort = port_number</b></dt> 
<dd>See above.</dd> 
<dt><b>docker_override_entrypointdocker_override_entrypoint = &lt;True | False&gt;</b></dt> 
<dd>If docker_override_entrypoint is set to True and <b>executable</b> is not empty, the image entrypoint is replaced with the executable. The default value (False) follows the same logic as the docker engine uses with images (see docker run &lt;https://docs.docker.com/engine/reference/run/#default-command-and-options&gt;):</dd>
</dl> <ul> <li>Without entrypoint, executable runs as main PID</li> <li>With entrypoint, it is launched with the executable as first argument</li>
</ul>
<p>Any additional <b>arguments</b> will follow the executable.</p>
<p>COMMANDS FOR THE CONTAINER UNIVERSE</p> <dl> 
<dt><b>container_imagecontainer_image = &lt; image-name &gt;</b></dt> 
<dd>Defines the name of the container image. Can be a singularity .sif file, a singularity exploded directory, or a path to an image in a docker style repository. Images that are neither on shared filesystems nor transferred by the container service (<i>e.g.</i>, <b>docker://</b> URLs) are considered common files by default. If you need to disable this for some reason, see container_is_common &lt;href=&quot;../man-pages/htcondor-jdl.html#container_is_common&quot;&gt;.</dd> 
<dt><b>transfer_containertransfer_container = &lt; True | False &gt;</b></dt> 
<dd>A boolean value that defaults to True. When false, sif container images and expanded directories are assumed to be pre-staged on the EP, and HTCondor will not attempt to transfer them.</dd> 
<dt><b>container_target_dircontainer_target_dir = &lt; path-to-directory-inside-container &gt;</b></dt> 
<dd>Defines the working directory of the job inside the container. Will be mapped to the scratch directory on the execution point.</dd> 
<dt><b>mount_under_scratchmount_under_scratch = &lt; path-to-directory-inside-container &gt;</b></dt> 
<dd>Binds a new, empty writeable directory inside the container image the job will have permissions to write to.</dd> 
<dt><b>container_is_commoncontainer_is_common = &lt; True | False &gt;</b></dt> 
<dd>Defaults to <b>True</b>. If <b>False</b>, HTCondor will not treat the container image as a common file, requiring it to be transferred to each job individually.</dd>
</dl>
<p>ADVANCED COMMANDS</p> <dl> 
<dt><b>accounting_groupaccounting_group = &lt;accounting-group-name&gt;</b></dt> 
<dd>Causes jobs to negotiate under the given accounting group. This value is advertised in the job ClassAd as AcctGroup &lt;href=&quot;../classad-attributes/job-classad-attributes.html#AcctGroup&quot;&gt;. The HTCondor Administrator's manual contains more information about accounting groups.</dd> 
<dt><b>accounting_group_useraccounting_group_user = &lt;accounting-group-user-name&gt;</b></dt> 
<dd>Sets the name associated with this job to be used for resource usage accounting purposes, such as computation of fair-share priority and reporting via <b>condor_userprio</b>. If not set, defaults to the value of the job ClassAd attribute <b>User</b>. This value is advertised in the job ClassAd as AcctGroupUser &lt;href=&quot;../classad-attributes/job-classad-attributes.html#AcctGroupUser&quot;&gt;.</dd> 
<dt><b>concurrency_limitsconcurrency_limits = &lt;string-list&gt;</b></dt> 
<dd>A list of resources that this job needs. The resources are presumed to have concurrency limits placed upon them, thereby limiting the number of concurrent jobs in execution which need the named resource. Commas and space characters delimit the items in the list. Each item in the list is a string that identifies the limit, or it is a ClassAd expression that evaluates to a string, and it is evaluated in the context of machine ClassAd being considered as a match. Each item in the list also may specify a numerical value identifying the integer number of resources required for the job. The syntax follows the resource name by a colon character (:) and the numerical value. Details on concurrency limits are in the HTCondor Administrator's manual.</dd> 
<dt><b>concurrency_limits_exprconcurrency_limits_expr = &lt;ClassAd String Expression&gt;</b></dt> 
<dd>A ClassAd expression that represents the list of resources that this job needs after evaluation. The ClassAd expression may specify machine ClassAd attributes that are evaluated against a matched machine. After evaluation, the list sets <b>concurrency_limits</b>.</dd> 
<dt><b>coresizecoresize = &lt;size&gt;</b></dt> 
<dd>Should the user's program abort and produce a core file, <b>coresize</b> specifies the maximum size in bytes of the core file which the user wishes to keep. If <b>coresize</b> is not specified in the command file, this is set to 0 (meaning no core will be generated).</dd> 
<dt><b>cron_day_of_monthcron_day_of_month = &lt;Cron-evaluated Day&gt;</b></dt> 
<dd>The set of days of the month for which a deferral time applies. The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</dd> 
<dt><b>cron_day_of_weekcron_day_of_week = &lt;Cron-evaluated Day&gt;</b></dt> 
<dd>The set of days of the week for which a deferral time applies. The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</dd> 
<dt><b>cron_hourcron_hour = &lt;Cron-evaluated Hour&gt;</b></dt> 
<dd>The set of hours of the day for which a deferral time applies. The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</dd> 
<dt><b>cron_minutecron_minute = &lt;Cron-evaluated Minute&gt;</b></dt> 
<dd>The set of minutes within an hour for which a deferral time applies. The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</dd> 
<dt><b>cron_monthcron_month = &lt;Cron-evaluated Month&gt;</b></dt> 
<dd>The set of months within a year for which a deferral time applies. The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</dd> 
<dt><b>cron_prep_timecron_prep_time = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>Analogous to <b>deferral_prep_time</b>. The number of seconds prior to a job's deferral time that the job may be matched and sent to an execution machine.</dd> 
<dt><b>cron_windowcron_window = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>Analogous to the submit command <b>deferral_window</b>. It allows cron jobs that miss their deferral time to begin execution. <p>The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</p> </dd> 
<dt><b>dagman_logdagman_log = &lt;pathname&gt;</b></dt> 
<dd>DAGMan inserts this command to specify an event log that it watches to maintain the state of the DAG. If the <b>log</b> command is not specified in the submit file, DAGMan uses the <b>log</b> command to specify the event log.</dd> 
<dt><b>deferral_prep_timedeferral_prep_time = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>The number of seconds prior to a job's deferral time that the job may be matched and sent to an execution machine. <p>The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</p> </dd> 
<dt><b>deferral_timedeferral_time = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>Allows a job to specify the time at which its execution is to begin, instead of beginning execution as soon as it arrives at the execution machine. The deferral time is an expression that evaluates to a Unix Epoch timestamp (the number of seconds elapsed since 00:00:00 on January 1, 1970, Coordinated Universal Time). Deferral time is evaluated with respect to the execution machine. This option delays the start of execution, but not the matching and claiming of a machine for the job. If the job is not available and ready to begin execution at the deferral time, it has missed its deferral time. A job that misses its deferral time will be put on hold in the queue. <p>The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</p> <p>Due to implementation details, a deferral time may not be used for scheduler universe jobs.</p> </dd> 
<dt><b>deferral_windowdeferral_window = &lt;ClassAd Integer Expression&gt;</b></dt> 
<dd>The deferral window is used in conjunction with the <b>deferral_time</b> command to allow jobs that miss their deferral time to begin execution. <p>The HTCondor User's manual section on Time Scheduling for Job Execution has further details.</p> </dd> 
<dt><b>descriptiondescription = &lt;string&gt;</b></dt> 
<dd>A string that sets the value of the job ClassAd attribute JobDescription &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobDescription&quot;&gt;. When set, tools which display the executable such as <i>condor_q</i> will instead use this string.</dd> 
<dt><b>email_attributesemail_attributes = &lt;list-of-job-ad-attributes&gt;</b></dt> 
<dd>A comma-separated list of attributes from the job ClassAd. These attributes and their values will be included in the e-mail notification of job completion.</dd> 
<dt><b>image_sizeimage_size = &lt;size&gt;</b></dt> 
<dd>Advice to HTCondor specifying the maximum virtual image size to which the job will grow during its execution. HTCondor will then execute the job only on machines which have enough resources, (such as virtual memory), to support executing the job. If not specified, HTCondor will automatically make a (reasonably accurate) estimate about the job's size and adjust this estimate as the program runs. If specified and underestimated, the job may crash due to the inability to acquire more address space; for example, if malloc() fails. If the image size is overestimated, HTCondor may have difficulty finding machines which have the required resources. <i>size</i> is specified in KiB. For example, for an image size of 8 MiB, <i>size</i> should be 8000.</dd> 
<dt><b>initialdirinitialdir = &lt;directory-path&gt;</b></dt> 
<dd>Used to give jobs a directory with respect to file input and output. Also provides a directory (on the machine from which the job is submitted) for the job event log, when a full path is not specified. <p>For vanilla universe jobs where there is a shared file system, it is the current working directory on the machine where the job is executed.</p> <p>For vanilla or grid universe jobs where file transfer mechanisms are utilized (there is not a shared file system), it is the directory on the machine from which the job is submitted where the input files come from, and where the job's output files go to.</p> <p>For scheduler universe jobs, it is the directory on the machine from which the job is submitted where the job runs; the current working directory for file input and output with respect to relative path names.</p> <p>Note that the path to the executable is not relative to <b>initialdir</b> if it is a relative path, it is relative to the directory in which the <i>condor_submit</i> command is run.</p> </dd> 
<dt><b>job_ad_information_attrsjob_ad_information_attrs = &lt;attribute-list&gt;</b></dt> 
<dd>A comma-separated list of job ClassAd attribute names. The named attributes and their values are written to the job event log whenever any event is being written to the log. This implements the same thing as the configuration variable EVENT_LOG_INFORMATION_ATTRS &lt;href=&quot;../admin-manual/configuration/global.html#&lt;SUBSYS&gt;_LOG&quot;&gt;, but it applies to the job event log, instead of the system event log.</dd> 
<dt><b>job_lease_durationjob_lease_duration = &lt;number-of-seconds&gt;</b></dt> 
<dd>For vanilla, parallel, VM, and java universe jobs only, the duration in seconds of a job lease. The default value is 2,400, or forty minutes. If a job lease is not desired, the value can be explicitly set to 0 to disable the job lease semantics. The value can also be a ClassAd expression that evaluates to an integer. The HTCondor User's manual section on Special Environment Considerations has further details.</dd> 
<dt><b>job_machine_attrsjob_machine_attrs = &lt;attr1, attr2, ...&gt;</b></dt> 
<dd>A comma and/or space separated list of machine attribute names that should be recorded in the job ClassAd in addition to the ones specified by the <i>condor_schedd</i> daemon's system configuration variable SYSTEM_JOB_MACHINE_ATTRS &lt;href=&quot;../admin-manual/configuration/schedd.html#SYSTEM_JOB_MACHINE_ATTRS&quot;&gt;. When there are multiple run attempts, history of machine attributes from previous run attempts may be kept. The number of run attempts to store may be extended beyond the system-specified history length by using the submit file command</dd> 
<dt><b>job_machine_attrs_history_lengthjob_machine_attrs_history_length</b></dt> 
<dd>A machine attribute named <b>X</b> will be inserted into the job ClassAd as an attribute named <b>MachineAttrX0</b>. The previous value of this attribute will be named <b>MachineAttrX1</b>, the previous to that will be named <b>MachineAttrX2</b>, and so on, up to the specified history length. A history of length 1 means that only <b>MachineAttrX0</b> will be recorded. The value recorded in the job ClassAd is the evaluation of the machine attribute in the context of the job ClassAd when the <i>condor_schedd</i> daemon initiates the start up of the job. If the evaluation results in an <b>Undefined</b> or <b>Error</b> result, the value recorded in the job ad will be <b>Undefined</b> or <b>Error</b>, respectively.</dd>
</dl>
<dl> 
<dt><b>want_graceful_removalwant_graceful_removal = &lt;boolean expression&gt;</b></dt> 
<dd>If <b>true</b>, this job will be given a chance to shut down cleanly when removed. The job will be given as much time as the administrator of the execute resource allows, which may be none. The default is <b>false</b>. For details, see the configuration setting GRACEFULLY_REMOVE_JOBS &lt;href=&quot;../admin-manual/configuration/schedd.html#GRACEFULLY_REMOVE_JOBS&quot;&gt;.</dd> 
<dt><b>kill_sigkill_sig = &lt;signal-number&gt;</b></dt> 
<dd>When HTCondor needs to kick a job off of a machine, it will send the job the signal specified by <b>signal-number</b>, which needs to be an integer which represents a valid signal on the execution machine. The default value is SIGTERM, which is the standard way to terminate a program in Unix.</dd> 
<dt><b>kill_sig_timeoutkill_sig_timeout = &lt;seconds&gt;</b></dt> 
<dd>This submit command should no longer be used. <b>job_max_vacate_time</b> instead. If <b>job_max_vacate_time</b> is not defined, this defines the number of seconds that HTCondor should wait following the sending of the kill signal defined by <b>kill_sig</b> and forcibly killing the job. The actual amount of time between sending the signal and forcibly killing the job is the smallest of this value and the configuration variable KILLING_TIMEOUT &lt;href=&quot;../admin-manual/configuration/startd.html#KILLING_TIMEOUT&quot;&gt; <br/> , as defined on the execute machine.</dd> 
<dt><b>load_profileload_profile = &lt;True | False&gt;</b></dt> 
<dd>When <b>True</b>, loads the account profile of the dedicated run account for Windows jobs. May not be used with <b>run_as_owner</b>.</dd> 
<dt><b>log_xmllog_xml = &lt;True | False&gt;</b></dt> 
<dd>If <b>log_xml</b> is <b>True</b>, then the job event log file will be written in ClassAd XML. If not specified, XML is not used. Note that the file is an XML fragment; it is missing the file header and footer. Do not mix XML and non-XML within a single file. If multiple jobs write to a single job event log file, ensure that all of the jobs specify this option in the same way.</dd> 
<dt><b>match_list_lengthmatch_list_length = &lt;integer value&gt;</b></dt> 
<dd>Defaults to the value zero (0). When <b>match_list_length</b> is defined with an integer value greater than zero (0), attributes are inserted into the job ClassAd. The maximum number of attributes defined is given by the integer value. The job ClassAds introduced are given as</dd>
</dl> 
<pre>LastMatchName0 = &quot;most-recent-Name&quot;
LastMatchName1 = &quot;next-most-recent-Name&quot;
</pre>
<p>The value for each introduced ClassAd is given by the value of the <b>Name</b> attribute from the machine ClassAd of a previous execution (match). As a job is matched, the definitions for these attributes will roll, with LastMatchName1 becoming LastMatchName2, LastMatchName0 becoming LastMatchName1, and LastMatchName0 being set by the most recent value of the <b>Name</b> attribute.</p>
<p>An intended use of these job attributes is in the requirements expression. The requirements can allow a job to prefer a match with either the same or a different resource than a previous match.</p>
<dl> 
<dt><b>job_max_vacate_timejob_max_vacate_time = &lt;integer expression&gt;</b></dt> 
<dd>An integer-valued expression (in seconds) that may be used to adjust the time given to an evicted job for gracefully shutting down. If the job's setting is less than the machine's, the job's is used. If the job's setting is larger than the machine's, the result depends on whether the job has any excess retirement time. If the job has more retirement time left than the machine's max vacate time setting, then retirement time will be converted into vacating time, up to the amount requested by the job. <p>Setting this expression does not affect the job's resource requirements or preferences. For a job to only run on a machine with a minimum MachineMaxVacateTime &lt;href=&quot;../admin-manual/configuration/startd.html#MachineMaxVacateTime&quot;&gt;, or to preferentially run on such machines, explicitly specify this in the requirements and/or rank expressions.</p> </dd> 
<dt><b>manifestmanifest = &lt;True | False&gt;</b></dt> 
<dd>For vanilla and Docker -universe jobs (and others that use the shadow), specifies if HTCondor (the starter) should produce a &quot;manifest&quot;, which is directory containing three files: the list of files and directories in the sandbox when file transfer in completes (<b>in</b>), the same when file transfer out begins (<b>out</b>), and a dump of the environment set for the job (Environment &lt;href=&quot;../classad-attributes/job-classad-attributes.html#Environment&quot;&gt;). <p>This feature is not presently available for Windows.</p> </dd> 
<dt><b>manifest_dirmanifest_dir = &lt;directory name&gt;</b></dt> 
<dd>For vanilla and Docker -universe jobs (and others that use the shadow), specifies the directory in which to record the manifest. Specifying this enables the creation of a manifest. By default, the manifest directory is named <b>&lt;cluster&gt;_&lt;proc&gt;_manifest</b>, to avoid conflicts. <p>This feature is not presently available for Windows.</p> </dd> 
<dt><b>max_job_retirement_timemax_job_retirement_time = &lt;integer expression&gt;</b></dt> 
<dd>An integer-valued expression (in seconds) that does nothing unless the machine that runs the job has been configured to provide retirement time. Retirement time is a grace period given to a job to finish when a resource claim is about to be preempted. The default behavior in many cases is to take as much retirement time as the machine offers, so this command will rarely appear in a submit description file. <p>When a resource claim is to be preempted, this expression in the submit file specifies the maximum run time of the job (in seconds, since the job started). This expression has no effect, if it is greater than the maximum retirement time provided by the machine policy. If the resource claim is not preempted, this expression and the machine retirement policy are irrelevant. If the resource claim is preempted the job will be allowed to run until the retirement time expires, at which point it is hard-killed. The job will be soft-killed when it is getting close to the end of retirement in order to give it time to gracefully shut down. The amount of lead-time for soft-killing is determined by the maximum vacating time granted to the job.</p> <p>Any jobs running with nice_user &lt;href=&quot;../man-pages/htcondor-jdl.html#nice_user&quot;&gt; priority have a default <b>max_job_retirement_time</b> of 0, so no retirement time is utilized by default. In all other cases, no default value is provided, so the maximum amount of retirement time is utilized by default.</p> <p>Setting this expression does not affect the job's resource requirements or preferences. For a job to only run on a machine with a minimum <b>MaxJobRetirementTime</b>, or to preferentially run on such machines, explicitly specify this in the requirements and/or rank expressions.</p> </dd> 
<dt><b>nice_usernice_user = &lt;True | False&gt;</b></dt> 
<dd>Normally, when a machine becomes available to HTCondor, HTCondor decides which job to run based upon user and job priorities. Setting <b>nice_user</b> equal to <b>True</b> tells HTCondor not to use your regular user priority, but that this job should have last priority among all users and all jobs. So jobs submitted in this fashion run only on machines which no other non-nice_user job wants - a true bottom-feeder job! This is very handy if a user has some jobs they wish to run, but do not wish to use resources that could instead be used to run other people's HTCondor jobs. Jobs submitted in this fashion have an accounting group. The accounting group is configurable by setting NICE_USER_ACCOUNTING_GROUP_NAME &lt;href=&quot;../admin-manual/configuration/negotiator.html#NICE_USER_ACCOUNTING_GROUP_NAME&quot;&gt; which defaults to <b>nice-user</b> The default value is <b>False</b>.</dd> 
<dt><b>noop_jobnoop_job = &lt;ClassAd Boolean Expression&gt;</b></dt> 
<dd>When this boolean expression is <b>True</b>, the job is immediately removed from the queue, and HTCondor makes no attempt at running the job. The log file for the job will show a job submitted event and a job terminated event, along with an exit code of 0, unless the user specifies a different signal or exit code.</dd> 
<dt><b>noop_job_exit_codenoop_job_exit_code = &lt;return value&gt;</b></dt> 
<dd>When <b>noop_job</b> is in the submit description file and evaluates to <b>True</b>, this command allows the job to specify the return value as shown in the job's log file job terminated event. If not specified, the job will show as having terminated with status 0. This overrides any value specified with <b>noop_job_exit_signal</b>.</dd> 
<dt><b>noop_job_exit_signalnoop_job_exit_signal = &lt;signal number&gt;</b></dt> 
<dd>When <b>noop_job</b> is in the submit description file and evaluates to <b>True</b>, this command allows the job to specify the signal number that the job's log event will show the job having terminated with.</dd> 
<dt><b>primary_unix_groupprimary_unix_group = group_name</b></dt> 
<dd>On Linux systems, if the job runs with a supplemental group of group_name, install this group as the primary unix group. This is equivalent to the unix command <b>newgrp</b>. This may be useful when working with shared filesystems, and the job needs to control which of its groups any files created in a shared filesystem should have.</dd> 
<dt><b>remote_initialdirremote_initialdir = &lt;directory-path&gt;</b></dt> 
<dd>The path specifies the directory in which the job is to be executed on the remote machine.</dd> 
<dt><b>rendezvousdirrendezvousdir = &lt;directory-path&gt;</b></dt> 
<dd>Used to specify the shared file system directory to be used for file system authentication when submitting to a remote scheduler. Should be a path to a preexisting directory.</dd> 
<dt><b>want_job_networkingwant_job_networking = &lt;True | False&gt;</b></dt> 
<dd>If <b>false</b> then the job may be matched to a machine where the job has no access to the networking. This may allow the job to run in more places than it otherwise would. Default is true.</dd> 
<dt><b>run_as_ownerrun_as_owner = &lt;True | False&gt;</b></dt> 
<dd>A boolean value that causes the job to be run under the login of the submitter, if supported by the joint configuration of the submit and execute machines. On Unix platforms, this defaults to <b>True</b>, and on Windows platforms, it defaults to <b>False</b>. May not be used with <b>load_profile</b>. See the ../platform-specific/microsoft-windows-specific documentation for administrative details to support this option on that platform.</dd> 
<dt><b>stack_sizestack_size = &lt;size in bytes&gt;</b></dt> 
<dd>This command applies only to Linux platforms. An integer number of bytes, representing the amount of stack space to be allocated for the job. This value replaces the default allocation of stack space, which is unlimited in size.</dd> 
<dt><b>starter_debugstarter_debug = &lt;log levels&gt;</b></dt> 
<dd>This command causes the <i>condor_starter</i> to write a separate copy of its daemon log in the job scratch directory. If the value is <b>True</b>, then the logging level is the same that the <i>condor_starter</i> is configured to use for its normal daemon log. Any other value will be interpreted the same way as &lt;SUBSYS&gt;_DEBUG &lt;href=&quot;../admin-manual/configuration/global.html#&lt;SUBSYS&gt;_DEBUG&quot;&gt; to set the logging level.</dd> 
<dt><b>starter_logstarter_log = &lt;pathname&gt;</b></dt> 
<dd>When the <i>condor_starter</i> is writing a job-specific daemon log (see starter_debug &lt;href=&quot;../man-pages/htcondor-jdl.html#starter_debug&quot;&gt;), this command causes the log file to be transferred to the Access Point along with the job's output sandbox. The log is written to the given pathname. If starter_debug &lt;href=&quot;../man-pages/htcondor-jdl.html#starter_debug&quot;&gt; isn't set, then it will be set to <b>True</b>.</dd> 
<dt><b>submit_event_notessubmit_event_notes = &lt;note&gt;</b></dt> 
<dd>A string that is appended to the submit event in the job's log file. For DAGMan jobs, the string <b>DAG Node:</b> and the node's name is automatically defined for <b>submit_event_notes</b>, causing the logged submit event to identify the DAG node job submitted. <p><b>Warning:</b></p> </dd>
</dl> <p>This command is intended for system use such as DAGMan. To add a user note use submit_event_user_notes &lt;href=&quot;../man-pages/htcondor-jdl.html#submit_event_user_notes&quot;&gt;</p><dl> 
<dt><b>submit_event_notes_attrssubmit_event_notes_attrs = &lt;ClassAd Attribute&gt;[, ... ]</b></dt> 
<dd>A comma separated list of ClassAd attribute names to include within the job event log submit event structured notes ClassAd in addition to the JobBatchName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#JobBatchName&quot;&gt; and DAGNodeName &lt;href=&quot;../classad-attributes/job-classad-attributes.html#DAGNodeName&quot;&gt;. The provided attributes are fully evaluated and added as best effort such that an attribute specified in the list is not added to the structured notes if the evaluation results in <b>Undefined</b> or an error.</dd> 
<dt><b>submit_event_user_notessubmit_event_user_notes = &lt;note&gt;</b></dt> 
<dd>A string that is appended to the submit event in the job's log file.</dd> 
<dt><b>ulog_execute_attrsulog_execute_attrs = &lt;attribute-list&gt;</b></dt> 
<dd>A comma-separated list of machine ClassAd attribute names. The named attributes and their values are written as part of the execution event in the job event log.</dd> 
<dt><b>use_oauth_servicesuse_oauth_services = &lt;list of credential service names&gt;</b></dt> 
<dd>A comma-separated list of credential-providing service names for which the job should be provided credentials for the job execution environment. The credential service providers must be configured by the pool admin.</dd> 
<dt><b>&lt;credential_service_name&gt;_oauth_permissions&lt;credential_service_name&gt;_oauth_permissions [_&lt;handle&gt;] = &lt;scope&gt;</b></dt> 
<dd>A string containing the scope(s) that should be requested for the credential named &lt;credential_service_name&gt;[_&lt;handle&gt;], where &lt;handle&gt; is optionally provided to differentiate between multiple credentials from the same credential service provider.</dd> 
<dt><b>&lt;credential_service_name&gt;_oauth_resource&lt;credential_service_name&gt;_oauth_resource [_&lt;handle&gt;] = &lt;resource&gt;</b></dt> 
<dd>A string containing the resource (or &quot;audience&quot;) that should be requested for the credential named &lt;credential_service_name&gt;[_&lt;handle&gt;], where &lt;handle&gt; is optionally provided to differentiate between multiple credentials from the same credential service provider.</dd> 
<dt><b>MY.&lt;attribute&gt; = &lt;value&gt; or +&lt;attribute&gt; = &lt;value&gt;</b></dt> 
<dd>A macro that begins with MY. or a line that begins with a '+' (plus) character instructs <i>condor_submit</i> to insert the given <i>attribute</i> (without + or MY.) into the job ClassAd with the given <i>value</i>. The macro can be referenced in other submit statements by using <b>$(MY.&lt;attribute&gt;)</b>. A +&lt;attribute&gt; is converted to MY.&lt;attribute&gt; when the file is read. <p>Note that setting an job attribute in this way should not be used in place of one of the specific commands listed above. Often, the command name does not directly correspond to an attribute name; furthermore, many submit commands result in actions more complex than simply setting an attribute or attributes. See /classad-attributes/job-classad-attributes for a list of HTCondor job attributes.</p> </dd>
</dl>
<p>MACROS AND COMMENTS</p>

<p>In addition to commands, the submit description file can contain macros and comments.</p> <dl> 
<dt><b>Macros</b></dt> 
<dd>Parameterless macros in the form of <b>$(macro_name:default initial value)</b> may be used anywhere in HTCondor submit description files to provide textual substitution at submit time. Macros can be defined by lines in the form of</dd>
</dl> 
<pre>&lt;macro_name&gt; = &lt;string&gt;
</pre>
<p>Several pre-defined macros are supplied by the submit description file parser. The <b>$(JobListId)</b>, <b>$(ClusterId)</b> or <b>$(Cluster)</b> macro supplies the value of the</p>
<p> <br/> ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; job ClassAd attribute, and the <b>$(Process)</b> or <b>$(ProcId)</b> macro supplies the value of the ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt; job ClassAd attribute. The <b>$(JobId)</b> macro supplies the full job id. It is equivalent to <b>$(ClusterId).$(ProcId)</b>. These macros are intended to aid in the specification of input/output files, arguments, etc., for clusters with lots of jobs, and/or could be used to supply an HTCondor process with its own cluster and process numbers on the command line.</p>
<p>The <b>$(Node)</b> macro is defined for parallel universe jobs, and is especially relevant for MPI applications. It is a unique value assigned for the duration of the job that essentially identifies the machine (slot) on which a program is executing. Values assigned start at 0 and increase monotonically. The values are assigned as the parallel job is about to start.</p>
<p>Recursive definition of macros is permitted. An example of a construction that works is the following:</p> 
<pre>foo = bar
foo =  snap $(foo)
</pre>
<p>As a result, <b>foo = snap bar</b>.</p>
<p>Note that both left- and right- recursion works, so</p> 
<pre>foo = bar
foo =  $(foo) snap
</pre>
<p>has as its result <b>foo = bar snap</b>.</p>
<p>The construction</p> 
<pre>foo = $(foo) bar
</pre>
<p>by itself will not work, as it does not have an initial base case. Mutually recursive constructions such as:</p> 
<pre>B = bar
C = $(B)
B = $(C) boo
</pre>
<p>will not work, and will fill memory with expansions.</p>
<p>A default value may be specified, for use if the macro has no definition. Consider the example</p> 
<pre>D = $(E:24)
</pre>
<p>Where <b>E</b> is not defined within the submit description file, the default value 24 is used, resulting in</p> 
<pre>D = 24
</pre>
<p>This is useful for creating submit templates where values can be passed on the <i>condor_submit</i> command line, but that have a default value as well. In the above example, if you give a value for E on the command line like this</p> 
<pre>$ condor_submit E=99 &lt;submit-file&gt;
</pre>
<p>The value of 99 is used for E, resulting in</p> 
<pre>D = 99
</pre>

<p>To use the dollar sign character ($) as a literal, without macro expansion, use</p> 
<pre>$(DOLLAR)
</pre>
<p>In addition to the normal macro, there is also a special kind of macro called a substitution macro <br/> that allows the substitution of a machine ClassAd attribute value defined on the resource machine itself (gotten after a match to the machine has been made) into specific commands within the submit description file. The substitution macro is of the form:</p> 
<pre>$$(attribute)
</pre>
<p>As this form of the substitution macro is only evaluated within the context of the machine ClassAd, use of a scope resolution prefix <b>TARGET.</b> or <b>MY.</b> is not allowed.</p>
<p>A common use of this form of the substitution macro is for the heterogeneous submission of an executable:</p> 
<pre>executable = povray.$$(OpSys).$$(Arch)
</pre>
<p>Values for the OpSys &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#OpSys&quot;&gt; and Arch &lt;href=&quot;../classad-attributes/machine-classad-attributes.html#Arch&quot;&gt; attributes are substituted at match time for any given resource. This example allows HTCondor to automatically choose the correct executable for the matched machine.</p>
<p>An extension to the syntax of the substitution macro provides an alternative string to use if the machine attribute within the substitution macro is undefined. The syntax appears as:</p> 
<pre>$$(attribute:string_if_attribute_undefined)
</pre>
<p>An example using this extended syntax provides a path name to a required input file. Since the file can be placed in different locations on different machines, the file's path name is given as an argument to the program.</p> 
<pre>arguments = $$(input_file_path:/usr/foo)
</pre>
<p>On the machine, if the attribute <b>input_file_path</b> is not defined, then the path <b>/usr/foo</b> is used instead.</p>
<p>As a special case that only works within the submit file <i>environment</i> command, the string $$(CondorScratchDir) is expanded to the value of the job's scratch directory. This does not work for scheduler universe or grid universe jobs.</p>
<p>For example, to set PYTHONPATH to a subdirectory of the job scratch dir, one could set</p> 
<pre>environment = PYTHONPATH=$$(CondorScratchDir)/some/directory
</pre>
<p>A further extension to the syntax of the substitution macro allows the evaluation of a ClassAd expression to define the value. In this form, the expression may refer to machine attributes by prefacing them with the <b>TARGET.</b> scope resolution prefix. To place a ClassAd expression into the substitution macro, square brackets are added to delimit the expression. The syntax appears as:</p> 
<pre>$$([ClassAd expression])
</pre>
<p>An example of a job that uses this syntax may be one that wants to know how much memory it can use. The application cannot detect this itself, as it would potentially use all of the memory on a multi-slot machine. So the job determines the memory per slot, reducing it by 10% to account for miscellaneous overhead, and passes this as a command line argument to the application. In the submit description file will be</p> 
<pre>arguments = --memory $$([TARGET.Memory * 0.9])
</pre>

<p>To insert two dollar sign characters ($$) as literals into a ClassAd string, use</p> 
<pre>$$(DOLLARDOLLAR)
</pre>

<p>The environment macro, $ENV, allows the evaluation of an environment variable to be used in setting a submit description file command. The syntax used is</p> 
<pre>$ENV(variable)
</pre>
<p>An example submit description file command that uses this functionality evaluates the submitter's home directory in order to set the path and file name of a log file:</p> 
<pre>log = $ENV(HOME)/jobs/logfile
</pre>
<p>The environment variable is evaluated when the submit description file is processed.</p>

<p>The $RANDOM_CHOICE macro allows a random choice to be made from a given list of parameters at submission time. For an expression, if some randomness needs to be generated, the macro may appear as</p> 
<pre>$RANDOM_CHOICE(0,1,2,3,4,5,6)
</pre>
<p>When evaluated, one of the parameters values will be chosen.</p>
<dl> 
<dt><b>Comments</b></dt> 
<dd>Blank lines and lines beginning with a pound sign ('#') character are ignored by the submit description file parser.</dd>
</dl>
<h2>SUBMIT VARIABLES</h2>

<p>While processing the queue &lt;href=&quot;../man-pages/htcondor-jdl.html#queue&quot;&gt; command in a submit file or from the command line, <i>condor_submit</i> will set the values of several automatic submit variables so that they can be referred to by statements in the submit file. With the exception of Cluster and Process, if these variables are set by the submit file, they will not be modified during queue &lt;href=&quot;../man-pages/htcondor-jdl.html#queue&quot;&gt; processing.</p> <dl> 
<dt><b>ClusterId</b></dt> 
<dd>Set to the integer value that the ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; attribute that the job ClassAd will have when the job is submitted. All jobs in a single submit will normally have the same value for the ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt;. If the <b>-dry-run</b> argument is specified, The value will be 1.</dd> 
<dt><b>Cluster</b></dt> 
<dd>Alternate name for the ClusterId submit variable. Before HTCondor version 8.4 this was the only name.</dd> 
<dt><b>ProcId</b></dt> 
<dd>Set to the integer value that the ProcId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ProcId&quot;&gt; attribute of the job ClassAd will have when the job is submitted. The value will start at 0 and increment by 1 for each job submitted.</dd> 
<dt><b>Process</b></dt> 
<dd>Alternate name for the ProcId submit variable. Before HTCondor version 8.4 this was the only name.</dd> 
<dt><b>JobId</b></dt> 
<dd>Set to <b>$(ClusterId).$(ProcId)</b> so that it will expand to the full id of the job.</dd> 
<dt><b>JobListId</b></dt> 
<dd>Set to <b>$(ClusterId)</b> so that it will expand to the ClusterId &lt;href=&quot;../classad-attributes/job-classad-attributes.html#ClusterId&quot;&gt; attribute of the job. Before version 25.10 it will expand nothing.</dd> 
<dt><b>Node</b></dt> 
<dd>For parallel universes, set to the value #pArAlLeLnOdE# or #MpInOdE# depending on the parallel universe type For other universes it is set to nothing.</dd> 
<dt><b>Step</b></dt> 
<dd>Set to the step value as it varies from 0 to N-1 where N is the number provided on the queue &lt;href=&quot;../man-pages/htcondor-jdl.html#queue&quot;&gt; argument. This variable changes at the same rate as ProcId when it changes at all. For submit files that don't make use of the queue number option, Step will always be 0. For submit files that don't make use of any of the foreach options, Step and ProcId will always be the same.</dd> 
<dt><b>ItemIndex</b></dt> 
<dd>Set to the index within the item list being processed by the various queue foreach options. For submit files that don't make use of any queue foreach list, ItemIndex will always be 0 For submit files that make use of a slice to select only some items in a foreach list, ItemIndex will only be set to selected values.</dd> 
<dt><b>Row</b></dt> 
<dd>Alternate name for ItemIndex.</dd> 
<dt><b>Item</b></dt> 
<dd>when a queue foreach option is used and no variable list is supplied, this variable will be set to the value of the current item.</dd>
</dl>
<p><b>The automatic variables below are set before parsing the submit file,</b> <b>and will not vary during processing unless the submit file itself sets</b> <b>them.</b></p> <dl> 
<dt><b>ARCH</b></dt> 
<dd>Set to the CPU architecture of the machine running <i>condor_submit</i>. The value will be the same as the automatic configuration variable of the same name.</dd> 
<dt><b>OPSYS</b></dt> 
<dd>Set to the name of the operating system on the machine running <i>condor_submit</i>. The value will be the same as the automatic configuration variable of the same name.</dd> 
<dt><b>OPSYSANDVER</b></dt> 
<dd>Set to the name and major version of the operating system on the machine running <i>condor_submit</i>. The value will be the same as the automatic configuration variable of the same name.</dd> 
<dt><b>OPSYSMAJORVER</b></dt> 
<dd>Set to the major version of the operating system on the machine running <i>condor_submit</i>. The value will be the same as the automatic configuration variable of the same name.</dd> 
<dt><b>OPSYSVER</b></dt> 
<dd>Set to the version of the operating system on the machine running <i>condor_submit</i>. The value will be the same as the automatic configuration variable of the same name.</dd> 
<dt><b>SPOOL</b></dt> 
<dd>Set to the full path of the HTCondor spool directory. The value will be the same as the automatic configuration variable of the same name.</dd> 
<dt><b>IsLinux</b></dt> 
<dd>Set to true if the operating system of the machine running <i>condor_submit</i> is a Linux variant. Set to false otherwise.</dd> 
<dt><b>IsWindows</b></dt> 
<dd>Set to true if the operating system of the machine running <i>condor_submit</i> is a Microsoft Windows variant. Set to false otherwise.</dd> 
<dt><b>SUBMIT_FILE</b></dt> 
<dd>Set to the full pathname of the submit file being processed by <i>condor_submit</i>. If submit statements are read from standard input, it is set to nothing.</dd> 
<dt><b>SUBMIT_TIME</b></dt> 
<dd>Set to the unix timestamp of the current time when the job is submitted.</dd> 
<dt><b>YEAR</b></dt> 
<dd>Set to the 4 digit year when the job is submitted.</dd> 
<dt><b>MONTH</b></dt> 
<dd>Set to the 2 digit month when the job is submitted.</dd> 
<dt><b>DAY</b></dt> 
<dd>Set to the 2 digit day when the job is submitted.</dd>
</dl>
<h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
