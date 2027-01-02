---
title: "lamexec(1)"
name: "lamexec"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lamexec/"
description: "lamexec – Run non-MPI programs on LAM nodes."
---

<p>lamexec – Run non-MPI programs on LAM nodes.</p> <h2>SYNOPSIS</h2>
<pre><code>lamexec [-fhvD] [-c # | -np #] [-nw | -w] [-pty] [-s node] [-x VAR1[=VALUE1][,VAR2[=VALUE2],...]] [where] program [-- args]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c #</b></dt> 
<dd>Synonym for <i>-np</i> (see below).</dd> 
<dt><b>-D</b></dt> 
<dd>Use the executable program location as the current working directory for created processes. The current working directory of the created processes will be set before the user's program is invoked.</dd> 
<dt><b>-f</b></dt> 
<dd>Do not configure standard I/O file descriptors - use defaults.</dd> 
<dt><b>-h</b></dt> 
<dd>Print useful information on this command.</dd> 
<dt><b>-np #</b></dt> 
<dd>(see below). Run this many copies of the program on the given nodes. This option indicates that the specified file is an executable program and not an application schema. If no nodes are specified, all LAM nodes are considered for scheduling; LAM will schedule the programs in a round-robin fashion, &quot;wrapping around&quot; (and scheduling multiple copies on a single node) if necessary.</dd> 
<dt><b>-nw</b></dt> 
<dd>Do not wait for all processes to complete before exiting <i>lamexec</i>. This option is mutually exclusive with <i>-w</i>.</dd> 
<dt><b>-pty</b></dt> 
<dd>Enable pseudo-tty support. Among other things, this enabled line-buffered output (which is probably what you want). The only reason that this feature is not enabled by default is because it is so new and has not been extensively tested yet.</dd> 
<dt><b>-s node</b></dt> 
<dd>Load the program from this node. This option is not valid on the command line if an application schema is specified.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose; report on important steps as they are done.</dd> 
<dt><b>-w</b></dt> 
<dd>Wait for all applications to exit before <i>lamexec</i> exits.</dd> 
<dt><b>-x</b></dt> 
<dd>Export the specified environment variables to the remote nodes before executing the program. Existing environment variables can be specified (see the Examples section, below), or new variable names specified with corresponding values. The parser for the <i>-x</i> option is not very sophisticated; it does not even understand quoted values. Users are advised to set variables in the environment, and then use <i>-x</i> to export (not define) them.</dd> 
<dt><b>where</b></dt> 
<dd>A set of node and/or CPU identifiers indicating where to start</dd> 
<dt><b>-- args</b></dt> 
<dd>Pass these runtime arguments to every new process. This must always be the last argument to <i>lamexec</i>. This option is not valid on the command line if an application schema is specified.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><i>lamexec</i> is essentially a clone of the <i><a href="/docs/linux/man/1-mpirun/">mpirun</a></i>(1), but is intended for non-MPI programs.</p>
<p>One invocation of <i>lamexec</i> starts a non-MPI application running under LAM. To start the same program on all LAM nodes, the application can be specified on the <i>lamexec</i> command line. To start multiple applications on the LAM nodes, an application schema is required in a separate file. See appschema(5) for a description of the application schema syntax, but it essentially contains multiple <i>lamexec</i> command lines, less the command name itself. The ability to specify different options for different instantiations of a program is another reason to use an application schema.</p> <h3>Location Nomenclature</h3>
<p>The location nomenclature that is used for the where clause mention in the SYNOPSIS section, above, is identical to <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1)'s nomenclature. See the <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1) man page for a lengthy discussion of the location nomenclature.</p>
<p>Note that the by-CPU syntax, while valid for <i>lamexec</i>, is not quite as meaningful because process rank ordering in MPI_COMM_WORLD is irrelevant. As such, the by-node nomenclature is typically the preferred syntax for <i>lamexec</i>.</p> <h3>Application Schema or Executable Program?</h3>
<p>To distinguish the two different forms, <i>lamexec</i> looks on the command line for nodes or the <i>-c</i> option. If neither is specified, then the file named on the command line is assumed to be an application schema. If either one or both are specified, then the file is assumed to be an executable program. If nodes and <i>-c</i> both are specified, then copies of the program are started on the specified nodes according to an internal LAM scheduling policy. Specifying just one node effectively forces LAM to run all copies of the program in one place. If <i>-c</i> is given, but not nodes, then all LAM nodes are used. If nodes is given, but not <i>-c</i>, then one copy of the program is run on each node.</p> <h3>Program Transfer</h3>
<p>By default, LAM searches for executable programs on the target node where a particular instantiation will run. If the file system is not shared, the target nodes are homogeneous, and the program is frequently recompiled, it can be convenient to have LAM transfer the program from a source node (usually the local node) to each target node. The <i>-s</i> option specifies this behavior and identifies the single source node.</p> <h3>Locating Files</h3>
<p>LAM looks for an executable program by searching the directories in the user's PATH environment variable as defined on the source node(s). This behavior is consistent with logging into the source node and executing the program from the shell. On remote nodes, the &quot;.&quot; path is the home directory.</p>
<p>LAM looks for an application schema in three directories: the local directory, the value of the LAMAPPLDIR environment variable, and laminstalldir/boot, where &quot;laminstalldir&quot; is the directory where LAM/MPI was installed.</p> <h3>Standard I/O</h3>
<p>LAM directs UNIX standard input to /dev/null on all remote nodes. On the local node that invoked <i>lamexec</i>, standard input is inherited from <i>lamexec</i>. The default is what used to be the -w option to prevent conflicting access to the terminal.</p>
<p>LAM directs UNIX standard output and error to the LAM daemon on all remote nodes. LAM ships all captured output/error to the node that invoked <i>lamexec</i> and prints it on the standard output/error of <i>lamexec</i>. Local processes inherit the standard output/error of <i>lamexec</i> and transfer to it directly.</p>
<p>Thus it is possible to redirect standard I/O for LAM applications by using the typical shell redirection procedure on <i>lamexec</i>.</p>

<p>% lamexec N my_app my_input my_output</p>
<p>The <i>-f</i> option avoids all the setup required to support standard I/O described above. Remote processes are completely directed to /dev/null and local processes inherit file descriptors from lamboot(1).</p> <h3>Pseudo-tty support</h3>
<p>The <i>-pty</i> option enabled pseudo-tty support for process output. This allows, among other things, for line buffered output from remote nodes (which is probably what you want).</p>
<p>This option is not currently the default for <i>lamexec</i> because it has not been thoroughly tested on a variety of different Unixes. Users are encouraged to use <i>-pty</i> and report any problems back to the LAM Team.</p> <h3>Current Working Directory</h3>
<p>The current working directory for new processes created on the local node is inherited from <i>lamexec</i>. The current working directory for new processes created on remote nodes is the remote user's home directory. This default behavior is overridden by the <i>-D</i> option.</p>
<p>The <i>-D</i> option will change the current working directory of new processes to the directory where the executable resides before the new user's program is invoked.</p>
<p>An alternative to the <i>-D</i> option is the <i>-wd</i> option. <i>-wd</i> allows the user to specify an arbitrary current working directory (vs. the location of the executable). Note that the <i>-wd</i> option can be used in application schema files (see appschema(5)) as well.</p> <h3>Process Environment</h3>
<p>Processes in the application inherit their environment from the LAM daemon upon the node on which they are running. The environment of a LAM daemon is fixed upon booting of the LAM with lamboot(1) and is inherited from the user's shell. On the origin node this will be the shell from which lamboot(1) was invoked and on remote nodes this will be the shell started by <a href="/docs/linux/man/1-rsh/">rsh</a>(1). When running dynamically linked applications which require the LD_LIBRARY_PATH environment variable to be set, care must be taken to ensure that it is correctly set when booting the LAM.</p> <h3>Exported Environment Variables</h3>
<p>The <i>-x</i> option to <i>lamexec</i> can be used to export specific environment variables to the new processes. While the syntax of the <i>-x</i> option allows the definition of new variables, note that the parser for this option is currently not very sophisticated - it does not even understand quoted values. Users are advised to set variables in the environment and use <i>-x</i> to export them; not to define them.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>lamexec N prog1</dt> 
<dd>Load and execute prog1 on all nodes. Search for the executable file on each node.</dd> 
<dt>lamexec -c 8 prog1</dt> 
<dd>Run 8 copies of prog1 wherever LAM wants to run them.</dd> 
<dt>lamexec n8-10 -v -nw -s n3 prog1 -- -q</dt> 
<dd>Load and execute prog1 on nodes 8, 9, and 10. Search for prog1 on node 3 and transfer it to the three target nodes. Report as each process is created. Give &quot;-q&quot; as a command line to each new process. Do not wait for the processes to complete before exiting <i>lamexec</i>.</dd> 
<dt>lamexec -v myapp</dt> 
<dd>Parse the application schema, myapp, and start all processes specified in it. Report as each process is created.</dd> 
<dt>lamexec N N -pty -wd /workstuff/output -x DISPLAY run_app.csh</dt> 
<dd>Run the application &quot;run_app.csh&quot; (assumedly a C shell script) twice on each node in the system (ideal for 2-way SMPs). Also enable pseudo-tty support, change directory to /workstuff/output, and export the DISPLAY variable to the new processes (perhaps the shell script will invoke an X application such as xv to display output).</dd> 
<dt>lamexec -np 5 -D `pwd`/my_application</dt> 
<dd>A common usage of <i>lamexec</i> in environments where a filesystem is shared between all nodes in the multicomputer, using the shell-escaped &quot;pwd&quot; command specifies the full name of the executable to run. This prevents the need for putting the directory in the path; the remote notes will have an absolute filename to execute (and change directory to it upon invocation).</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>lamexec: Exec format error</dt> 
<dd>A non-ASCII character was detected in the application schema. This is usually a command line usage error where <i>lamexec</i> is expecting an application schema and an executable file was given.</dd> 
<dt>lamexec: syntax error in application schema, line XXX</dt> 
<dd>The application schema cannot be parsed because of a usage or syntax error on the given line in the file.</dd> 
<dt>filename: No such file or directory</dt> 
<dd>This error can occur in two cases. Either the named file cannot be located or it has been found but the user does not have sufficient permissions to execute the program or read the application schema.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i>lamexec</i> returns 0 if all processes started by <i>lamexec</i> exit normally. A non-zero value is returned if an internal error occurred in lamexec, or one or more processes exited abnormally. If an internal error occurred in lamexec, the corresponding error code is returned. In the event that one or more processes exit with non-zero exit code, the return value of the process that <i>lamexec</i> first notices died abnormally will be returned. Note that, in general, this will be the first process that died but is not guaranteed to be so.</p>
<p>However, note that if the <i>-nw</i> switch is used, the return value from lamexec does not indicate the exit status of the processes started by it.</p> <h2>SEE ALSO</h2>
<p>mpimsg(1), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), mpitask(1), loadgo(1)</p>
