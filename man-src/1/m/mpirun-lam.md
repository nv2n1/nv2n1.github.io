---
title: "mpirun.lam(1)"
name: "mpirun-lam"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpirun-lam/"
description: "mpirun – Run MPI programs on LAM nodes."
---

<p>mpirun – Run MPI programs on LAM nodes.</p> <h2>SYNOPSIS</h2>
<p>mpirun [-fhvO] [-c # | -np #] [-D | -wd dir] [-ger | -nger] [-sigs | -nsigs] [-ssi key value] [-nw | -w] [-nx] [-pty | -npty] [-s node] [-t | -toff | -ton] [-tv] [-x VAR1[=VALUE1][,VAR2[=VALUE2],...]] [[-p prefix_str] [-sa | -sf]] [where] program [-- args]</p><p>Note: Although each are individually optional, at least one of where, -np, or -c must be specified in the above form (i.e., when a schema is not used).</p><p>mpirun [-fhvO] [-D | -wd dir] [-ger | -nger] [-sigs | -nsigs] [-ssi key value] [-nw | -w] [-nx] [-pty | -npty] [-t | -toff | -ton] [-tv] [-x VAR1[=VALUE1][,VAR2[=VALUE2],...]] schema</p><p>Note: The -c2c and -lamd options are now obsolete. Use -ssi instead. See the "SSI" section, below.</p><h2>QUICK SUMMARY</h2>
<p>If you're simply looking for how to run an MPI application, you probably want to use the following command line:</p>

<p>% mpirun C my_mpi_application</p>
<p>This will run one copy of <i>my_mpi_application</i> on every CPU in the current LAM universe. Alternatively, &quot;N&quot; can be used in place of &quot;C&quot;, indicating that one copy of <i>my_mpi_application</i> should be run on every node (as opposed to CPU) in the current LAM universe. Finally:</p>

<p>% mpirun -np 4 my_mpi_application</p>
<p>can be used to tell LAM to explicitly run four copies of <i>my_mpi_application</i>, scheduling in a round-robin fashion by CPU in the LAM universe. See the rest of this page for more details, particularly the &quot;Location Nomenclature&quot; section.</p> <h2>OPTIONS</h2>
<p>There are two forms of the <i>mpirun</i> command -- one for programs (i.e., SPMD-style applications), and one for application schemas (see appschema(5)). Both forms of <i>mpirun</i> use the following options by default: <i>-nger</i> <i>-w</i>. These may each be overriden by their counterpart options, described below.</p>
<p>Additionally, <i>mpirun</i> will send the name of the directory where it was invoked on the local node to each of the remote nodes, and attempt to change to that directory. See the &quot;Current Working Directory&quot; section, below.</p>
<dl> 
<dt><b>-c #</b></dt> 
<dd>Synonym for <i>-np</i> (see below).</dd> 
<dt><b>-D</b></dt> 
<dd>Use the executable program location as the current working directory for created processes. The current working directory of the created processes will be set before the user's program is invoked. This option is mutually exclusive with <i>-wd</i>.</dd> 
<dt><b>-f</b></dt> 
<dd>Do not configure standard I/O file descriptors - use defaults.</dd> 
<dt><b>-h</b></dt> 
<dd>Print useful information on this command.</dd> 
<dt><b>-ger</b></dt> 
<dd>Enable GER (Guaranteed Envelope Resources) communication protocol and error reporting. See MPI(7) for a description of GER. This option is mutually exclusive with <i>-nger</i>.</dd> 
<dt><b>-nger</b></dt> 
<dd>Disable GER (Guaranteed Envelope Resources). This option is mutually exclusive with <i>-ger</i>.</dd> 
<dt><b>-nsigs</b></dt> 
<dd>Do not have LAM catch signals in the user application. This is the default, and is mutually exclusive with <i>-sigs</i>.</dd> 
<dt><b>-np #</b></dt> 
<dd>Run this many copies of the program on the given nodes. This option indicates that the specified file is an executable program and not an application schema. If no nodes are specified, all LAM nodes are considered for scheduling; LAM will schedule the programs in a round-robin fashion, &quot;wrapping around&quot; (and scheduling multiple copies on a single node) if necessary.</dd> 
<dt><b>-npty</b></dt> 
<dd>Disable pseudo-tty support. Unless you are having problems with pseudo-tty support, you probably do not need this option. Mutually exlclusive with -pty.</dd> 
<dt><b>-nw</b></dt> 
<dd>Do not wait for all processes to complete before exiting <i>mpirun</i>. This option is mutually exclusive with <i>-w</i>.</dd> 
<dt><b>-nx</b></dt> 
<dd>Do not automatically export LAM_MPI_*, LAM_IMPI_*, or IMPI_* environment variables to the remote nodes.</dd> 
<dt><b>-O</b></dt> 
<dd>Multicomputer is homogeneous. Do no data conversion when passing messages. THIS FLAG IS NOW OBSOLETE.</dd> 
<dt><b>-pty</b></dt> 
<dd>Enable pseudo-tty support. Among other things, this enabled line-buffered output (which is probably what you want). This is the default. Mutually exclusive with -npty.</dd> 
<dt><b>-s node</b></dt> 
<dd>Load the program from this node. This option is not valid on the command line if an application schema is specified.</dd> 
<dt><b>-sigs</b></dt> 
<dd>Have LAM catch signals in the user process. This options is mutually exclusive with <i>-nsigs</i>.</dd> 
<dt><b>-ssi key value</b></dt> 
<dd>Send arguments to various SSI modules. See the &quot;SSI&quot; section, below.</dd> 
<dt><b>-t, -ton</b></dt> 
<dd>Enable execution trace generation for all processes. Trace generation will proceed with no further action. These options are mutually exclusive with <i>-toff</i>.</dd> 
<dt><b>-toff</b></dt> 
<dd>Enable execution trace generation for all processes. Trace generation for message passing traffic will begin after processes collectively call MPIL_Trace_on(2). Note that trace generation for datatypes and communicators <i>will</i> proceed regardless of whether trace generation is enabled for messages or not. This option is mutually exclusive with <i>-t</i> and <i>-ton</i>.</dd> 
<dt><b>-tv</b></dt> 
<dd>Launch processes under the TotalView Debugger.</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose; report on important steps as they are done.</dd> 
<dt><b>-w</b></dt> 
<dd>Wait for all applications to exit before <i>mpirun</i> exits.</dd> 
<dt><b>-wd dir</b></dt> 
<dd>Change to the directory dir before the user's program executes. Note that if the <i>-wd</i> option appears both on the command line and in an application schema, the schema will take precendence over the command line. This option is mutually exclusive with <i>-D</i>.</dd> 
<dt><b>-x</b></dt> 
<dd>Export the specified environment variables to the remote nodes before executing the program. Existing environment variables can be specified (see the Examples section, below), or new variable names specified with corresponding values. The parser for the <i>-x</i> option is not very sophisticated; it does not even understand quoted values. Users are advised to set variables in the environment, and then use <i>-x</i> to export (not define) them.</dd> 
<dt><b>-sa</b></dt> 
<dd>Display the exit status of all MPI processes irrespecive of whether they fail or run successfully.</dd> 
<dt><b>-sf</b></dt> 
<dd>Display the exit status of all processes only if one of them fails.</dd> 
<dt><b>-p prefix_str</b></dt> 
<dd>Prefixes each process status line displayed by [-sa] and [-sf] by the prefix_str.</dd> 
<dt><b>where</b></dt> 
<dd>A set of node and/or CPU identifiers indicating where to start <b>program</b>. See bhost(5) for a description of the node and CPU identifiers. <i>mpirun</i> will schedule adjoining ranks in <i>MPI_COMM_WORLD</i> on the same node when CPU identifiers are used. For example, if LAM was booted with a CPU count of 4 on n0 and a CPU count of 2 on n1 and <b>where</b> is C, ranks 0 through 3 will be placed on n0, and ranks 4 and 5 will be placed on n1.</dd> 
<dt><b>args</b></dt> 
<dd>Pass these runtime arguments to every new process. These must always be the last arguments to <i>mpirun</i>. This option is not valid on the command line if an application schema is specified.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>One invocation of <i>mpirun</i> starts an MPI application running under LAM. If the application is simply SPMD, the application can be specified on the <i>mpirun</i> command line. If the application is MIMD, comprising multiple programs, an application schema is required in a separate file. See appschema(5) for a description of the application schema syntax, but it essentially contains multiple <i>mpirun</i> command lines, less the command name itself. The ability to specify different options for different instantiations of a program is another reason to use an application schema.</p> <h3>Location Nomenclature</h3>
<p>As described above, <i>mpirun</i> can specify arbitrary locations in the current LAM universe. Locations can be specified either by CPU or by node (noted by the &quot;where&quot; in the SYNTAX section, above). Note that LAM does not bind processes to CPUs -- specifying a location &quot;by CPU&quot; is really a convenience mechanism for SMPs that ultimately maps down to a specific node.</p>
<p>Note that LAM effectively numbers MPI_COMM_WORLD ranks from left-to-right in the where, regardless of which nomenclature is used. This can be important because typical MPI programs tend to communicate more with their immediate neighbors (i.e., myrank +/- X) than distant neighbors. When neighbors end up on the same node, the shmem RPIs can be used for communication rather than the network RPIs, which can result in faster MPI performance.</p>
<p>Specifying locations by node will launch one copy of an executable per specified node. Using a capitol &quot;N&quot; tells LAM to use all available nodes that were lambooted (see lamboot(1)). Ranges of specific nodes can also be specified in the form &quot;nR[,R]*&quot;, where R specifies either a single node number or a valid range of node numbers in the range of [0, num_nodes). For example:</p>
<dl> 
<dt>mpirun N a.out</dt> 
<dd>Runs one copy of the the executable <i>a.out</i> on all available nodes in the LAM universe. MPI_COMM_WORLD rank 0 will be on n0, rank 1 will be on n1, etc.</dd> 
<dt>mpirun n0-3 a.out</dt> 
<dd>Runs one copy of the the executable <i>a.out</i> on nodes 0 through 3. MPI_COMM_WORLD rank 0 will be on n0, rank 1 will be on n1, etc.</dd> 
<dt>mpirun n0-3,8-11,15 a.out</dt> 
<dd>Runs one copy of the the executable <i>a.out</i> on nodes 0 through 3, 8 through 11, and 15. MPI_COMM_WORLD ranks will be ordered as follows: (0, n0), (1, n1), (2, n2), (3, n3), (4, n8), (5, n9), (6, n10), (7, n11), (8, n15).</dd>
</dl>
<p>Specifying by CPU is the preferred method of launching MPI jobs. The intent is that the boot schema used with lamboot(1) will indicate how many CPUs are available on each node, and then a single, simple <i>mpirun</i> command can be used to launch across all of them. As noted above, specifying CPUs does not actually bind processes to CPUs -- it is only a convenience mechanism for launching on SMPs. Otherwise, the by-CPU notation is the same as the by-node notation, except that &quot;C&quot; and &quot;c&quot; are used instead of &quot;N&quot; and &quot;n&quot;.</p>
<p>Assume in the following example that the LAM universe consists of four 4-way SMPs. So c0-3 are on n0, c4-7 are on n1, c8-11 are on n2, and 13-15 are on n3.</p>
<dl> 
<dt>mpirun C a.out</dt> 
<dd>Runs one copy of the the executable <i>a.out</i> on all available CPUs in the LAM universe. This is typically the simplest (and preferred) method of launching all MPI jobs (even if it resolves to one process per node). MPI_COMM_WORLD ranks 0-3 will be on n0, ranks 4-7 will be on n1, ranks 8-11 will be on n2, and ranks 13-15 will be on n3.</dd> 
<dt>mpirun c0-3 a.out</dt> 
<dd>Runs one copy of the the executable <i>a.out</i> on CPUs 0 through 3. All four ranks of MPI_COMM_WORLD will be on MPI_COMM_WORLD.</dd> 
<dt>mpirun c0-3,8-11,15 a.out</dt> 
<dd>Runs one copy of the the executable <i>a.out</i> on CPUs 0 through 3, 8 through 11, and 15. MPI_COMM_WORLD ranks 0-3 will be on n0, 4-7 will be on n2, and 8 will be on n3.</dd>
</dl>
<p>The reason that the by-CPU nomenclature is preferred over the by-node nomenclature is best shown through example. Consider trying to run the first CPU example (with the same MPI_COMM_WORLD mapping) with the by-node nomenclature -- run one copy of <i>a.out</i> for every available CPU, and maximize the number of local neighbors to potentially maximize MPI performance. One solution would be to use the following command:</p>
<dl> 
<dt>mpirun n0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3 a.out</dt> 

</dl>
<p>This <i>works</i>, but is definitely klunky to type. It is typically easier to use the by-CPU notation. One might think that the following is equivalent:</p>
<dl> 
<dt>mpirun N -np 16 a.out</dt> 

</dl>
<p>This is <i>not</i> equivalent because the MPI_COMM_WORLD rank mappings will be assigned by node rather than by CPU. Hence rank 0 will be on n0, rank 1 will be on n1, etc. Note that the following, however, <i>is</i> equivalent, because LAM interprets lack of a where as &quot;C&quot;:</p>
<dl> 
<dt>mpirun -np 16 a.out</dt> 

</dl>
<p>However, a &quot;C&quot; can tend to be more convenient, especially for batch-queuing scripts because the exact number of processes may vary between queue submissions. Since the batch system will determine the final number of CPUs available, having a generic script that effectively says &quot;run on everything you gave me&quot; may lead to more portable / re-usable scripts.</p>
<p>Finally, it should be noted that specifying multiple where clauses are perfectly acceptable. As such, mixing of the by-node and by-CPU syntax is also valid, albiet typically not useful. For example:</p>
<dl> 
<dt>mpirun C N a.out</dt> 

</dl>
<p>However, in some cases, specifying multiple where clauses can be useful. Consider a parallel application where MPI_COMM_WORLD rank 0 will be a &quot;manager&quot; and therefore consume very few CPU cycles because it is usually waiting for &quot;worker&quot; processes to return results. Hence, it is probably desirable to run one &quot;worker&quot; process on all available CPUs, and run one extra process that will be the &quot;manager&quot;:</p>
<dl> 
<dt>mpirun c0 C manager-worker-program</dt> 

</dl> <h3>Application Schema or Executable Program?</h3>
<p>To distinguish the two different forms, <i>mpirun</i> looks on the command line for where or the <i>-c</i> option. If neither is specified, then the file named on the command line is assumed to be an application schema. If either one or both are specified, then the file is assumed to be an executable program. If where and <i>-c</i> both are specified, then copies of the program are started on the specified nodes/CPUs according to an internal LAM scheduling policy. Specifying just one node effectively forces LAM to run all copies of the program in one place. If <i>-c</i> is given, but not where, then all available CPUs on all LAM nodes are used. If where is given, but not <i>-c</i>, then one copy of the program is run on each node.</p> <h3>Program Transfer</h3>
<p>By default, LAM searches for executable programs on the target node where a particular instantiation will run. If the file system is not shared, the target nodes are homogeneous, and the program is frequently recompiled, it can be convenient to have LAM transfer the program from a source node (usually the local node) to each target node. The <i>-s</i> option specifies this behavior and identifies the single source node.</p> <h3>Locating Files</h3>
<p>LAM looks for an executable program by searching the directories in the user's PATH environment variable as defined on the source node(s). This behavior is consistent with logging into the source node and executing the program from the shell. On remote nodes, the &quot;.&quot; path is the home directory.</p>
<p>LAM looks for an application schema in three directories: the local directory, the value of the LAMAPPLDIR environment variable, and laminstalldir/boot, where &quot;laminstalldir&quot; is the directory where LAM/MPI was installed.</p> <h3>Standard I/O</h3>
<p>LAM directs UNIX standard input to /dev/null on all remote nodes. On the local node that invoked <i>mpirun</i>, standard input is inherited from <i>mpirun</i>. The default is what used to be the -w option to prevent conflicting access to the terminal.</p>
<p>LAM directs UNIX standard output and error to the LAM daemon on all remote nodes. LAM ships all captured output/error to the node that invoked <i>mpirun</i> and prints it on the standard output/error of <i>mpirun</i>. Local processes inherit the standard output/error of <i>mpirun</i> and transfer to it directly.</p>
<p>Thus it is possible to redirect standard I/O for LAM applications by using the typical shell redirection procedure on <i>mpirun</i>.</p>

<p>% mpirun C my_app my_input my_output</p>
<p>Note that in this example <i>only</i> the local node (i.e., the node where mpirun was invoked from) will receive the stream from my_input on stdin. The stdin on all the other nodes will be tied to /dev/null. However, the stdout from all nodes will be collected into the my_output file.</p>
<p>The <i>-f</i> option avoids all the setup required to support standard I/O described above. Remote processes are completely directed to /dev/null and local processes inherit file descriptors from lamboot(1).</p> <h3>Pseudo-tty support</h3>
<p>The <i>-pty</i> option enabled pseudo-tty support for process output (it is also enabled by default). This allows, among other things, for line buffered output from remote nodes (which is probably what you want). This option can be disabled with the <i>-npty</i> switch.</p> <h3>Process Termination / Signal Handling</h3>
<p>During the run of an MPI application, if any rank dies abnormally (either exiting before invoking <i>MPI_FINALIZE</i>, or dying as the result of a signal), <i>mpirun</i> will print out an error message and kill the rest of the MPI application.</p>
<p>By default, LAM/MPI only installs a signal handler for one signal in user programs (SIGUSR2 by default, but this can be overridden when LAM is configured and built). Therefore, it is safe for users to install their own signal handlers in LAM/MPI programs (LAM notices death-by-signal cases by examining the process' return status provided by the operating system).</p>
<p>User signal handlers should probably avoid trying to cleanup MPI state -- LAM is neither thread-safe nor async-signal-safe. For example, if a seg fault occurs in <i>MPI_SEND</i> (perhaps because a bad buffer was passed in) and a user signal handler is invoked, if this user handler attempts to invoke <i>MPI_FINALIZE</i>, Bad Things could happen since LAM/MPI was already &quot;in&quot; MPI when the error occurred. Since <i>mpirun</i> will notice that the process died due to a signal, it is probably not necessary (and safest) for the user to only clean up non-MPI state.</p>
<p>If the <i>-sigs</i> option is used with <i>mpirun</i>, LAM/MPI will install several signal handlers to locally on each rank to catch signals, print out error messages, and kill the rest of the MPI application. This is somewhat redundant behavior since this is now all handled by <i>mpirun</i>, but it has been left for backwards compatability.</p> <h3>Process Exit Statuses</h3>
<p>The <i>-sa</i>,   <i>-sf</i>, and <i>-p</i> parameters can be used to display the exist statuses of the individual MPI processes as they terminate. <i>-sa</i> forces the exit statuses to be displayed for all processes; <i>-sf</i> only displays the exist statuses if at least one process terminates either by a signal or a non-zero exit status (note that exiting before invoking <i>MPI_FINALIZE</i> will cause a non-zero exit status).</p>
<p>The status of each process is printed out, one per line, in the following format:</p>

<p>prefix_string node pid killed status</p>
<p>If <i>killed</i> is 1, then <i>status</i> is the signal number. If <i>killed</i> is 0, then <i>status</i> is the exit status of the process.</p>
<p>The default <i>prefix_string</i> is &quot;mpirun:&quot;, but the <i>-p</i> option can be used override this string.</p> <h3>Current Working Directory</h3>
<p>The default behavior of mpirun has changed with respect to the directory that processes will be started in.</p>
<p>The <i>-wd</i> option to mpirun allows the user to change to an arbitrary directory before their program is invoked. It can also be used in application schema files to specify working directories on specific nodes and/or for specific applications.</p>
<p>If the <i>-wd</i> option appears both in a schema file and on the command line, the schema file directory will override the command line value.</p>
<p>The <i>-D</i> option will change the current working directory to the directory where the executable resides. It cannot be used in application schema files. <i>-wd</i> is mutually exclusive with <i>-D</i>.</p>
<p>If neither <i>-wd</i> nor <i>-D</i> are specified, the local node will send the directory name where mpirun was invoked from to each of the remote nodes. The remote nodes will then try to change to that directory. If they fail (e.g., if the directory does not exists on that node), they will start with from the user's home directory.</p>
<p>All directory changing occurs before the user's program is invoked; it does not wait until <i>MPI_INIT</i> is called.</p> <h3>Process Environment</h3>
<p>Processes in the MPI application inherit their environment from the LAM daemon upon the node on which they are running. The environment of a LAM daemon is fixed upon booting of the LAM with lamboot(1) and is typically inherited from the user's shell. On the origin node, this will be the shell from which lamboot(1) was invoked; on remote nodes, the exact environment is determined by the boot SSI module used by lamboot(1). The rsh boot module, for example, uses either rsh/ssh to launch the LAM daemon on remote nodes, and typically executes one or more of the user's shell-setup files before launching the LAM daemon. When running dynamically linked applications which require the LD_LIBRARY_PATH environment variable to be set, care must be taken to ensure that it is correctly set when booting the LAM.</p> <h3>Exported Environment Variables</h3>
<p>All environment variables that are named in the form LAM_MPI_*, LAM_IMPI_*, or IMPI_* will automatically be exported to new processes on the local and remote nodes. This exporting may be inhibited with the <i>-nx</i> option.</p>
<p>Additionally, the <i>-x</i> option to <i>mpirun</i> can be used to export specific environment variables to the new processes. While the syntax of the <i>-x</i> option allows the definition of new variables, note that the parser for this option is currently not very sophisticated - it does not even understand quoted values. Users are advised to set variables in the environment and use <i>-x</i> to export them; not to define them.</p> <h3>Trace Generation</h3>
<p>Two switches control trace generation from processes running under LAM and both must be in the on position for traces to actually be generated. The first switch is controlled by <i>mpirun</i> and the second switch is initially set by <i>mpirun</i> but can be toggled at runtime with MPIL_Trace_on(2) and MPIL_Trace_off(2). The <i>-t</i> (<i>-ton</i> is equivalent) and <i>-toff</i> options all turn on the first switch. Otherwise the first switch is off and calls to MPIL_Trace_on(2) in the application program are ineffective. The <i>-t</i> option also turns on the second switch. The <i>-toff</i> option turns off the second switch. See MPIL_Trace_on(2) and lamtrace(1) for more details.</p> <h3>MPI Data Conversion</h3>
<p>LAM's MPI library converts MPI messages from local representation to LAM representation upon sending them and then back to local representation upon receiving them. If the case of a LAM consisting of a homogeneous network of machines where the local representation differs from the LAM representation this can result in unnecessary conversions.</p>
<p>The <i>-O</i> switch used to be necessary to indicate to LAM whether the mulitcomputer was homogeneous or not. LAM now automatically determines whether a given MPI job is homogeneous or not. The <i>-O</i> flag will silently be accepted for backwards compatability, but it is ignored.</p> <h3>SSI (System Services Interface)</h3>
<p>The <i>-ssi</i> switch allows the passing of parameters to various SSI modules. LAM's SSI modules are described in detail in lamssi(7). SSI modules have direct impact on MPI programs because they allow tunable parameters to be set at run time (such as which RPI communication device driver to use, what parameters to pass to that RPI, etc.).</p>
<p>The <i>-ssi</i> switch takes two arguments: <i>key</i> and <i>value</i>. The <i>key</i> argument generally specifies which SSI module will receive the value. For example, the <i>key</i> &quot;rpi&quot; is used to select which RPI to be used for transporting MPI messages. The <i>value</i> argument is the value that is passed. For example:</p>
<dl> 
<dt>mpirun -ssi rpi lamd N foo</dt> 
<dd>Tells LAM to use the &quot;lamd&quot; RPI and to run a single copy of &quot;foo&quot; on every node.</dd> 
<dt>mpirun -ssi rpi tcp N foo</dt> 
<dd>Tells LAM to use the &quot;tcp&quot; RPI.</dd> 
<dt>mpirun -ssi rpi sysv N foo</dt> 
<dd>Tells LAM to use the &quot;sysv&quot; RPI.</dd>
</dl>
<p>And so on. LAM's RPI SSI modules are described in lamssi_rpi(7).</p>
<p>The <i>-ssi</i> switch can be used multiple times to specify different <i>key</i> and/or <i>value</i> arguments. If the same <i>key</i> is specified more than once, the <i>value</i>s are concatenated with a comma (&quot;,&quot;) separating them.</p>
<p>Note that the <i>-ssi</i> switch is simply a shortcut for setting environment variables. The same effect may be accomplished by setting corresponding environment variables before running <i>mpirun</i>. The form of the environment variables that LAM sets are: <i>LAM_MPI_SSI_key=value</i>.</p>
<p>Note that the <i>-ssi</i> switch overrides any previously set environment variables. Also note that unknown <i>key</i> arguments are still set as environment variable -- they are not checked (by <i>mpirun</i>) for correctness. Illegal or incorrect <i>value</i> arguments may or may not be reported -- it depends on the specific SSI module.</p>
<p>The <i>-ssi</i> switch obsoletes the old <i>-c2c</i> and <i>-lamd</i> switches. These switches used to be relevant because LAM could only have two RPI's available at a time: the lamd RPI and one of the C2C RPIs. This is no longer true -- all RPI's are now available and choosable at run-time. Selecting the lamd RPI is shown in the examples above. The <i>-c2c</i> switch has no direct translation since &quot;C2C&quot; used to refer to all other RPI's that were not the lamd RPI. As such, <i>-ssi rpi value</i> must be used to select the specific desired RPI (whether it is &quot;lamd&quot; or one of the other RPI's).</p> <h3>Guaranteed Envelope Resources</h3>
<p>By default, LAM will guarantee a minimum amount of message envelope buffering to each MPI process pair and will impede or report an error to a process that attempts to overflow this system resource. This robustness and debugging feature is implemented in a machine specific manner when direct communication is used. For normal LAM communication via the LAM daemon, a protocol is used. The <i>-nger</i> option disables GER and the measures taken to support it. The minimum GER is configured by the system administrator when LAM is installed. See MPI(7) for more details.</p> <h2>EXAMPLES</h2>
<p>Be sure to also see the examples in the &quot;Location Nomenclature&quot; section, above.</p>
<dl> 
<dt>mpirun N prog1</dt> 
<dd>Load and execute prog1 on all nodes. Search the user's $PATH for the executable file on each node.</dd> 
<dt>mpirun -c 8 prog1</dt> 
<dd>Run 8 copies of prog1 wherever LAM wants to run them.</dd> 
<dt>mpirun n8-10 -v -nw -s n3 prog1 -q</dt> 
<dd>Load and execute prog1 on nodes 8, 9, and 10. Search for prog1 on node 3 and transfer it to the three target nodes. Report as each process is created. Give &quot;-q&quot; as a command line to each new process. Do not wait for the processes to complete before exiting <i>mpirun</i>.</dd> 
<dt>mpirun -v myapp</dt> 
<dd>Parse the application schema, myapp, and start all processes specified in it. Report as each process is created.</dd> 
<dt>mpirun -npty -wd /work/output -x DISPLAY C my_application</dt> 
<dd> <p>Start one copy of &quot;my_application&quot; on each available CPU. The number of available CPUs on each node was previously specified when LAM was booted with lamboot(1). As noted above, <i>mpirun</i> will schedule adjoining rank in <i>MPI_COMM_WORLD</i> on the same node where possible. For example, if n0 has a CPU count of 8, and n1 has a CPU count of 4, <i>mpirun</i> will place <i>MPI_COMM_WORLD</i> ranks 0 through 7 on n0, and 8 through 11 on n1. This tends to maximize on-node communication for many parallel applications; when used in conjunction with the multi-protocol network/shared memory RPIs in LAM (see the RELEASE_NOTES and INSTALL files with the LAM distribution), overall communication performance can be quite good. Also disable pseudo-tty support, change directory to /work/output, and export the DISPLAY variable to the new processes (perhaps my_application will invoke an X application such as xv to display output).</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>mpirun: Exec format error</dt> 
<dd>This usually means that either a number of processes or an appropriate where clause was not specified, indicating that LAM does not know how many processes to run. See the EXAMPLES and &quot;Location Nomenclature&quot; sections, above, for examples on how to specify how many processes to run, and/or where to run them. However, it can also mean that a non-ASCII character was detected in the application schema. This is usually a command line usage error where <i>mpirun</i> is expecting an application schema and an executable file was given.</dd> 
<dt>mpirun: syntax error in application schema, line XXX</dt> 
<dd>The application schema cannot be parsed because of a usage or syntax error on the given line in the file.</dd> 
<dt>filename: No such file or directory</dt> 
<dd>This error can occur in two cases. Either the named file cannot be located or it has been found but the user does not have sufficient permissions to execute the program or read the application schema.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><i>mpirun</i> returns 0 if all ranks started by <i>mpirun</i> exit after calling MPI_FINALIZE. A non-zero value is returned if an internal error occurred in mpirun, or one or more ranks exited before calling MPI_FINALIZE. If an internal error occurred in mpirun, the corresponding error code is returned. In the event that one or more ranks exit before calling MPI_FINALIZE, the return value of the rank of the process that <i>mpirun</i> first notices died before calling MPI_FINALIZE will be returned. Note that, in general, this will be the first rank that died but is not guaranteed to be so.</p>
<p>However, note that if the <i>-nw</i> switch is used, the return value from mpirun does not indicate the exit status of the ranks.</p> <h2>SEE ALSO</h2>
<p>bhost(5), lamexec(1), lamssi(7), lamssi_rpi(7), lamtrace(1), loadgo(1), MPIL_Trace_on(2), mpimsg(1), mpitask(1)</p>
