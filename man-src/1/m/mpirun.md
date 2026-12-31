---

title: "mpirun(1)"
name: "mpirun"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpirun/"
description: "mpirun, mpiexec – Execute serial and parallel jobs in Open MPI."
---

<p>mpirun, mpiexec – Execute serial and parallel jobs in Open MPI.</p>
<p><b>Note:</b></p> <p><b>mpirun</b> and <b>mpiexec</b> are synonyms for each other. Indeed, they are symbolic links to the same executable. Using either of the names will produce the exact same behavior.</p><h2>SYNOPSIS</h2>
<p>Single Process Multiple Data (SPMD) Model:</p><pre><code>mpirun [ options ] &lt;program&gt; [ &lt;args&gt; ]</code></pre><p>Multiple Instruction Multiple Data (MIMD) Model:</p><pre><code>mpirun [ global_options ]
       [ local_options1 ] &lt;program1&gt; [ &lt;args1&gt; ] :
       [ local_options2 ] &lt;program2&gt; [ &lt;args2&gt; ] :
       ... :
       [ local_optionsN ] &lt;programN&gt; [ &lt;argsN&gt; ]</code></pre><p>Note that in both models, invoking mpirun via an absolute path name is equivalent to specifying the --prefix option with a &lt;dir&gt; value equivalent to the directory where mpirun resides, minus its last subdirectory. For example:</p><pre><code>shell$ /usr/local/bin/mpirun ...</code></pre><p>is equivalent to</p><pre><code>shell$ mpirun --prefix /usr/local</code></pre><h2>QUICK SUMMARY</h2>
<p>If you are simply looking for how to run an MPI application, you probably want to use a command line of the following form:</p> 
<pre>shell$ mpirun [ -n X ] [ --hostfile &lt;filename&gt; ]  &lt;program&gt;
</pre>
<p>This will run <b>X</b> copies of <b>&lt;program&gt;</b> in your current run-time environment (if running under a supported resource manager, Open MPI’s <b>mpirun</b> will usually automatically use the corresponding resource manager process starter, as opposed to <b>ssh</b> (for example), which require the use of a hostfile, or will default to running all <b>X</b> copies on the localhost), scheduling (by default) in a round-robin fashion by CPU slot. See the rest of this documentation for more details.</p>
<p>Please note that <b>mpirun</b> automatically binds processes to hardware resources. Three binding patterns are used in the absence of any further directives (See map/rank/bind defaults for more details):</p> <ul> <li><b>Bind to core</b>: when the number of processes is &lt;= 2</li> <li><b>Bind to package</b>: when the number of processes is &gt; 2</li> <li><b>Bind to none</b>: when oversubscribed</li>
</ul><p>If your application uses threads, then you probably want to ensure that you are either not bound at all (by specifying <b>--bind-to none</b>), or bound to multiple cores using an appropriate binding level or specific number of processing elements per application process.</p> <h2>OPEN MPI’S USE OF PRRTE</h2>
<p>Open MPI uses the PMIx Reference Runtime Environment (PRRTE) as the main engine for launching, monitoring, and terminating MPI processes.</p>
<p>Much of the documentation below is directly imported from PRRTE. As such, it frequently refers to PRRTE concepts and command line options. Except where noted, these concepts and command line argument are all applicable to Open MPI as well. Open MPI extends the available PRRTE command line options, and also slightly modifies the PRRTE’s default behaviors in a few cases. These will be specifically described in the documentation below.</p> <h2>COMMAND LINE OPTIONS</h2>
<p>The core of Open MPI’s <b>mpirun</b> processing is performed via the PRRTE &lt;https://docs.prrte.org/&gt;. Specifically: <b>mpirun</b> is effectively a wrapper around <b>prterun</b>, but <b>mpirun</b>’s CLI options are slightly different than PRRTE’s CLI commands.</p> <h3>General command line options</h3>
<p>The following general command line options are available.</p> <ul> <li><b>-h</b> | <b>--help</b>: This help message</li> <li><b>-v</b> | <b>--verbose</b>: Enable extra verbose output</li> <li><b>-V</b> | <b>--version</b>: Print version and exit</li>
</ul><h3>Launch options</h3> <ul> <li><b>--default-hostfile &lt;filename&gt;</b>: Provide a default hostfile.</li> <li><b>-H</b> | <b>--host &lt;list&gt;</b>: Comma-delimited list of hosts on which to to invoke processes. See below for details.</li> <li><b>--hostfile &lt;filename&gt;</b>: Provide a hostfile. See below for details.</li> <li><b>--machinefile &lt;filename&gt;</b>: Synonym for <b>--hostfile</b>.</li> <li><b>--mca &lt;key&gt; &lt;value&gt;</b>: Pass context-specific MCA parameters; they are considered global if <b>--gmca</b> is not used and only one context is specified (<b>&lt;key&gt;</b> is the parameter name; <b>&lt;value&gt;</b> is the parameter value).</li> <li><b>--path &lt;path&gt;</b>: Path to be used to look for executables to start processes.</li> <li><b>--pmixmca &lt;key&gt; &lt;value&gt;</b>: Pass context-specific PMIx MCA parameters; they are considered global if only one context is specified (<b>&lt;key&gt;&gt;</b> is the parameter name; <b>&lt;value&gt;</b> is the parameter value). See below for details.</li> <li><b>--preload-files &lt;list&gt;</b>: Preload the comma-separated list of files to the remote machines current working directory before starting the remote process.</li> <li><b>--prtemca &lt;key&gt; &lt;value&gt;</b>: Pass context-specific PRTE MCA parameters to the DVM. See below for details.</li> <li><b>--pset &lt;name&gt;</b>: User-specified name assigned to the processes in their given application.</li> <li><b>--rankfile &lt;filename&gt;</b>: Name of file to specify explicit task mapping.</li> <li><b>--runtime-options &lt;list&gt;</b>: List of options to pass to the launcher. See below for details.</li> <li><b>-s</b> | <b>--preload-binary</b>: Preload the binary on the remote machine before starting the remote process.</li> <li><b>--set-cwd-to-session-dir</b>: Set the working directory of the started processes to their session directory.</li> <li><b>--show-progress</b>: Output a brief periodic report on launch progress.</li> <li><b>--wd &lt;dir&gt;</b>: Synonym for <b>--wdir</b>.</li> <li><b>--wdir &lt;dir&gt;</b>: Set the working directory of the started processes.</li> <li><b>-x &lt;var&gt;</b>: Export an environment variable, optionally specifying a value. See below for details.</li> <li><b>--set-env &lt;var&gt;=&lt;val&gt;</b>: Set an environment variable. See below for details.</li> <li><b>--unset-env &lt;var&gt;</b>: Unset an environment variable. See below for details.</li> <li><b>--prepend-env &lt;var[c]&gt; &lt;val&gt;</b>: Prepend a value to an environment variable See below for details.</li> <li><b>--append-env &lt;var[c]&gt; &lt;val&gt;</b>: Prepend a value to an environment variable See below for details.</li> <li><b>--gpu-support &lt;val&gt;</b>: Direct application to either enable (true) or disable (false) its internal library’s GPU support</li> <li><b>--app-pmix-prefix &lt;val&gt;</b>: Prefix to be used by an app to look for its PMIx installation on remote nodes.</li> <li><b>--no-app-prefix</b>: Do not provide a prefix directive to this application.</li>
</ul><h3>Mapping, ranking, and binding options</h3> <ul> <li><b>--map-by &lt;value&gt;</b>: Controls how processes are distributed within a host. See below for details.</li> <li><b>--rank-by &lt;value&gt;</b>: Controls how processes are ordered in <b>MPI_COMM_WORLD</b>. See below for details.</li> <li><b>--bind-to &lt;value&gt;</b>: Controls the resources to which processes are bound within a host. See below for details.</li>
</ul><h3>Output options</h3> <ul> <li><b>--output &lt;list&gt;</b>: Comma-delimited list of options that control how output is generated. See below for details.</li> <li><b>--report-child-jobs-separately</b>: Return the exit status of the primary job only.</li> <li><b>--stream-buffering &lt;value&gt;</b>: Control how output is buffered. See below for details.</li> <li><b>--xterm &lt;list&gt;</b>: Create a new xterm window and display output from the specified ranks there.</li>
</ul><h3>Input options</h3> <dl> 
<dt>•</dt> 
<dd><b>--stdin &lt;list&gt;</b>: Specify procs to receive stdin; alloable values in <b>&lt;list&gt;</b> are: comma-delimited list of integer ranks, <b>all</b>, <b>none</b>. Defaults to <b>0</b>, indicating rank 0.</dd>
</dl><h3>Specific options</h3> <ul> <li><b>--allow-run-as-root</b>: Allow execution as root <b>(STRONGLY</b> <b>DISCOURAGED)</b>. See below for details.</li> <li><b>--daemonize</b>: Daemonize the DVM daemons into the background.</li> <li><b>--forward-signals &lt;list&gt;</b>: Comma-delimited list of additional signals (names or integers) to forward to application processes. See below for details.</li> <li><b>--launch-agent &lt;agent&gt;</b>: Name of daemon executable used to start processes on remote nodes (default: <b>prted</b>).</li> <li><b>--max-vm-size &lt;size&gt;</b>: Number of daemons to start.</li> <li><b>--noprefix</b>: Disable automatic <b>--prefix</b> behavior. See below for details.</li> <li><b>--prefix &lt;prefix&gt;</b>: Prefix to be used to look for RTE executables.</li> <li><b>--pmix-prefix &lt;prefix&gt;</b>: Prefix to be used by a PRRTE executable to look for its PMIx installation on remote nodes.</li> <li><b>--set-sid</b>: Direct the DVM daemons to separate from the current session.</li> <li><b>--singleton &lt;id&gt;</b>: ID of the singleton process that started us.</li> <li><b>--tmpdir &lt;dir&gt;</b>: Set the root for the session directory tree.</li> <li><b>--tune &lt;filename&gt;</b>: File(s) containing MCA params for tuning DVM operations. See below for details.</li> <li><b>--uniform-nodes</b>: All allocated nodes should be treated as having the same topology</li>
</ul><h3>MPI Options</h3> <ul> <li><b>--initial-errhandler</b>: Specify the initial error handler that is attached to predefined communicators during the first MPI call.</li> <li></li>
</ul> <dl> 
<dt><b><b>--memory-alloc-kinds</b>: Value is a comma separated list of</b></dt> 
<dd>memory allocation kinds.</dd>
</dl>
<ul> <li><b>--display-comm</b>: Display table of communication methods between MPI_COMM_WORLD ranks during MPI_Init</li> <li><b>--display-comm-finalize</b>: Display table of communication methods between ranks during MPI_Finalize</li> <li><b>--soft</b>: This option does nothing, but is mandated by the MPI standard</li> <li><b>--arch &lt;filename&gt;</b>: This option does nothing, but is mandated by the MPI standard</li> <li><b>--file &lt;filename&gt;</b>: This option does nothing, but is mandated by the MPI standard</li>
</ul><h3>Debugger / tool options</h3> <ul> <li><b>--keepalive &lt;filename&gt;</b>: Named pipe filename to monitor — DVM will terminate upon closure</li> <li><b>--report-pid &lt;value&gt;</b>: Print out PID on stdout (<b>-</b>), stderr (<b>+</b>), or a filename (anything else)</li> <li><b>--report-uri &lt;value&gt;</b>: Print out URI on stdout (<b>-</b>), stderr (<b>+</b>), or a filename (anything else)</li> <li><b>--stop-on-exec &lt;value&gt;</b>: If supported, stop each specified process at start of execution</li> <li><b>--stop-in-init &lt;value&gt;</b>: Direct the specified processes to stop in the MPI initialization function</li> <li><b>--stop-in-app &lt;value&gt;</b>: Direct the specified processes to stop at an application-controlled location</li>
</ul><h3>Debug options</h3> <ul> <li><b>--debug-daemons</b>: Debug daemons — if not set, the “verbose” setting will be limited to the DVM controller to reduce clutter. See below for details.</li> <li><b>--debug-daemons-file</b>: Enable debugging of any PRTE daemons used by this application, storing their verbose output in files. See below for details.</li> <li><b>--display &lt;value&gt;</b>: Comma-delimited list of options for displaying information about the allocation and job. Allowed values for <b>&lt;value&gt;</b>: <b>allocation</b>, <b>bind</b>, <b>map</b>, <b>map-devel</b>, <b>topo</b>. See below for details.</li> <li><b>--get-stack-traces</b>: If a timeout occurs, get stack traces of all application processes.</li> <li><b>--leave-session-attached</b>: Do not discard stdout/stderr of remote PRTE daemons. See below for details.</li> <li><b>--report-state-on-timeout</b>: Report all job and process states upon timeout.</li> <li><b>--spawn-timeout &lt;seconds&gt;</b>: Timeout the job if spawn takes more than the specified number of seconds.</li> <li><b>--test-suicide &lt;seconds&gt;</b>: Suicide instead of clean abort after delay.</li> <li><b>--timeout &lt;seconds&gt;</b>: Timeout the job after the specified number of seconds.</li> <li><b>--output-proctable &lt;value&gt;</b>: Print the complete proctable to stdout after launch; allowed <b>&lt;value&gt;</b> values are <b>+</b>, <b>-</b>, or a filename.</li>
</ul><h3>Fault Tolerance Options</h3>
<p>These options are only available is Open MPI / PRRTE were compiled with Fault Tolerance functionality enabled.</p> <ul> <li><b>--enable-recovery</b>: Enable recovery from process failure (Default = disabled)</li> <li><b>--max-restarts</b>: Max number of times to restart a failed process</li> <li><b>--disable-recovery</b>: Disable recovery (resets all recovery options to off)</li> <li><b>--continuous</b>: Job is to run until explicitly terminated</li> <li><b>--with-ft</b>: Specify the type(s) of error handling that the application will use.</li>
</ul><h3>Details of individual command line options</h3>
<p>The sections below offer more detail than the abbreviated lists, above.</p> <h3>The <b>--allow-run-as-root</b> option</h3>
<p>Allow execution as root <b>(STRONGLY DISCOURAGED)</b>.</p>
<p>Running as root exposes the user to potentially catastrophic file system corruption and damage — e.g., if the user accidentally points the root of the session directory to a system required point, this directory and all underlying elements will be deleted upon job completion, thereby rendering the system inoperable.</p>
<p>It is recognized that some environments (e.g., containers) may require operation as root, and that the user accepts the risks in those scenarios. Accordingly, one can override PRRTE’s run-as-root protection by providing one of the following:</p> <ul> <li>The <b>--allow-run-as-root</b> command line directive</li> <li>Adding <b>BOTH</b> of the following environmental parameters:</li>
</ul> <ul> <li><b>OMPI_ALLOW_RUN_AS_ROOT=1</b></li> <li><b>OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1</b></li>
</ul>
<p>Again, we recommend this only be done if absolutely necessary.</p> <h3>The <b>--bind-to</b> option</h3>
<p>By default, processes are bound to individual CPUs (either COREs or HWTHREADs, as defined by default or by user specification for the job). On nodes that are OVERSUBSCRIBEd (i.e., where the number of procs exceeds the number of assigned slots), the default is to not bind the processes.</p>
<p><b>Note:</b></p> <p>Processes from prior jobs that are already executing on a node are not “unbound” when a new job mapping results in the node becoming oversubscribed.</p><p>Binding is performed to the first available specified object type within the object where the process was mapped. In other words, binding can only be done to the mapped object or to a resource located beneath that object.</p>
<p>An object is considered completely consumed when the number of processes bound to it equals the number of CPUs within it. Unbound processes are not considered in this computation. Additional processes cannot be mapped to consumed objects unless the <b>OVERLOAD</b> qualifier is provided via the <b>--bind-to</b> command line option.</p>
<p>Note that directives and qualifiers are case-insensitive and can be shortened to the minimum number of characters to uniquely identify them. Thus, <b>L1CACHE</b> can be given as <b>l1cache</b> or simply as <b>L1</b>.</p>
<p>Supported binding directives include:</p> <ul> <li><b>NONE</b> does not bind the processes</li> <li><b>HWTHREAD</b> binds each process to a single hardware thread/ This requires that hwthreads be treated as independent CPUs (i.e., that either the <b>HWTCPUS</b> qualifier be provided to the <b>map-by</b> option or that <b>hwthreads</b> be designated as CPUs by default).</li> <li><b>CORE</b> binds each process to a single core. This can be done whether <b>hwthreads</b> or <b>cores</b> are being treated as independent CPUs provided that mapping is performed at the core or higher level.</li> <li><b>L1CACHE</b> binds each process to all the CPUs in an <b>L1</b> cache.</li> <li><b>L2CACHE</b> binds each process to all the CPUs in an <b>L2</b> cache</li> <li><b>L3CACHE</b> binds each process to all the CPUs in an <b>L3</b> cache</li> <li><b>NUMA</b> binds each process to all the CPUs in a <b>NUMA</b> region</li> <li><b>PACKAGE</b> binds each process to all the CPUs in a <b>PACKAGE</b></li>
</ul><p>Any directive can include qualifiers by adding a colon (:) and any combination of one or more of the following to the <b>--bind-to</b> option:</p> <ul> <li><b>OVERLOAD</b> indicates that objects can have more processes bound to them than CPUs within them</li> <li><b>IF-SUPPORTED</b> indicates that the job should continue to be launched and executed even if binding cannot be performed as requested.</li> <li><b>LIMIT=n</b> limits the number of processes bound to each eligible representative of the specified type to the given number. For example, speifying “–bind-to l3:limit=2” would direct PRRTE to bind ranks to the L3caches, limiting the number of processes bound to each l3cache to two - i.e., bind 2 processes to a given l3cache, and then move on to the next.</li>
</ul><p><b>Note:</b></p> <p>Directives and qualifiers are case-insensitive. <b>OVERLOAD</b> is the same as <b>overload</b>.</p><h3>The <b>--debug-daemons</b> option</h3>
<p>Debug daemon output enabled. This is a somewhat limited stream of information normally used to simply confirm that the daemons started. Includes leaving the output streams open.</p> <h3>The <b>--debug-daemons-file</b> option</h3>
<p>Debug daemon output is enabled and all output from the daemons is redirected into files with names of the form:</p> 
<pre>output-prted-&lt;daemon-nspace&gt;-&lt;nodename&gt;.log
</pre>
<p>These names avoid conflict on shared file systems. The files are located in the top-level session directory assigned to the DVM.</p> <h3>The <b>--display</b> option</h3>
<p>The <b>display</b> command line directive must be accompanied by a comma-delimited list of case-insensitive options indicating what information about the job and/or allocation is to be displayed. The full directive need not be provided — only enough characters are required to uniquely identify the directive. For example, <b>ALL</b> is sufficient to represent the <b>ALLOCATION</b> directive — while <b>MAP</b> can not be used to represent <b>MAP-DEVEL</b> (though <b>MAP-D</b> would suffice).</p>
<p>Supported values include:</p> <ul> <li><b>ALLOCATION</b> displays the detected hosts and slot assignments for this job</li> <li><b>BINDINGS</b> displays the resulting bindings applied to processes in this job</li> <li><b>MAP</b> displays the resulting locations assigned to processes in this job</li> <li><b>MAP-DEVEL</b> displays a more detailed report on the locations assigned to processes in this job that includes local and node ranks, assigned bindings, and other data</li> <li><b>TOPO=LIST</b> displays the topology of each node in the semicolon-delimited list that is allocated to the job</li> <li><b>CPUS[=LIST]</b> displays the available CPUs on the provided semicolon-delimited list of nodes (defaults to all nodes)</li>
</ul><p>The display command line directive can include qualifiers by adding a colon (<b>:</b>) and any combination of one or more of the following (delimited by colons):</p> <ul> <li><b>PARSEABLE</b> directs that the output be provided in a format that is easily parsed by machines. Note that <b>PARSABLE</b> is also accepted as a typical spelling for the qualifier.</li> <li><b>PHYSICAL</b> directs that the output of the <b>BINDINGS</b> option be displayed using physical (instead of logical) CPU IDs.</li>
</ul><p>Provided qualifiers will apply to <i>all</i> of the display directives unless noted.</p> <h3>The <b>--forward-signals</b> option</h3>
<p>Comma-delimited list of additional signals (names or integers) to forward to application processes (<b>none</b> = forward nothing). Signals provided by default include SIGTSTP, SIGUSR1, SIGUSR2, SIGABRT, SIGALRM, and SIGCONT.</p> <h3>The <b>--host</b> option</h3>
<p>Host syntax consists of a comma-delimited list of node names, each entry optionally containing a <b>:N</b> extension indicating the number of slots to assign to that entry:</p> 
<pre>--host node01:5,node02
</pre>
<p>In the absence of the slot extension, one slot will be assigned to the node. Duplicate entries are aggregated and the number of slots assigned to that node are summed together.</p>
<p><b>Note:</b></p> <p>A “slot” is the PRRTE term for an allocatable unit where we can launch a process. Thus, the number of slots equates to the maximum number of processes PRRTE may start on that node without oversubscribing it.</p><h3>The <b>--hostfile</b> option</h3>
<p>PRRTE supports several levels of user-specified host lists based on an established precedence order. Users can specify a default hostfile that contains a list of nodes to be used by the DVM. Only one default hostfile can be provided for a given DVM. In addition, users can specify a hostfile that contains a list of nodes to be used for a DVM, or can provide a comma-delimited list of nodes to be used for that DVM via the <b>--host</b> command line option.</p>
<p>The precedence order applied to these various options depends to some extent on the local environment. The following table illustrates how host and hostfile directives work together to define the set of hosts upon which a DVM will execute in the absence of a resource manager (RM):</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Default hostfile</td> <td style="border-right-style: solid;">host</td> <td style="border-right-style: solid;">hostfile</td> <td>Result</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">unset</td> <td>The DVN will consist solely of the local host where the DVM was started.</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">unset</td> <td>Host option defines resource list for the DVM.</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">set</td> <td>Hostfile option defines resource list for the DVM.</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">set</td> <td>Hostfile option defines resource list for the DVM, then host filters the list to define the final set of nodes to be used by the DVM</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">unset</td> <td style="border-right-style: solid;">unset</td> <td>Default hostfile defines resource list for the DVM</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">unset</td> <td>Default hostfile defines resource list for the DVM, then host filters the list to define the final set of nodes to be used by the DVM</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">set</td> <td style="border-right-style: solid;">set</td> <td>Default hostfile defines resource list for the DVM, then hostfile filters the list, and then host filters the list to define the final set of nodes to be used by the DVM</td> </tr>
</table><p>This changes somewhat in the presence of an RM as that entity specifies the initial allocation of nodes. In this case, the default hostfile, hostfile and host directives are all used to filter the RM’s specification so that a user can utilize different portions of the allocation for different DVMs. This is done according to the same precedence order as in the prior table, with the RM providing the initial pool of nodes.</p>
<p>Hostfiles (sometimes called “machine files”) are a combination of two things:</p> <dl> 
<dt>1.</dt> 
<dd>A listing of hosts on which to launch processes.</dd> 
<dt>2.</dt> 
<dd>Optionally, limit the number of processes which can be launched on each host.</dd>
</dl><p>Hostfile syntax consists of one node name on each line, optionally including a designated number of “slots”:</p> 
<pre># This is a comment line, and will be ignored
node01  slots=10
node13  slots=5
node15
node16
node17  slots=3
...
</pre>
<p>Blank lines and lines beginning with a <b>#</b> are ignored.</p>
<p>A “slot” is the PRRTE term for an allocatable unit where we can launch a process. See the section on definition of the term <b>slot</b> for a longer description of slots.</p>
<p>In the absence of the <b>slot</b> parameter, PRRTE will assign either the number of slots to be the number of CPUs detected on the node or the resource manager-assigned value if operating in the presence of an RM.</p>
<p><b>Important:</b></p> <p>If using a resource manager, the user-specified number of slots is capped by the RM-assigned value.</p><h3>The <b>--leave-session-attached</b> option</h3>
<p>Do not discard stdout/stderr of remote PRRTE daemons. The primary use for this option is to ensure that the daemon output streams (i.e., stdout and stderr) remain open after launch, thus allowing the user to see any daemon-generated error messages. Otherwise, the daemon will “daemonize” itself upon launch, thereby closing its output streams.</p> <h3>The <b>--map-by</b> option</h3>
<p>Processes are mapped based on one of the following directives as applied at the job level:</p> <ul> <li><b>SLOT</b> assigns procs to each node up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>HWTHREAD</b> assigns a proc to each hardware thread on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>CORE</b> (default) assigns a proc to each core on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>L1CACHE</b> assigns a proc to each L1 cache on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>L2CACHE</b> assigns a proc to each L2 cache on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>L3CACHE</b> assigns a proc to each L3 cache on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>NUMA</b> assigns a proc to each NUMA region on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>PACKAGE</b> assigns a proc to each package on a node in a round-robin manner up to the number of available slots on that node before moving to the next node in the allocation</li> <li><b>NODE</b> assigns processes in a round-robin fashion to all nodes in the allocation, with the number assigned to each node capped by the number of available slots on that node</li> <li><b>SEQ</b> (often accompanied by the file=&lt;path&gt; qualifier) assigns one process to each node specified in the file. The sequential file is to contain an entry for each desired process, one per line of the file.</li> <li><b>PPR:N</b>:resource maps N procs to each instance of the specified resource type in the allocation</li> <li><b>RANKFILE</b> (often accompanied by the file=&lt;path&gt; qualifier) assigns one process to the node/resource specified in each entry of the file, one per line of the file.</li> <li><b>PE-LIST=a,b</b> assigns procs to each node in the allocation based on the ORDERED qualifier. The list is comprised of comma-delimited ranges of CPUs to use for this job. If the ORDERED qualifier is not provided, then each node will be assigned procs up to the number of available slots, capped by the availability of the specified CPUs. If ORDERED is given, then one proc will be assigned to each of the specified CPUs, if available, capped by the number of slots on each node and the total number of specified processes. Providing the OVERLOAD qualifier to the “bind-to” option removes the check on availability of the CPU in both cases.</li>
</ul><p>Any directive can include qualifiers by adding a colon (<b>:</b>) and any combination of one or more of the following (delimited by colons) to the <b>--map-by</b> option (except where noted):</p> <ul> <li><b>PE=n</b> bind n CPUs to each process (can not be used in combination with rankfile or pe-list directives)</li> <li><b>SPAN</b> load balance the processes across the allocation by treating the allocation as a single “super-node” (can not be used in combination with <b>slot</b>, <b>node</b>, <b>seq</b>, <b>ppr</b>, <b>rankfile</b>, or <b>pe-list</b> directives)</li> <li><b>OVERSUBSCRIBE</b> allow more processes on a node than processing elements</li> <li><b>NOOVERSUBSCRIBE</b> means <b>!OVERSUBSCRIBE</b></li> <li><b>NOLOCAL</b> do not launch processes on the same node as <b>prun</b></li> <li><b>HWTCPUS</b> use hardware threads as CPU slots</li> <li><b>CORECPUS</b> use cores as CPU slots (default)</li> <li><b>INHERIT</b> indicates that a child job (i.e., one spawned from within an application) shall inherit the placement policies of the parent job that spawned it.</li> <li><b>NOINHERIT</b> means <b>`!INHERIT</b></li> <li><b>FILE=&lt;path&gt;</b> (path to file containing sequential or rankfile entries).</li> <li><b>ORDERED</b> only applies to the <b>PE-LIST</b> option to indicate that procs are to be bound to each of the specified CPUs in the order in which they are assigned (i.e., the first proc on a node shall be bound to the first CPU in the list, the second proc shall be bound to the second CPU, etc.)</li>
</ul><p><b>Note:</b></p> <p>Directives and qualifiers are case-insensitive and can be shortened to the minimum number of characters to uniquely identify them. Thus, <b>L1CACHE</b> can be given as <b>l1cache</b> or simply as <b>L1</b>.</p><p>The type of CPU (core vs hwthread) used in the mapping algorithm is determined as follows:</p> <ul> <li>by user directive on the command line via the HWTCPUS qualifier to the <b>--map-by</b> directive</li> <li>by setting the <b>rmaps_default_mapping_policy</b> MCA parameter to include the <b>HWTCPUS</b> qualifier. This parameter sets the default value for a PRRTE DVM — qualifiers are carried across to DVM jobs started via <b>prun</b> unless overridden by the user’s command line</li> <li>defaults to CORE in topologies where core CPUs are defined, and to hwthreads otherwise.</li>
</ul><p>If your application uses threads, then you probably want to ensure that you are either not bound at all (by specifying <b>--bind-to none</b>), or bound to multiple cores using an appropriate binding level or specific number of processing elements per application process via the <b>PE=#</b> qualifier to the <b>--map-by</b> command line directive.</p>
<p>A more detailed description of the mapping, ranking, and binding procedure can be obtained via the <b>--help placement</b> option.</p> <h3>The <b>--output</b> option</h3>
<p>The <b>output</b> command line directive must be accompanied by a comma-delimited list of case-insensitive options that control how output is generated. The full directive need not be provided — only enough characters are required to uniquely identify the directive. For example, <b>MERGE</b> is sufficient to represent the <b>MERGE-STDERR-TO-STDOUT</b> directive — while <b>TAG</b> can not be used to represent <b>TAG-DETAILED</b> (though <b>TAG-D</b> would suffice).</p>
<p>Supported values include:</p> <ul> <li><b>TAG</b> marks each output line with the <b>[job,rank]&lt;stream&gt;:</b> of the process that generated it</li> <li><b>TAG-DETAILED</b> marks each output line with a detailed annotation containing <b>[namespace,rank][hostname:pid]&lt;stream&gt;:</b> of the process that generated it</li> <li><b>TAG-FULLNAME</b> marks each output line with the <b>[namespace,rank]&lt;stream&gt;:</b> of the process that generated it</li> <li><b>TAG-FULLNAME</b> marks each output line with the <b>[namespace,rank]&lt;stream&gt;:</b> of the process that generated it</li> <li><b>TIMESTAMP</b> prefixes each output line with a <b>[datetime]&lt;stream&gt;:</b> stamp. Note that the timestamp will be the time when the line is output by the DVM and not the time when the source output it</li> <li><b>XML</b> provides all output in a pseudo-XML format <b>MERGE-STDERR-TO-STDOUT</b> merges stderr into stdout</li> <li><b>DIR=DIRNAME</b> redirects output from application processes into <b>DIRNAME/job/rank/std[out,err,diag]</b>. The provided name will be converted to an absolute path</li> <li><b>FILE=FILENAME</b> redirects output from application processes into <b>filename.rank.</b> The provided name will be converted to an absolute path</li>
</ul><p>Supported qualifiers include <b>NOCOPY</b> (do not copy the output to the stdout/err streams), and <b>RAW</b> (do not buffer the output into complete lines, but instead output it as it is received).</p> <h3>The <b>--pmixmca</b> option</h3>
<p>Pass a PMIx MCA parameter</p>
<p>Syntax: <b>--pmixmca &lt;key&gt; &lt;value&gt;</b>, where <b>key</b> is the parameter name and <b>value</b> is the parameter value.</p> <h3>The <b>--prefix</b> option</h3>
<p>Prefix to be used to look for PRRTE executables. PRRTE automatically sets the prefix for remote daemons if it was either configured with the <b>--enable-prte-prefix-by-default</b> option OR prte itself was executed with an absolute path to the prte command. This option overrides those settings, if present, and forces use of the provided path.</p> <h3>The <b>--pmix-prefix</b> option</h3>
<p>Prefix to be used by a PRRTE executable to look for its PMIx installation on remote nodes. This is the location of the top-level directory for the installation. If the installation has not been moved, it would be the value given to “–prefix” when the installation was configured.</p>
<p>Note that PRRTE cannot determine the exact name of the library subdirectory under this location. For example, some systems will call it “lib” while others call it “lib64”. Accordingly, PRRTE will use the library subdirectory name of the PMIx installation used to build PRRTE.</p> <h3>The <b>--app-prefix</b> option</h3>
<p>Prefix to be used by an app to look for its PMIx installation on remote nodes. This is the location of the top-level directory for the installation. If the installation has not been moved, it would be the value given to “–prefix” when the installation was configured.</p>
<p>Note that PRRTE cannot determine the exact name of the library subdirectory under this location. For example, some systems will call it “lib” while others call it “lib64”. Accordingly, PRRTE will use the library subdirectory name of the PMIx installation used to build PRRTE.</p>
<p>In the absence of providing an application-specific prefix, the PMIx prefix (if given) used by PRRTE’s own executables will be applied unless the “–no-app-prefix” directive is given.</p> <h3>The <b>--no-app-prefix</b> option</h3>
<p>Do not apply any prefix to this application. This is needed when a default PMIx prefix has been given to PRRTE, but the application has been built against a PMIx library that (a) is different from the one used by PRRTE, and (b) was not moved. Otherwise, PRRTE will apply its default prefix to the application.</p> <h3>The <b>--prtemca</b> option</h3>
<p>Pass a PRRTE MCA parameter.</p>
<p>Syntax: <b>--prtemca &lt;key&gt; &lt;value&gt;</b>, where <b>key</b> is the parameter name and <b>value</b> is the parameter value.</p> <h3>The <b>--noprefix</b> option</h3>
<p>Disable automatic <b>--prefix</b> behavior. PRRTE automatically sets the prefix for remote daemons if it was either configured with the <b>--enable-prte-prefix-by-default</b> option OR prte itself was executed with an absolute path to the <b>prte</b> command. This option disables that behavior.</p> <h3>The <b>--rank-by</b> option</h3>
<p>PRRTE automatically ranks processes for each job starting from zero. Regardless of the algorithm used, rank assignments span applications in the same job — i.e., a command line of</p> 
<pre>-n 3 app1 : -n 2 app2
</pre>
<p>will result in <b>app1</b> having three processes ranked 0-2 and <b>app2</b> having two processes ranked 3-4.</p>
<p>By default, process ranks are assigned in accordance with the mapping directive — e.g., jobs that are mapped by-node will have the process ranks assigned round-robin on a per-node basis. However, users can override the default by specifying any of the following directives using the <b>--rank-by</b> command line option:</p> <ul> <li><b>SLOT</b> assigns ranks to each process on a node in the order in which the mapper assigned them. This is the default behavior, but is provided as an explicit option to allow users to override any alternative default specified in the environment. When mapping to a specific resource type, procs assigned to a given instance of that resource on a node will be ranked on a per-resource basis on that node before moving to the next node.</li> <li><b>NODE</b> assigns ranks round-robin on a per-node basis</li> <li><b>FILL</b> assigns ranks to procs mapped to a particular resource type on each node, filling all ranks on that resource before moving to the next resource on that node. For example, procs mapped by <b>L1cache</b> would have all procs on the first <b>L1cache</b> ranked sequentially before moving to the second <b>L1cache</b> on the node. Once all procs on the node have been ranked, ranking would continue on the next node.</li> <li><b>SPAN</b> assigns ranks round-robin to procs mapped to a particular resource type, treating the collection of resource instances spanning the entire allocation as a single “super node” before looping around for the next pass. Thus, ranking would begin with the first proc on the first <b>L1cache</b> on the first node, then the next rank would be assigned to the first proc on the second <b>L1cache</b> on that node, proceeding across until the first proc had been ranked on all <b>L1cache</b> used by the job before circling around to rank the second proc on each object.</li>
</ul><p>The <b>rank-by</b> command line option has no qualifiers.</p>
<p><b>Note:</b></p> <p>Directives are case-insensitive. <b>SPAN</b> is the same as <b>span</b>.</p><p>A more detailed description of the mapping, ranking, and binding procedure can be obtained via the <b>--help placement</b> option.</p> <h3>The <b>--runtime-options</b> option</h3>
<p>The <b>--runtime-options</b> command line directive must be accompanied by a comma-delimited list of case-insensitive options that control the runtime behavior of the job. The full directive need not be provided — only enough characters are required to uniquely identify the directive.</p>
<p>Runtime options are typically <b>true</b> or <b>false</b>, though this is not a requirement on developers. Since the value of each option may need to be set (e.g., to override a default set by MCA parameter), the syntax of the command line directive includes the use of an <b>=</b> character to allow inclusion of a value for the option. For example, one can set the <b>ABORT-NONZERO-STATUS</b> option to <b>true</b> by specifying it as <b>ABORT-NONZERO-STATUS=1</b>. Note that boolean options can be set to <b>true</b> using a non-zero integer or a case-insensitive string of the word <b>true</b>. For the latter representation, the user need only provide at least the <b>T</b> character. The same policy applies to setting a boolean option to <b>false</b>.</p>
<p>Note that a boolean option will default to <b>true</b> if provided without a value. Thus, <b>--runtime-options abort-nonzero</b> is sufficient to set the <b>ABORT-NONZERO-STATUS</b> option to <b>true</b>.</p>
<p>Supported values include:</p> <ul> <li><b>ERROR-NONZERO-STATUS[=(bool)]</b>: if set to false, this directs the runtime to treat a process that exits with non-zero status as a normal termination. If set to true, the runtime will consider such an occurrence as an error termination and take appropriate action — i.e., the job will be terminated unless a runtime option directs otherwise. This option defaults to a true value if the option is given without a value.</li> <li><b>DONOTLAUNCH</b>: directs the runtime to map but not launch the specified job. This is provided to help explore possible process placement patterns before actually starting execution. No value need be passed as this is not an option that can be set by default in PRRTE.</li> <li><b>SHOW-PROGRESS[=(bool)]</b>: requests that the runtime provide progress reports on its startup procedure — i.e., the launch of its daemons in support of a job. This is typically used to debug DVM startup on large systems. This option defaults to a true value if the option is given without a value.</li> <li><b>NOTIFYERRORS[=(bool)]</b>: if set to true, requests that the runtime provide a PMIx event whenever a job encounters an error — e.g., a process fails. The event is to be delivered to each remaining process in the job. This option defaults to a true value if the option is given without a value. See <b>--help</b> <b>notifications</b> for more detail as to the PMIx event codes available for capturing failure events.</li> <li><b>RECOVERABLE[=(bool)]</b>: if set to true, this indicates that the application wishes to consider the job as recoverable — i.e., the application is assuming responsibility for recovering from any process failure. This could include application-driven spawn of a substitute process or internal compensation for the missing process. This option defaults to a true value if the option is given without a value.</li> <li><b>AUTORESTART[=(bool)]</b>: if set to true, this requests that the runtime automatically restart failed processes up to “max restarts” number of times. This option defaults to a true value if the option is given without a value.</li> <li><b>CONTINUOUS[=(bool)]</b>: if set to true, this informs the runtime that the processes in this job are to run until explicitly terminated. Processes that fail are to be automatically restarted up to “max restarts” number of times. Notification of process failure is to be delivered to all processes in the application. This is the equivalent of specifying <b>RECOVERABLE</b>, <b>NOTIFYERRORS</b>, and <b>AUTORESTART</b> options except that the runtime, not the application, assumes responsibility for process recovery. This option defaults to a true value if the option is given without a value.</li> <li><b>MAX-RESTARTS=&lt;int&gt;</b>: indicates the maximum number of times a given process is to be restarted. This can be set at the application or job level (which will then apply to all applications in that job).</li> <li><b>EXEC-AGENT=&lt;path&gt;</b> indicates the executable that shall be used to start an application process. The resulting command for starting an application process will be <b>&lt;path&gt; app &lt;app-argv&gt;</b>. The path may contain its own command line arguments.</li> <li><b>DEFAULT-EXEC-AGENT</b>: directs the runtime to use the system default exec agent to start an application process. No value need be passed as this is not an option that can be set by default in PRRTE.</li> <li><b>OUTPUT-PROCTABLE[(=channel)]</b>: directs the runtime to report the convential debugger process table (includes PID and host location of each process in the application). Output is directed to stdout if the channel is <b>-</b>, stderr if <b>+</b>, or into the specified file otherwise. If no channel is specified, output will be directed to stdout.</li> <li><b>STOP-ON-EXEC</b>: directs the runtime to stop the application process(es) immediately upon exec’ing them. The directive will apply to all processes in the job.</li> <li><b>STOP-IN-INIT</b>: indicates that the runtime should direct the application process(es) to stop in <b>PMIx_Init()</b>. The directive will apply to all processes in the job.</li> <li><b>STOP-IN-APP</b>: indicates that the runtime should direct application processes to stop at some application-defined place and notify they are ready-to-debug. The directive will apply to all processes in the job.</li> <li><b>TIMEOUT=&lt;string&gt;</b>: directs the runtime to terminate the job after it has executed for the specified time. Time is specified in colon-delimited format — e.g., <b>01:20:13:05</b> to indicate 1 day, 20 hours, 13 minutes and 5 seconds. Time specified without colons will be assumed to have been given in seconds.</li> <li><b>SPAWN-TIMEOUT=&lt;string&gt;</b>: directs the runtime to terminate the job if job launch is not completed within the specified time. Time is specified in colon-delimited format — e.g., <b>01:20:13:05</b> to indicate 1 day, 20 hours, 13 minutes and 5 seconds. Time specified without colons will be assumed to have been given in seconds.</li> <li><b>REPORT-STATE-ON-TIMEOUT[(=bool)]</b>: directs the runtime to provide a detailed report on job and application process state upon job timeout. This option defaults to a true value if the option is given without a value.</li> <li><b>GET-STACK-TRACES[(=bool)]</b>: requests that the runtime provide stack traces on all application processes still executing upon timeout. This option defaults to a true value if the option is given without a value.</li> <li><b>REPORT-CHILD-JOBS-SEPARATELY[(=bool)]</b>: directs the runtime to report the exit status of any child jobs spawned by the primary job separately. If false, then the final exit status reported will be zero if the primary job and all spawned jobs exit normally, or the first non-zero status returned by either primary or child jobs. This option defaults to a true value if the option is given without a value.</li> <li><b>AGGREGATE-HELP-MESSAGES[(=bool)]</b>: directs the runtime to aggregate help messages, reporting each unique help message once accompanied by the number of processes that reported it. This option defaults to a true value if the option is given without a value.</li> <li><b>FWD-ENVIRONMENT[(=bool)]</b>: directs the runtime to forward the entire local environment in support of the application. This option defaults to a true value if the option is given without a value.</li>
</ul><p>The <b>--runtime-options</b> command line option has no qualifiers.</p>
<p><b>Note:</b></p> <p>Directives are case-insensitive. <b>FWD-ENVIRONMENT</b> is the same as <b>fwd-environment</b>.</p><h3>The <b>--stream-buffering</b> option</h3>
<p>Adjust buffering for stdout/stderr. Allowable values:</p> <ul> <li>0: unbuffered</li> <li>1: line buffered</li> <li>2: fully buffered</li>
</ul><h3>The <b>--tune</b> option</h3>
<p>Comma-delimited list of one or more files containing PRRTE and PMIx MCA params for tuning DVM and/or application operations. Parameters in the file will be treated as <i>generic</i> parameters and subject to the translation rules/uncertainties. See <b>--help mca</b> for more information.</p>
<p>Syntax in the file is:</p> 
<pre>param = value
</pre>
<p>with one parameter and its associated value per line. Empty lines and lines beginning with the <b>#</b> character are ignored, as is any whitespace around the <b>=</b> character.</p> <h3>The <b>--uniform-nodes</b> option</h3>
<p>The <b>uniform-nodes</b> command line directive is used to indicate that the allocated nodes should be treated as having only one topology, so optimize the launch for that scenario. This includes ensuring that all CPU allocations are the same on each node, that each node contains the same number of devices and topological layers, etc.</p>
<p><b>Note:</b></p> <p>The runtime does not currently support mixes of chips with different endianness</p><h3>The <b>-x</b> option</h3>
<p>Export an environment variable, optionally specifying a value. For example:</p> <ul> <li><b>-x foo</b> exports the environment variable <b>foo</b> and takes its value from the current environment.</li> <li><b>-x foo=bar</b> exports the environment variable name <b>foo</b> and sets its value to <b>bar</b> in the started processes.</li> <li><b>-x foo*</b> exports all current environmental variables starting with <b>foo</b>.</li>
</ul><h3>The <b>--set-env</b> option</h3>
<p>Set the named environmental variable to the specified value. This will overwrite the existing value, if it exists. Equivalent to the “-x foo=val” option</p> <h3>The <b>--unset-env</b> option</h3>
<p>Unset the named environmental variable. Note <b>--unset-env foo*</b> unsets all current environmental variables starting with “foo”</p> <h3>The <b>--prepend-env</b> option</h3>
<p>Prepend the named environment variable with the given value. The “[c]” must be appended to the name to specify the separator to be used when appending the value.</p>
<p>Example: <b>--prepend-envar LD_LIBRARY_PATH[:] foo/lib</b> will result in:</p>
<p><b>LD_LIBRARY_PATH=foo/lib:$LD_LIBRARY_PATH</b></p> <h3>The <b>--append-env</b> option</h3>
<p>Append the named environment variable with the given value. The “[c]” must be appended to the name to specify the separator to be used when appending the value.</p>
<p>Example: <b>--append-envar LD_LIBRARY_PATH[:] foo/lib</b> will result in:</p>
<p><b>LD_LIBRARY_PATH=$LD_LIBRARY_PATH:foo/lib</b></p> <h3>Deprecated command line options</h3>
<p>The following command line options are deprecated, and should generally not be used. They may be removed in a future release of Open MPI.</p> <h3>The <b>--bind-to-core</b> option</h3>
<p>Bind each process to its own core.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--bind-to core</b>.</p> </dd>
</dl>
<h3>The <b>--display-allocation</b> option</h3>
<p>Display the allocation being used by this job.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--display alloc</b>.</p> </dd>
</dl>
<h3>The <b>--display-devel-allocation</b> option</h3>
<p>Display a detailed list (mostly intended for developers) of the allocation being used by this job.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--display alloc-devel</b>.</p> </dd>
</dl>
<h3>The <b>--display-devel-map</b> option</h3>
<p>Display a detailed process map (mostly intended for developers) just before launch.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--display map-devel</b>.</p> </dd>
</dl>
<h3>The <b>--display-map</b> option</h3>
<p>Display the process map just before launch.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--display map</b>.</p> </dd>
</dl>
<h3>The <b>--display-topo</b> option</h3>
<p>Display the topology as part of the process map (mostly intended for developers) just before launch.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--display topo</b>.</p> </dd>
</dl>
<h3>The <b>--gmca</b> option</h3>
<p>Syntax: <b>--gmca &lt;key&gt; &lt;value&gt;</b>, where <b>key</b> is the parameter name and <b>value</b> is the parameter value. The <b>g</b> prefix indicates that this parameter is “global”, and to be applied to <i>all</i> application contexts — not just the one in which the directive appears.</p>
<p>Pass generic MCA parameters — i.e., parameters whose project affiliation must be determined by PRRTE based on matching the name of the parameter with defined values from various projects that PRRTE knows about.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This translation can be incomplete (e.g., if known project adds or changes parameters) — thus, it is strongly recommended that users use project-specific parameters such as <b>--gprtemca</b> or <b>--gpmixmca</b>.</p> </dd>
</dl>
<h3>The <b>--mca</b> option</h3>
<p>Syntax: <b>--mca &lt;key&gt; &lt;value&gt;</b>, where <b>key</b> is the parameter name and <b>value</b> is the parameter value.</p>
<p>Pass generic MCA parameters — i.e., parameters whose project affiliation must be determined by PRRTE based on matching the name of the parameter with defined values from various projects that PRRTE knows about.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This translation can be incomplete (e.g., if a project adds or changes parameters) — thus, it is strongly recommended that users use project-specific parameters such as <b>--prtemca</b> or <b>--pmixmca</b>.</p> </dd>
</dl>
<h3>The <b>--merge-stderr-to-stdout</b> option</h3>
<p>Merge stderr to stdout for each process.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--output merge</b></p> </dd>
</dl>
<h3>The <b>--output-directory</b> option</h3>
<p>Redirect output from application processes into <b>filename/job/rank/std[out,err,diag]</b>. A relative path value will be converted to an absolute path. The directory name may include a colon followed by a comma-delimited list of optional case-insensitive directives. Supported directives currently include <b>NOJOBID</b> (do not include a job-id directory level) and <b>NOCOPY</b> (do not copy the output to the stdout/err streams).</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--output dir=&lt;path&gt;</b>.</p> </dd>
</dl>
<h3>The <b>--output-filename</b> option</h3>
<p>Redirect output from application processes into <b>filename.rank</b>. A relative path value will be converted to an absolute path. The directory name may include a colon followed by a comma-delimited list of optional case-insensitive directives. Supported directives currently include <b>NOCOPY</b> (do not copy the output to the stdout/err streams).</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--output file=&lt;path&gt;</b></p> </dd>
</dl>
<h3>The <b>--report-bindings</b> option</h3>
<p>Display process bindings to stderr.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--display bindings</b>.</p> </dd>
</dl>
<h3>The <b>--tag-output</b> option</h3>
<p>Tag all output with <b>[job,rank]</b>.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--output</b>.</p> </dd>
</dl>
<h3>The <b>--timestamp-output</b> option</h3>
<p>Timestamp all application process output.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--output timestamp</b>.</p> </dd>
</dl>
<h3>The <b>--xml</b> option</h3>
<p>Provide all output in XML format.</p> <dl> 
<dt>Deprecated</dt> 
<dd> <p>This option is deprecated. Please use <b>--output</b>.</p> </dd>
</dl>
<h2>OPTIONS (OLD / HARD-CODED CONTENT — TO BE AUDITED</h2> <dl> 
<dt>This is old content</dt> 
<dd> <p>This is the old section of manually hard-coded content. It should probably be read / audited and see what we want to keep and what we want to discard.</p> <p>Feel free to refer to &lt;https://docs.prrte.org/&gt; rather than replicating content here (e.g., for the definition of a slot and other things).</p> </dd>
</dl>
<p>mpirun will send the name of the directory where it was invoked on the local node to each of the remote nodes, and attempt to change to that directory. See the “Current Working Directory” section below for further details.</p> <ul> <li><b>&lt;program&gt;</b>: The program executable. This is identified as the first non-recognized argument to mpirun.</li> <li><b>&lt;args&gt;</b>: Pass these run-time arguments to every new process. These must always be the last arguments to mpirun. If an app context file is used, <b>&lt;args&gt;</b> will be ignored.</li> <li><b>-h</b>, <b>--help</b>: Display help for this command</li> <li><b>-q</b>, <b>--quiet</b>: Suppress informative messages from orterun during application execution.</li> <li><b>-v</b>, <b>--verbose</b>:` Be verbose</li> <li><b>-V</b>, <b>--version</b>: Print version number. If no other arguments are given, this will also cause orterun to exit.</li> <li><b>-N &lt;num&gt;</b>: Launch num processes per node on all allocated nodes (synonym for <b>--npernode</b>).</li> <li><b>--display-map</b>: Display a table showing the mapped location of each process prior to launch.</li> <li><b>--display-allocation</b>: Display the detected resource allocation.</li> <li><b>--output-proctable</b>: Output the debugger proctable after launch.</li> <li><b>--dvm</b>: Create a persistent distributed virtual machine (DVM).</li> <li><b>--max-vm-size &lt;size&gt;</b>: Number of daemons to start.</li>
</ul><p>Use one of the following options to specify which hosts (nodes) of the cluster to run on. Note that as of the start of the v1.8 release, mpirun will launch a daemon onto each host in the allocation (as modified by the following options) at the very beginning of execution, regardless of whether or not application processes will eventually be mapped to execute there. This is done to allow collection of hardware topology information from the remote nodes, thus allowing us to map processes against known topology. However, it is a change from the behavior in prior releases where daemons were only launched after mapping was complete, and thus only occurred on nodes where application processes would actually be executing.</p> <ul> <li><b>-H</b>, <b>--host &lt;host1,host2,...,hostN&gt;</b>: list of hosts on which to invoke processes.</li> <li><b>--hostfile &lt;hostfile&gt;</b>: Provide a hostfile to use.</li> <li><b>--default-hostfile &lt;hostfile&gt;</b>: Provide a default hostfile.</li> <li><b>--machinefile &lt;machinefile&gt;</b>: Synonym for <b>--hostfile</b>.</li> <li><b>--cpu-set &lt;list&gt;</b>: Restrict launched processes to the specified logical CPUs on each node (comma-separated list). Note that the binding options will still apply within the specified envelope — e.g., you can elect to bind each process to only one CPU within the specified CPU set.</li>
</ul><p>The following options specify the number of processes to launch. Note that none of the options imply a particular binding policy — e.g., requesting N processes for each package does not imply that the processes will be bound to the package.</p> <dl> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--n</b>, <b>-c</b>, <b>-np &lt;#&gt;</b>: Run this many copies of the program on the given nodes. This option indicates that the specified file is an executable program and not an application context. If no value is provided for the number of copies to execute (i.e., neither the <b>-n</b> nor its synonyms are provided on the command line), Open MPI will automatically execute a copy of the program on each process slot (see PRRTE’s definition of “slot” &lt;https://docs.prrte.org/en/latest/placement/overview.html#definition-of-slot&gt; for description of a “process slot”). This feature, however, can only be used in the SPMD model and will return an error (without beginning execution of the application) otherwise. <p><b>Note:</b></p> </dd>
</dl> <p>The <b>-n</b> option is the preferred option to be used to specify the number of copies of the program to be executed, but the alternate options are also accepted.</p><ul> <li><b>--map-by ppr:N:&lt;object&gt;</b>: Launch N times the number of objects of the specified type on each node.</li> <li><b>--npersocket</b>: On each node, launch this many processes times the number of processor sockets on the node. The -npersocket option also turns on the <b>--bind-to-socket</b> option. (deprecated in favor of <b>--map-by ppr:n:package</b>)</li> <li><b>--npernode</b>: On each node, launch this many processes. (deprecated in favor of <b>--map-by ppr:n:node</b>).</li> <li><b>--pernode</b>: On each node, launch one process — equivalent to <b>--npernode 1</b>. (deprecated in favor of <b>--map-by ppr:1:node</b>)</li>
</ul><p>To map processes:</p> <dl> 
<dt>•</dt> 
<dd><b>--map-by &lt;object&gt;</b>: Map to the specified object, defaults to <b>package</b>. Supported options include <b>slot</b>, <b>hwthread</b>, <b>core</b>, <b>L1cache</b>, <b>L2cache</b>, <b>L3cache</b>, <b>package</b>, <b>numa</b>, <b>node</b>, <b>seq</b>, <b>rankfile</b>, <b>pe-list=#</b>, and <b>ppr</b>. Any object can include modifiers by adding a <b>:</b> and any combination of the following:</dd>
</dl> <ul> <li><b>pe=n</b>: bind <b>n</b> processing elements to each proc</li> <li><b>span</b>: load balance the processes across the allocation</li> <li><b>oversubscribe</b>: allow more processes on a node than processing elements</li> <li><b>nooversubscribe</b>: do <i>not</i> allow more processes on a node than processing elements (default)</li> <li><b>nolocal</b>: do not place processes on the same host as the <b>mpirun</b> process</li> <li><b>hwtcpus</b>: use hardware threads as CPU slots for mapping</li> <li><b>corecpus</b>: use processor cores as CPU slots for mapping (default)</li> <li><b>file=filename</b>: used with <b>rankfile</b>; use <b>filename</b> to specify the file to use</li> <li><b>ordered</b>: used with <b>pe-list</b> to bind each process to one of the specified processing elements</li>
</ul>
<p><b>Note:</b></p> <p><b>socket</b> is also accepted as an alias for <b>package</b>.</p><ul> <li><b>--bycore</b>: Map processes by core (deprecated in favor of <b>--map-by core</b>).</li> <li><b>--byslot</b>: Map and rank processes round-robin by slot (deprecated in favor of <b>--map-by slot</b>).</li> <li><b>--nolocal</b>: Do not run any copies of the launched application on the same node as orterun is running. This option will override listing the localhost with <b>--host</b> or any other host-specifying mechanism. Alias for <b>--map-by :nolocal</b>.</li> <li><b>--nooversubscribe</b>: Do not oversubscribe any nodes; error (without starting any processes) if the requested number of processes would cause oversubscription. This option implicitly sets “max_slots” equal to the “slots” value for each node. (Enabled by default). Alias for <b>--map-by :nooversubscribe</b>.</li> <li><b>--oversubscribe</b>: Nodes are allowed to be oversubscribed, even on a managed system, and overloading of processing elements. Alias for <b>--map-by :oversubscribe</b>.</li> <li><b>--bynode</b>: Launch processes one per node, cycling by node in a round-robin fashion. This spreads processes evenly among nodes and assigns <b>MPI_COMM_WORLD</b> ranks in a round-robin, “by node” manner. (deprecated in favor of <b>--map-by node</b>)</li> <li><b>--cpu-list &lt;cpus&gt;</b>: Comma-delimited list of processor IDs to which to bind processes [default=``NULL``]. Processor IDs are interpreted as hwloc logical core IDs. <p><b>Note:</b></p> </li>
</ul> <p>You can run Run the hwloc <b><a href="/docs/linux/man/1-lstopo/">lstopo</a>(1)</b> command to see a list of available cores and their logical IDs.</p><p>To order processes’ ranks in <b>MPI_COMM_WORLD</b>:</p> <dl> 
<dt>•</dt> 
<dd><b>--rank-by &lt;mode&gt;</b>: Rank in round-robin fashion according to the specified mode, defaults to slot. Supported options include <b>slot</b>, <b>node</b>, <b>fill</b>, and <b>span</b>.</dd>
</dl><p>For process binding:</p> <ul> <li><b>--bind-to &lt;object&gt;</b>: Bind processes to the specified object, defaults to <b>core</b>. Supported options include <b>slot</b>, <b>hwthread</b>, <b>core</b>, <b>l1cache</b>, <b>l2cache</b>, <b>l3cache</b>, <b>package</b>, <b>numa</b>, and <b>none</b>.</li> <li><b>--cpus-per-proc</b>: Bind each process to the specified number of cpus. (deprecated in favor of <b>--map-by &lt;obj&gt;:PE=n</b>)</li> <li><b>--cpus-per-rank</b>: Alias for <b>--cpus-per-proc</b>. (deprecated in favor of <b>--map-by &lt;obj&gt;:PE=n</b>)</li> <li><b>--bind-to-core</b> Bind processes to cores (deprecated in favor of <b>--bind-to core</b>)</li> <li><b>--bind-to-socket</b>: Bind processes to processor sockets (deprecated in favor of <b>--bind-to package</b>)</li> <li><b>--report-bindings</b>: Report any bindings for launched processes.</li>
</ul><p>For rankfiles:</p> <dl> 
<dt>•</dt> 
<dd><b>--rankfile &lt;rankfile&gt;</b>: Provide a rankfile file. (deprecated in favor of <b>--map-by rankfile:file=FILE</b>)</dd>
</dl><p>To manage standard I/O:</p> <ul> <li><b>--output-filename &lt;filename&gt;</b>: Redirect the stdout, stderr, and stddiag of all processes to a process-unique version of the specified filename. Any directories in the filename will automatically be created. Each output file will consist of <b>filename.id</b>, where the <b>id</b> will be the processes’ rank in <b>MPI_COMM_WORLD</b>, left-filled with zero’s for correct ordering in listings. A relative path value will be converted to an absolute path based on the cwd where mpirun is executed. Note that this will not work on environments where the file system on compute nodes differs from that where <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1) is executed.</li> <li><b>--stdin &lt;rank&gt;</b>: The <b>MPI_COMM_WORLD</b> rank of the process that is to receive stdin. The default is to forward stdin to <b>MPI_COMM_WORLD</b> rank 0, but this option can be used to forward stdin to any process. It is also acceptable to specify none, indicating that no processes are to receive stdin.</li> <li><b>--merge-stderr-to-stdout</b>: Merge stderr to stdout for each process.</li> <li><b>--tag-output</b>: Tag each line of output to stdout, stderr, and stddiag with <b>[jobid, MCW_rank]&lt;stdxxx&gt;</b> indicating the process jobid and <b>MPI_COMM_WORLD</b> rank of the process that generated the output, and the channel which generated it.</li> <li><b>--timestamp-output</b>: Timestamp each line of output to stdout, stderr, and stddiag.</li> <li><b>--xml</b>: Provide all output to stdout, stderr, and stddiag in an XML format.</li> <li><b>--xml-file &lt;filename&gt;</b> Provide all output in XML format to the specified file.</li> <li><b>--xterm &lt;ranks&gt;</b>: Display the output from the processes identified by their <b>MPI_COMM_WORLD</b> ranks in separate xterm windows. The ranks are specified as a comma-separated list of ranges, with a <b>-1</b> indicating all. A separate window will be created for each specified process. <p><b>Note:</b></p> </li>
</ul> <p>xterm will normally terminate the window upon termination of the process running within it. However, by adding a <b>!</b> to the end of the list of specified ranks, the proper options will be provided to ensure that xterm keeps the window open after the process terminates, thus allowing you to see the process’ output. Each xterm window will subsequently need to be manually closed. Note: In some environments, xterm may require that the executable be in the user’s path, or be specified in absolute or relative terms. Thus, it may be necessary to specify a local executable as <b>./my_mpi_app</b> instead of just <b>my_mpi_app</b>. If xterm fails to find the executable, <b>mpirun</b> will hang, but still respond correctly to a ctrl-C. If this happens, please check that the executable is being specified correctly and try again.</p><p>To manage files and runtime environment:</p> <ul> <li><b>--path &lt;path&gt;</b>: <b>&lt;path&gt;</b> that will be used when attempting to locate the requested executables. This is used prior to using the local <b>PATH</b> environment variable setting.</li> <li><b>--prefix &lt;dir&gt;</b>: Prefix directory that will be used to set the <b>PATH</b> and <b>LD_LIBRARY_PATH</b> on the remote node before invoking Open MPI or the target process. See the Remote Execution section, below.</li> <li><b>--noprefix</b>: Disable the automatic <b>--prefix</b> behavior</li> <li><b>--preload-binary</b>: Copy the specified executable(s) to remote machines prior to starting remote processes. The executables will be copied to the Open MPI session directory and will be deleted upon completion of the job.</li> <li><b>--preload-files &lt;files&gt;</b>: Preload the comma-separated list of files to the current working directory of the remote machines where processes will be launched prior to starting those processes.</li> <li><b>--set-cwd-to-session-dir</b>: Set the working directory of the started processes to their session directory.</li> <li><b>--wd &lt;dir&gt;</b>: Synonym for <b>-wdir</b>.</li> <li><b>--wdir &lt;dir&gt;</b>: Change to the directory <b>&lt;dir&gt;</b> before the user’s program executes. See the Current Working Directory section for notes on relative paths. Note: If the <b>--wdir</b> option appears both on the command line and in an application context, the context will take precedence over the command line. Thus, if the path to the desired wdir is different on the backend nodes, then it must be specified as an absolute path that is correct for the backend node.</li> <li><b>-x &lt;env&gt;</b>: Export the specified environment variables to the remote nodes before executing the program. Only one environment variable can be specified per <b>-x</b> option. Existing environment variables can be specified or new variable names specified with corresponding values. For example:</li>
</ul> 
<pre>shell$ mpirun -x DISPLAY -x OFILE=/tmp/out ...
</pre>
<p>The parser for the <b>-x</b> option is not very sophisticated; it does not even understand quoted values. Users are advised to set variables in the environment, and then use <b>-x</b> to export (not define) them.</p><p>Setting MCA parameters:</p> <ul> <li><b>--gmca &lt;key&gt; &lt;value&gt;</b>: Pass global MCA parameters that are applicable to all contexts. <b>&lt;key&gt;</b> is the parameter name; <b>&lt;value&gt;</b> is the parameter value.</li> <li><b>--mca &lt;key&gt; &lt;value&gt;</b>: Send arguments to various MCA modules. See the Setting MCA Parameters section for more details. <p><b>Note:</b></p> </li>
</ul> <p>Open MPI will attempt to discern PMIx and PRRTE MCA parameters passed via <b>--mca</b> and handle them appropriately, but it may not always guess correctly. It is best to use <b>--pmixmca</b> and <b>--prtemca</b> when passing MCA parameters to PMIx and PRRTE, respectively.</p><ul> <li><b>--pmixmca &lt;key&gt; &lt;value&gt;</b>: Send arguments to MCA modules in the PMIx subsystem. See the Setting MCA Parameters section for more details.</li> <li><b>--prtemca &lt;key&gt; &lt;value&gt;</b>: Send arguments to MCA modules in the PMIx Reference Runtime Environment (PRRTE) subsystem. See the Setting MCA Parameters section for more details.</li> <li><b>--tune &lt;tune_file&gt;</b>: Specify a tune file to set arguments for various MCA modules and environment variables. See the :ref:` Setting MCA parameters and environment variables from file &lt;man1-mpirun-setting-mca-params-from-file&gt;`. <b>--am &lt;arg&gt;</b> is an alias for <b>--tune &lt;arg&gt;</b>.</li>
</ul><p>For debugging:</p> <ul> <li><b>--get-stack-traces</b>: When paired with the <b>--timeout</b> option, <b>mpirun</b> will obtain and print out stack traces from all launched processes that are still alive when the timeout expires. Note that obtaining stack traces can take a little time and produce a lot of output, especially for large process-count jobs.</li> <li><b>--timeout &lt;seconds&gt;</b>: The maximum number of seconds that <b>mpirun</b> will run. After this many seconds, <b>mpirun</b> will abort the launched job and exit with a non-zero exit status. Using <b>--timeout</b> can be also useful when combined with the <b>--get-stack-traces</b> option.</li>
</ul><p>There are also other options:</p> <ul> <li><b>--allow-run-as-root</b>: Allow <b>mpirun</b> to run when executed by the root user (<b>mpirun</b> defaults to aborting when launched as the root user). Be sure to see the Running as root section for more detail.</li> <li><b>--app &lt;appfile&gt;</b>: Provide an appfile, ignoring all other command line options.</li> <li><b>--continuous</b>: Job is to run until explicitly terminated.</li> <li><b>--disable-recovery</b>: Disable recovery (resets all recovery options to off).</li> <li><b>--do-not-launch</b>: Perform all necessary operations to prepare to launch the application, but do not actually launch it.</li> <li><b>--enable-recovery</b>: Enable recovery from process failure (default: disabled)</li> <li><b>--leave-session-attached</b>: Do not detach back-end daemons used by this application. This allows error messages from the daemons as well as the underlying environment (e.g., when failing to launch a daemon) to be output.</li> <li><b>--max-restarts &lt;num&gt;</b>: Max number of times to restart a failed process.</li> <li><b>--personality &lt;list&gt;</b>: Comma-separated list of programming model, languages, and containers being used (default=``ompi``).</li> <li><b>--ppr &lt;list&gt;</b>: Comma-separated list of number of processes on a given resource type (default: none). Alias for <b>--map-by ppr:N:OBJ</b>.</li> <li><b>--report-child-jobs-separately</b>: Return the exit status of the primary job only.</li> <li><b>--report-events &lt;URI&gt;</b>: Report events to a tool listening at the specified URI.</li> <li><b>--report-pid &lt;channel&gt;</b>: Print out <b>mpirun</b>’s PID during startup. The channel must be either a <b>-</b> to indicate that the PID is to be output to stdout, a <b>+</b> to indicate that the PID is to be output to stderr, or a filename to which the PID is to be written.</li> <li><b>--report-uri &lt;channel&gt;</b>: Print out <b>mpirun</b>’s URI during startup. The channel must be either a <b>-</b> to indicate that the URI is to be output to stdout, a <b>+</b> to indicate that the URI is to be output to stderr, or a filename to which the URI is to be written.</li> <li><b>--show-progress</b>: Output a brief periodic report on launch progress.</li> <li><b>--terminate</b>: Terminate the DVM.</li> <li><b>--use-hwthread-cpus</b>: Use hardware threads as independent CPUs. <p>Note that if a number of slots is not provided to Open MPI (e.g., via the <b>slots</b> keyword in a hostfile or from a resource manager such as Slurm), the use of this option changes the default calculation of number of slots on a node. See the PRRTE’s definition of “slot” &lt;https://docs.prrte.org/en/latest/placement/overview.html#definition-of-slot&gt; for more details.</p> <p>Also note that the use of this option changes the Open MPI’s definition of a “processor element” from a processor core to a hardware thread. See PRRTE’s definition of a “processor element” &lt;https://docs.prrte.org/en/latest/placement/overview.html#definition-of-pe&gt; for more details.</p> </li>
</ul><p>The following options are useful for developers; they are not generally useful to most Open MPI users:</p> <ul> <li><b>--debug-daemons</b>: Enable debugging of the run-time daemons used by this application.</li> <li><b>--debug-daemons-file</b>: Enable debugging of the run-time daemons used by this application, storing output in files.</li> <li><b>--display-devel-map</b>: Display a more detailed table showing the mapped location of each process prior to launch.</li> <li><b>--display-topo</b>: Display the topology as part of the process map just before launch.</li> <li><b>--launch-agent</b>: Name of the executable that is to be used to start processes on the remote nodes. The default is <b>prted</b>. This option can be used to test new daemon concepts, or to pass options back to the daemons without having mpirun itself see them. For example, specifying a launch agent of <b>prted --prtemca odls_base_verbose</b> <b>5</b> allows the developer to ask the <b>prted</b> for debugging output without clutter from <b>mpirun</b> itself.</li> <li><b>--report-state-on-timeout</b>: When paired with the <b>--timeout</b> command line option, report the run-time subsystem state of each process when the timeout expires.</li>
</ul><p>There may be other options listed with <b>mpirun --help</b>.</p> <h3>Environment Variables</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<dl> 
<dt>•</dt> 
<dd><b>MPIEXEC_TIMEOUT</b>: Synonym for the <b>--timeout</b> command line option.</dd>
</dl><h2>DESCRIPTION</h2> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>One invocation of <b>mpirun</b> starts an MPI application running under Open MPI. If the application is single process multiple data (SPMD), the application can be specified on the <b>mpirun</b> command line.</p>
<p>If the application is multiple instruction multiple data (MIMD), comprising of multiple programs, the set of programs and argument can be specified in one of two ways: Extended Command Line Arguments, and Application Context.</p>
<p>An application context describes the MIMD program set including all arguments in a separate file. This file essentially contains multiple mpirun command lines, less the command name itself. The ability to specify different options for different instantiations of a program is another reason to use an application context.</p>
<p>Extended command line arguments allow for the description of the application layout on the command line using colons (<b>:</b>) to separate the specification of programs and arguments. Some options are globally set across all specified programs (e.g., <b>--hostfile</b>), while others are specific to a single program (e.g., <b>-n</b>).</p> <h3>Specifying Host Nodes</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Host nodes can be identified on the <b>mpirun</b> command line with the <b>--host</b> option or in a hostfile.</p>
<p>For example:</p> 
<pre>shell$ mpirun -H aa,aa,bb ./a.out
</pre>
<p>Launches two processes on node <b>aa</b> and one on <b>bb</b>.</p>
<p>Or, consider the hostfile:</p> 
<pre>shell$ cat myhostfile
aa slots=2
bb slots=2
cc slots=2
</pre>
<p>Here, we list both the host names (<b>aa</b>, <b>bb</b>, and <b>cc</b>) but also how many slots there are for each.</p> 
<pre>shell$ mpirun --hostfile myhostfile ./a.out
</pre>
<p>will launch two processes on each of the three nodes.</p> 
<pre>shell$ mpirun --hostfile myhostfile --host aa ./a.out
</pre>
<p>will launch two processes, both on node <b>aa</b>.</p> 
<pre>shell$ mpirun --hostfile myhostfile --host dd ./a.out
</pre>
<p>will find no hosts to run on and will abort with an error. That is, the specified host <b>dd</b> is not in the specified hostfile.</p>
<p>When running under resource managers (e.g., Slurm, Torque, etc.), Open MPI will obtain both the hostnames and the number of slots directly from the resource manager.</p> <h3>Specifying Number of Processes</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>As we have just seen, the number of processes to run can be set using the hostfile. Other mechanisms exist.</p>
<p>The number of processes launched can be specified as a multiple of the number of nodes or processor packages available. For example,</p> 
<pre>shell$ mpirun -H aa,bb --map-by ppr:2:package ./a.out
</pre>
<p>launches processes 0-3 on node <b>aa</b> and process 4-7 on node <b>bb</b> (assuming <b>aa</b> and <b>bb</b> both contain 4 slots each).</p> 
<pre>shell$ mpirun -H aa,bb --map-by ppr:2:node ./a.out
</pre>
<p>launches processes 0-1 on node <b>aa</b> and processes 2-3 on node <b>bb</b>.</p> 
<pre>shell$ mpirun -H aa,bb --map-by ppr:1:node ./a.out
</pre>
<p>launches one process per host node.</p> 
<pre>mpirun -H aa,bb --pernode ./a.out
</pre>
<p>is the same as <b>--map-by ppr:1:node</b> and <b>--npernode 1</b>.</p>
<p>Another alternative is to specify the number of processes with the <b>-n</b> option. Consider now the hostfile:</p> 
<pre>shell$ cat myhostfile
aa slots=4
bb slots=4
cc slots=4
</pre>
<p>Now run with <b>myhostfile</b>:</p> 
<pre>shell$ mpirun --hostfile myhostfile -n 6 ./a.out
</pre>
<p>will launch processes 0-3 on node <b>aa</b> and processes 4-5 on node <b>bb</b>. The remaining slots in the hostfile will not be used since the <b>-n</b> option indicated that only 6 processes should be launched.</p> <h3>Mapping Processes to Nodes: Using Policies</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>The examples above illustrate the default mapping of process processes to nodes. This mapping can also be controlled with various <b>mpirun</b> options that describe mapping policies.</p>
<p>Consider the same hostfile as above, again with <b>-n 6</b>. The table below lists a few <b>mpirun</b> variations, and shows which <b>MPI_COMM_WORLD</b> ranks end up on which node:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Command</td> <td style="border-right-style: solid;">Node <b>aa</b></td> <td style="border-right-style: solid;">Node <b>bb</b></td> <td>Node <b>cc</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>mpirun</b></td> <td style="border-right-style: solid;">0 1 2 3</td> <td style="border-right-style: solid;">4 5</td> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>mpirun --map-by node</b></td> <td style="border-right-style: solid;">0 3</td> <td style="border-right-style: solid;">1 4</td> <td>2 5</td> </tr> <tr> <td style="border-right-style: solid;"><b>mpirun --nolocal</b></td> <td style="border-right-style: solid;"></td> <td style="border-right-style: solid;">0 1 2 3</td> <td>4 5</td> </tr>
</table>
<p>The <b>--map-by node</b> option will load balance the processes across the available nodes, numbering each process in a round-robin fashion.</p>
<p>The <b>--nolocal</b> option prevents any processes from being mapped onto the local host (in this case node <b>aa</b>). While <b>mpirun</b> typically consumes few system resources, <b>--nolocal</b> can be helpful for launching very large jobs where mpirun may actually need to use noticeable amounts of memory and/or processing time.</p>
<p>Just as <b>-n</b> can specify fewer processes than there are slots, it can also oversubscribe the slots. For example, with the same hostfile:</p> 
<pre>shell$ mpirun --hostfile myhostfile -n 14 ./a.out
</pre>
<p>will launch processes 0-3 on node <b>aa</b>, 4-7 on <b>bb</b>, and 8-11 on <b>cc</b>. It will then add the remaining two processes to whichever nodes it chooses.</p>
<p>One can also specify limits to oversubscription. For example, with the same hostfile:</p> 
<pre>shell$ mpirun --hostfile myhostfile -n 14 --nooversubscribe ./a.out
</pre>
<p>will produce an error since <b>--nooversubscribe</b> prevents oversubscription.</p>
<p>Limits to oversubscription can also be specified in the hostfile itself:</p> 
<pre>shell$ cat myhostfile
aa slots=4 max_slots=4
bb         max_slots=4
cc slots=4
</pre>
<p>The <b>max_slots</b> field specifies such a limit. When it does, the slots value defaults to the limit. Now:</p> 
<pre>shell$ mpirun --hostfile myhostfile -n 14 ./a.out
</pre>
<p>causes the first 12 processes to be launched as before, but the remaining two processes will be forced onto node <b>cc</b>. The other two nodes are protected by the hostfile against oversubscription by this job.</p>
<p>Using the <b>--nooversubscribe</b> option can be helpful since Open MPI currently does not get <b>max_slots</b> values from the resource manager.</p>
<p>Of course, <b>-n</b> can also be used with the <b>-H</b> or <b>-host</b> option. For example:</p> 
<pre>shell$ mpirun -H aa,bb -n 8 ./a.out
</pre>
<p>launches 8 processes. Since only two hosts are specified, after the first two processes are mapped, one to <b>aa</b> and one to <b>bb</b>, the remaining processes oversubscribe the specified hosts.</p>
<p>And here is a MIMD example:</p> 
<pre>shell$ mpirun -H aa -n 1 hostname : -H bb,cc -n 2 uptime
</pre>
<p>will launch process 0 running hostname on node <b>aa</b> and processes 1 and 2 each running uptime on nodes <b>bb</b> and <b>cc</b>, respectively.</p> <h3>Mapping, Ranking, and Binding: Oh My!</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Open MPI employs a three-phase procedure for assigning process locations and ranks:</p> <dl> 
<dt>1.</dt> 
<dd><b>Mapping</b>: Assigns a default location to each process</dd> 
<dt>2.</dt> 
<dd><b>Ranking</b>: Assigns an <b>MPI_COMM_WORLD</b> rank value to each process</dd> 
<dt>3.</dt> 
<dd><b>Binding</b>: Constrains each process to run on specific processors</dd>
</dl><p>The mapping step is used to assign a default location to each process based on the mapper being employed. Mapping by slot, node, and sequentially results in the assignment of the processes to the node level. In contrast, mapping by object, allows the mapper to assign the process to an actual object on each node.</p>
<p>Note that the location assigned to the process is independent of where it will be bound — the assignment is used solely as input to the binding algorithm.</p>
<p>The mapping of process processes to nodes can be defined not just with general policies but also, if necessary, using arbitrary mappings that cannot be described by a simple policy. One can use the “sequential mapper,” which reads the hostfile line by line, assigning processes to nodes in whatever order the hostfile specifies. Use the <b>---map-by seq</b> option. For example, using the same hostfile as before:</p> 
<pre>shell$ mpirun -hostfile myhostfile --map-by seq ./a.out
</pre>
<p>will launch three processes, one on each of nodes <b>aa</b>, <b>bb</b>, and <b>cc</b>, respectively. The slot counts don’t matter; one process is launched per line on whatever node is listed on the line.</p>
<p>Another way to specify arbitrary mappings is with a rankfile, which gives you detailed control over process binding as well. Rankfiles are discussed below.</p>
<p>The second phase focuses on the ranking of the process within the job’s <b>MPI_COMM_WORLD</b>. Open MPI separates this from the mapping procedure to allow more flexibility in the relative placement of MPI processes. This is best illustrated by considering the following cases where we used the <b>--np 8 --map-by ppr:2:package --host aa:4,bb:4</b> option:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td style="border-right-style: solid;">Node <b>aa</b></td> <td>Node <b>bb</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--rank-by fill</b> (i.e., dense packing) Default</td> <td style="border-right-style: solid;">0 1 | 2 3</td> <td>4 5 | 6 7</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--rank-by span</b> (i.e., sparse or load balanced packing)</td> <td style="border-right-style: solid;">0 4 | 1 5</td> <td>2 6 | 3 7</td> </tr> <tr> <td style="border-right-style: solid;"><b>--rank-by node</b></td> <td style="border-right-style: solid;">0 2 | 4 6</td> <td>1 3 | 5 7</td> </tr>
</table>
<p>Ranking by <b>fill</b> assigns MCW ranks in a simple progression across each node. Ranking by <b>span</b> and by <b>slot</b> provide the identical result — a round-robin progression of the packages across all nodes before returning to the first package on the first node. Ranking by <b>node</b> assigns MCW ranks iterating first across nodes then by package.</p>
<p>The binding phase actually binds each process to a given set of processors. This can improve performance if the operating system is placing processes suboptimally. For example, it might oversubscribe some multi-core processor packages, leaving other packages idle; this can lead processes to contend unnecessarily for common resources. Or, it might spread processes out too widely; this can be suboptimal if application performance is sensitive to interprocess communication costs. Binding can also keep the operating system from migrating processes excessively, regardless of how optimally those processes were placed to begin with.</p>
<p>The processors to be used for binding can be identified in terms of topological groupings — e.g., binding to an <b>l3cache</b> will bind each process to all processors within the scope of a single L3 cache within their assigned location. Thus, if a process is assigned by the mapper to a certain package, then a <b>--bind-to l3cache</b> directive will cause the process to be bound to the processors that share a single L3 cache within that package.</p>
<p>Alternatively, processes can be mapped and bound to specified cores using the <b>--map-by pe-list=</b> option. For example, <b>--map-by pe-list=0,2,5</b> will map three processes all three of which will be bound to logical cores <b>0,2,5</b>. If you intend to bind each of the three processes to different cores then the <b>:ordered</b> qualifier can be used like <b>--map-by pe-list=0,2,5:ordered</b>. In this example, the first process on a node will be bound to CPU 0, the second process on the node will be bound to CPU 2, and the third process on the node will be bound to CPU 5.</p>
<p>Finally, <b>--report-bindings</b> can be used to report bindings.</p>
<p>As an example, consider a node with two processor packages, each comprised of four cores, and each of those cores contains one hardware thread. The <b>--report-bindings</b> option shows the binding of each process in a descriptive manner. Below are some examples.</p> 
<pre>shell$ mpirun --np 4 --report-bindings --map-by core --bind-to core
[...] Rank 0 bound to package[0][core:0]
[...] Rank 1 bound to package[0][core:1]
[...] Rank 2 bound to package[0][core:2]
[...] Rank 3 bound to package[0][core:3]
</pre>
<p>In the above case, the processes bind to successive cores.</p> 
<pre>shell$ mpirun --np 4 --report-bindings --map-by package --bind-to package
[...] Rank 0 bound to package[0][core:0-3]
[...] Rank 1 bound to package[0][core:0-3]
[...] Rank 2 bound to package[1][core:4-7]
[...] Rank 3 bound to package[1][core:4-7]
</pre>
<p>In the above case, processes bind to all cores on successive packages. The processes cycle through the processor packages in a round-robin fashion as many times as are needed. By default, the processes are ranked in a <b>fill</b> manner.</p> 
<pre>shell$ mpirun --np 4 --report-bindings --map-by package --bind-to package --rank-by span
[...] Rank 0 bound to package[0][core:0-3]
[...] Rank 1 bound to package[1][core:4-7]
[...] Rank 2 bound to package[0][core:0-3]
[...] Rank 3 bound to package[1][core:4-7]
</pre>
<p>The above case demonstrates the difference in ranking when the <b>span</b> qualifier is used instead of the default.</p> 
<pre>shell$ mpirun --np 4 --report-bindings --map-by slot:PE=2 --bind-to core
[...] Rank 0 bound to package[0][core:0-1]
[...] Rank 1 bound to package[0][core:2-3]
[...] Rank 2 bound to package[0][core:4-5]
[...] Rank 3 bound to package[0][core:6-7]
</pre>
<p>In the above case, the output shows us that 2 cores have been bound per process. Specifically, the mapping by <b>slot</b> with the <b>PE=2</b> qualifier indicated that each slot (i.e., process) should consume two processor elements. By default, Open MPI defines “processor element” as “core”, and therefore the <b>--bind-to core</b> caused each process to be bound to both of the cores to which it was mapped.</p> 
<pre>shell$ mpirun --np 4 --report-bindings --map-by slot:PE=2 --use-hwthread-cpus
[...]] Rank 0 bound to package[0][hwt:0-1]
[...]] Rank 1 bound to package[0][hwt:2-3]
[...]] Rank 2 bound to package[0][hwt:4-5]
[...]] Rank 3 bound to package[0][hwt:6-7]
</pre>
<p>In the above case, we replace the <b>--bind-to core</b> with <b>--use-hwthread-cpus</b>. The <b>--use-hwthread-cpus</b> is converted into <b>--bind-to hwthread</b> and tells the <b>--report-bindings</b> output to show the hardware threads to which a process is bound. In this case, processes are bound to 2 hardware threads per process.</p> 
<pre>shell$ mpirun --np 4 --report-bindings --bind-to none
[...] Rank 0 is not bound (or bound to all available processors)
[...] Rank 1 is not bound (or bound to all available processors)
[...] Rank 2 is not bound (or bound to all available processors)
[...] Rank 3 is not bound (or bound to all available processors)
</pre>
<p>In the above case, binding is turned off and are reported as such.</p>
<p>Open MPI’s support for process binding depends on the underlying operating system. Therefore, certain process binding options may not be available on every system.</p>
<p>Process binding can also be set with MCA parameters. Their usage is less convenient than that of <b>mpirun</b> options. On the other hand, MCA parameters can be set not only on the mpirun command line, but alternatively in a system or user <b>mca-params.conf</b> file or as environment variables, as described in the Setting MCA Parameters. These are MCA parameters for the PRRTE runtime so the command line argument <b>--prtemca</b> (yes, <b>prte</b> with a single <b>r</b>, not two <b>r</b>’s) must be used to pass the MCA parameter key/value pair. Alternatively, the MCA parameter key/value pair may be specific on the command line by prefixing the key with <b>PRTE_MCA_</b> (again, that is not a typo: <b>PRTE</b> not <b>PRRTE</b>). Some examples include:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Option</td> <td style="border-right-style: solid;">PRRTE MCA parameter key</td> <td>Value</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--map-by core</b></td> <td style="border-right-style: solid;"><b>rmaps_default_mapping_policy</b></td> <td><b>core</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--map-by package</b></td> <td style="border-right-style: solid;"><b>rmaps_default_mapping_policy</b></td> <td><b>package</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--rank-by fill</b></td> <td style="border-right-style: solid;"><b>rmaps_default_ranking_policy</b></td> <td><b>fill</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--bind-to core</b></td> <td style="border-right-style: solid;"><b>hwloc_default_binding_policy</b></td> <td><b>core</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>--bind-to package</b></td> <td style="border-right-style: solid;"><b>hwloc_default_binding_policy</b></td> <td><b>package</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>--bind-to none</b></td> <td style="border-right-style: solid;"><b>hwloc_default_binding_policy</b></td> <td><b>none</b></td> </tr>
</table> <h3>Defaults for Mapping, Ranking, and Binding</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>If the user does not specify each of <b>--map-by</b>, <b>--rank-by</b>, and <b>--bind-to</b> option then the default values are as follows:</p> <dl> 
<dt>•</dt> 
<dd>If no options are specified then</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>If the number of processes is less than or equal to 2, then:</dd>
</dl> <ul> <li><b>--map-by</b> is <b>core</b></li> <li><b>--bind-to</b> is <b>core</b></li> <li><b>--rank-by</b> is <b>span</b></li> <li>Result: <b>--map-by core --bind-to core --rank-by span</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Otherwise:</dd>
</dl> <ul> <li><b>--map-by</b> is <b>package</b></li> <li><b>--bind-to</b> is <b>package</b></li> <li><b>--rank-by</b> is <b>fill</b></li> <li>Result: <b>--map-by package --bind-to package --rank-by fill</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>If only <b>--map-by OBJ</b> (where <b>OBJ</b> is something like <b>core</b>) is specified, then:</dd>
</dl> <ul> <li><b>--map-by</b> specified <b>OBJ</b></li> <li><b>--bind-to</b> uses the same <b>OBJ</b> as <b>--map-by</b></li> <li><b>--rank-by</b> defaults to <b>fill</b></li> <li>Result: <b>--map-by OBJ --bind-to OBJ --rank-by fill</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>If only <b>--bind-to OBJ</b> (where <b>OBJ</b> is something like <b>core</b>) is specified, then:</dd>
</dl> <ul> <li><b>--map-by</b> is either <b>core</b> or <b>package</b> depending on the number of processes</li> <li><b>--bind-to</b> specified <b>OBJ</b></li> <li><b>--rank-by</b> defaults to <b>fill</b></li> <li>Result: <b>--map-by OBJ --bind-to OBJ --rank-by fill</b></li>
</ul>
<dl> 
<dt>•</dt> 
<dd>If <b>--map-by OBJ1 --bind-to OBJ2</b>, then:</dd>
</dl> <ul> <li><b>--map-by</b> specified <b>OBJ1</b></li> <li><b>--bind-to</b> specified <b>OBJ2</b></li> <li><b>--rank-by</b> defaults to <b>fill</b></li> <li>Result: <b>--map-by OBJ2 --bind-to OBJ2 --rank-by fill</b></li>
</ul>
<p>Consider 2 identical hosts (<b>hostA</b> and <b>hostB</b>) with 2 packages (denoted by <b>[]</b>) each with 8 cores (denoted by <b>/../</b>) and 2 hardware threads per core (denoted by a <b>.</b>).</p>
<p>Default of <b>--map-by core --bind-to core --rank-by span</b> when the number of processes is less than or equal to 2.</p> 
<pre>shell$ mpirun --np 2 --host hostA:4,hostB:2 ./a.out
R0  hostA  [BB/../../../../../../..][../../../../../../../..]
R1  hostA  [../BB/../../../../../..][../../../../../../../..]
</pre>
<p>Default of <b>--map-by package --bind-to package --rank-by fill</b> when the number of processes is greater than 2.</p> 
<pre>shell$ mpirun --np 4 --host hostA:4,hostB:2 ./a.out
R0  hostA  [BB/BB/BB/BB/BB/BB/BB/BB][../../../../../../../..]
R1  hostA  [BB/BB/BB/BB/BB/BB/BB/BB][../../../../../../../..]
R2  hostA  [../../../../../../../..][BB/BB/BB/BB/BB/BB/BB/BB]
R3  hostA  [../../../../../../../..][BB/BB/BB/BB/BB/BB/BB/BB]
</pre>
<p>If only <b>--map-by OBJ</b> is specified, then it implies <b>--bind-to OBJ --rank-by fill</b>. The example below results in <b>--map-by hwthread --bind-to hwthread --rank-by fill</b></p> 
<pre>shell$ mpirun --np 4 --map-by hwthread --host hostA:4,hostB:2 ./a.out
R0  hostA  [B./../../../../../../..][../../../../../../../..]
R1  hostA  [.B/../../../../../../..][../../../../../../../..]
R0  hostA  [../B./../../../../../..][../../../../../../../..]
R1  hostA  [../.B/../../../../../..][../../../../../../../..]
</pre>
<p>If only <b>--bind-to OBJ</b> is specified, then <b>--map-by</b> is determined by the number of processes and <b>--rank-by fill</b>. The example below results in <b>--map-by package --bind-to core --rank-by fill</b></p> 
<pre>shell$ mpirun --np 4 --bind-to core --host hostA:4,hostB:2 ./a.out
R0  hostA  [BB/../../../../../../..][../../../../../../../..]
R1  hostA  [../BB/../../../../../..][../../../../../../../..]
R2  hostA  [../../../../../../../..][BB/../../../../../../..]
R3  hostA  [../../../../../../../..][../BB/../../../../../..]
</pre>
<p>The mapping pattern might be better seen if we change the default <b>--rank-by</b> from <b>fill</b> to <b>span</b>. First, the processes are mapped by package iterating between the two marking a core at a time. Next, the processes are ranked in a spanning manner that load balances them across the object they were mapped against. Finally, the processes are bound to the core that they were mapped againast.</p> 
<pre>shell$ mpirun --np 4 --bind-to core --rank-by span --host hostA:4,hostB:2 ./a.out
R0  hostA  [BB/../../../../../../..][../../../../../../../..]
R1  hostA  [../../../../../../../..][BB/../../../../../../..]
R2  hostA  [../BB/../../../../../..][../../../../../../../..]
R3  hostA  [../../../../../../../..][../BB/../../../../../..]
</pre>
<h3>Rankfiles</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Rankfiles are text files that specify detailed information about how individual processes should be mapped to nodes, and to which processor(s) they should be bound. Each line of a rankfile specifies the location of one process (for MPI jobs, the process’ “rank” refers to its rank in <b>MPI_COMM_WORLD</b>). The general form of each line in the rankfile is:</p> 
<pre>rank &lt;N&gt;=&lt;hostname&gt; slot=&lt;slot list&gt;
</pre>
<p>For example:</p> 
<pre>shell$ cat myrankfile
rank 0=aa slot=1:0-2
rank 1=bb slot=0:0,1
rank 2=cc slot=2-3
shell$ mpirun -H aa,bb,cc,dd --map-by rankfile:file=myrankfile ./a.out
</pre>
<p>Means that:</p> <ul> <li>Rank 0 runs on node aa, bound to logical package 1, cores 0-2.</li> <li>Rank 1 runs on node bb, bound to logical package 0, cores 0 and 1.</li> <li>Rank 2 runs on node cc, bound to logical cores 2 and 3.</li>
</ul><p>Note that only logicical processor locations are supported. By default, the values specified are assumed to be cores. If you intend to specify specific hardware threads then you must add the <b>:hwtcpus</b> qualifier to the <b>--map-by</b> command line option (e.g., <b>--map-by rankfile:file=myrankfile:hwtcpus</b>).</p>
<p>If the binding specification overlaps between any two ranks then an error occurs. If you intend to allow processes to share the same logical processing unit then you must pass the <b>--bind-to :overload-allowed</b> command line option to tell the runtime to ignore this check.</p>
<p>The hostnames listed above are “absolute,” meaning that actual resolveable hostnames are specified. However, hostnames can also be specified as “relative,” meaning that they are specified in relation to an externally-specified list of hostnames (e.g., by <b>mpirun</b>’s <b>--host</b> argument, a hostfile, or a job scheduler).</p>
<p>The “relative” specification is of the form <b>+n&lt;X&gt;</b>, where X is an integer specifying the Xth hostname in the set of all available hostnames, indexed from 0. For example:</p> 
<pre>shell$ cat myrankfile
rank 0=+n0 slot=1:0-2
rank 1=+n1 slot=0:0,1
rank 2=+n2 slot=2-3
shell$ mpirun -H aa,bb,cc,dd --map-by rankfile:file=myrankfile ./a.out
</pre>
<p>All package/core slot locations are specified as logical indexes.</p>
<p><b>Note:</b></p> <p>The Open MPI v1.6 series used physical indexes. Starting in Open MPI v5.0 only logicial indexes are supported and the <b>rmaps_rank_file_physical</b> MCA parameter is no longer recognized.</p><p>You can use tools such as Hwloc’s <i><a href="/docs/linux/man/1-lstopo/">lstopo</a>(1)</i> to find the logical indexes of package and cores.</p> <h3>Application Context or Executable Program?</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>To distinguish the two different forms, mpirun looks on the command line for <b>--app</b> option. If it is specified, then the file named on the command line is assumed to be an application context. If it is not specified, then the file is assumed to be an executable program.</p> <h3>Locating Files</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>If no relative or absolute path is specified for a file, Open MPI will first look for files by searching the directories specified by the <b>--path</b> option. If there is no <b>--path</b> option set or if the file is not found at the <b>--path</b> location, then Open MPI will search the user’s <b>PATH</b> environment variable as defined on the source node(s).</p>
<p>If a relative directory is specified, it must be relative to the initial working directory determined by the specific starter used. For example when using the ssh starter, the initial directory is <b>$HOME</b> by default. Other starters may set the initial directory to the current working directory from the invocation of <b>mpirun</b>.</p> <h3>Current Working Directory</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>The <b>--wdir</b> <b>mpirun</b> option (and its synonym, <b>--wd</b>) allows the user to change to an arbitrary directory before the program is invoked. It can also be used in application context files to specify working directories on specific nodes and/or for specific applications.</p>
<p>If the <b>--wdir</b> option appears both in a context file and on the command line, the context file directory will override the command line value.</p>
<p>If the <b>-wdir</b> option is specified, Open MPI will attempt to change to the specified directory on all of the remote nodes. If this fails, <b>mpirun</b> will abort.</p>
<p>If the <b>-wdir</b> option is not specified, Open MPI will send the directory name where <b>mpirun</b> was invoked to each of the remote nodes. The remote nodes will try to change to that directory. If they are unable (e.g., if the directory does not exist on that node), then Open MPI will use the default directory determined by the starter.</p>
<p>All directory changing occurs before the user’s program is invoked; it does not wait until MPI_INIT(3) is called.</p> <h3>Standard I/O</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Open MPI directs UNIX standard input to <b>/dev/null</b> on all processes except the <b>MPI_COMM_WORLD</b> rank 0 process. The <b>MPI_COMM_WORLD</b> rank 0 process inherits standard input from <b>mpirun</b>.</p>
<p><b>Note:</b></p> <p>The node that invoked <b>mpirun</b> need not be the same as the node where the <b>MPI_COMM_WORLD</b> rank 0 process resides. Open MPI handles the redirection of <b>mpirun</b>’s standard input to the rank 0 process.</p><p>Open MPI directs UNIX standard output and error from remote nodes to the node that invoked <b>mpirun</b> and prints it on the standard output/error of <b>mpirun</b>. Local processes inherit the standard output/error of <b>mpirun</b> and transfer to it directly.</p>
<p>Thus it is possible to redirect standard I/O for Open MPI applications by using the typical shell redirection procedure on <b>mpirun</b>. For example:</p> 
<pre>shell$ mpirun -n 2 my_app &lt; my_input &gt; my_output
</pre>
<p>Note that in this example only the <b>MPI_COMM_WORLD</b> rank 0 process will receive the stream from <b>my_input</b> on stdin. The stdin on all the other nodes will be tied to <b>/dev/null</b>. However, the stdout from all nodes will be collected into the <b>my_output</b> file.</p> <h3>Signal Propagation</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>When <b>mpirun</b> receives a SIGTERM and SIGINT, it will attempt to kill the entire job by sending all processes in the job a SIGTERM, waiting a small number of seconds, then sending all processes in the job a SIGKILL.</p>
<p>SIGUSR1 and SIGUSR2 signals received by <b>mpirun</b> are propagated to all processes in the job.</p>
<p>A SIGTSTOP signal to <b>mpirun</b> will cause a SIGSTOP signal to be sent to all of the programs started by <b>mpirun</b> and likewise a SIGCONT signal to <b>mpirun</b> will cause a SIGCONT sent.</p>
<p>Other signals are not currently propagated by <b>mpirun</b>.</p> <h3>Process Termination / Signal Handling</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>During the run of an MPI application, if any process dies abnormally (either exiting before invoking MPI_FINALIZE(3), or dying as the result of a signal), <b>mpirun</b> will print out an error message and kill the rest of the MPI application.</p>
<p>User signal handlers should probably avoid trying to cleanup MPI state (Open MPI is currently not async-signal-safe; see MPI_INIT_THREAD(3) for details about MPI_THREAD_MULTIPLE and thread safety). For example, if a segmentation fault occurs in MPI_SEND(3) (perhaps because a bad buffer was passed in) and a user signal handler is invoked, if this user handler attempts to invoke MPI_FINALIZE(3), Bad Things could happen since Open MPI was already “in” MPI when the error occurred. Since <b>mpirun</b> will notice that the process died due to a signal, it is probably not necessary (and safest) for the user to only clean up non-MPI state.</p> <h3>Process Environment</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Processes in the MPI application inherit their environment from the PRRTE daemon upon the node on which they are running. The environment is typically inherited from the user’s shell. On remote nodes, the exact environment is determined by the boot MCA module used. The rsh launch module, for example, uses either rsh/ssh to launch the PRRTE daemon on remote nodes, and typically executes one or more of the user’s shell-setup files before launching the PRRTE daemon. When running dynamically linked applications which require the <b>LD_LIBRARY_PATH</b> environment variable to be set, care must be taken to ensure that it is correctly set when booting Open MPI.</p>
<p>See the Remote Execution section for more details.</p> <h3>Remote Execution</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Open MPI requires that the <b>PATH</b> environment variable be set to find executables on remote nodes (this is typically only necessary in rsh- or ssh-based environments — batch/scheduled environments typically copy the current environment to the execution of remote jobs, so if the current environment has <b>PATH</b> and/or <b>LD_LIBRARY_PATH</b> set properly, the remote nodes will also have it set properly). If Open MPI was compiled with shared library support, it may also be necessary to have the <b>LD_LIBRARY_PATH</b> environment variable set on remote nodes as well (especially to find the shared libraries required to run user MPI applications).</p>
<p>However, it is not always desirable or possible to edit shell startup files to set <b>PATH</b> and/or <b>LD_LIBRARY_PATH</b>. The <b>--prefix</b> option is provided for some simple configurations where this is not possible.</p>
<p>The <b>--prefix</b> option takes a single argument: the base directory on the remote node where Open MPI is installed. Open MPI will use this directory to set the remote <b>PATH</b> and <b>LD_LIBRARY_PATH</b> before executing any Open MPI or user applications. This allows running Open MPI jobs without having pre-configured the <b>PATH</b> and <b>LD_LIBRARY_PATH</b> on the remote nodes.</p>
<p>Open MPI adds the basename of the current node’s <b>$bindir</b> (the directory where Open MPI’s executables were installed) to the prefix and uses that to set the <b>PATH</b> on the remote node. Similarly, Open MPI adds the basename of the current node’s <b>$libdir</b> (the directory where Open MPI’s libraries were installed) to the prefix and uses that to set the <b>LD_LIBRARY_PATH</b> on the remote node. For example:</p> <ul> <li>Local bindir: <b>/local/node/directory/bin</b></li> <li>Local libdir: <b>/local/node/directory/lib64</b></li>
</ul><p>If the following command line is used:</p> 
<pre>shell$ mpirun --prefix /remote/node/directory
</pre>
<p>Open MPI will add <b>/remote/node/directory/bin</b> to the <b>PATH</b> and <b>/remote/node/directory/lib64</b> to the <b>LD_LIBRARY_PATH</b> on the remote node before attempting to execute anything.</p>
<p>The <b>--prefix</b> option is not sufficient if the installation paths on the remote node are different than the local node (e.g., if <b>/lib</b> is used on the local node, but <b>/lib64</b> is used on the remote node), or if the installation paths are something other than a subdirectory under a common prefix.</p>
<p>Note that executing <b>mpirun</b> via an absolute pathname is equivalent to specifying <b>--prefix</b> without the last subdirectory in the absolute pathname to <b>mpirun</b>. For example:</p> 
<pre>shell$ /usr/local/bin/mpirun ...
</pre>
<p>is equivalent to</p> 
<pre>shell$ mpirun --prefix /usr/local
</pre>
<h3>Exported Environment Variables</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>All environment variables that are named in the form <b>OMPI_*</b> will automatically be exported to new processes on the local and remote nodes. Environmental parameters can also be set/forwarded to the new processes using the MCA parameter <b>mca_base_env_list</b>. The <b>-x</b> option to mpirun has been deprecated, but the syntax of the MCA param follows that prior example. While the syntax of the <b>-x</b> option and MCA param allows the definition of new variables, note that the parser for these options are currently not very sophisticated — it does not even understand quoted values. Users are advised to set variables in the environment and use the option to export them; not to define them.</p> <h3>Setting MCA Parameters</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>The <b>--mca</b> switch allows the passing of parameters to various MCA (Modular Component Architecture) modules. MCA modules have direct impact on MPI programs because they allow tunable parameters to be set at run time (such as which BTL communication device driver to use, what parameters to pass to that BTL, etc.).</p>
<p>The <b>--mca</b> switch takes two arguments: <b>&lt;key&gt;</b> and <b>&lt;value&gt;</b>. The <b>&lt;key&gt;</b> argument generally specifies which MCA module will receive the value. For example, the <b>&lt;key&gt;</b> <b>btl</b> is used to select which BTL to be used for transporting MPI messages. The <b>&lt;value&gt;</b> argument is the value that is passed. For example:</p> 
<pre>shell$ mpirun --mca btl tcp,self -n 1 my_mpi_app
</pre>
<p>This tells Open MPI to use the <b>tcp</b> and <b>self</b> BTLs, and to run a single copy of <b>my_mpi_app</b> an allocated node.</p> 
<pre>shell$ mpirun --mca btl self -n 1 my_mpi_app
</pre>
<p>Tells Open MPI to use the <b>self</b> BTL, and to run a single copy of <b>my_mpi_app</b> an allocated node.</p>
<p>The <b>--mca</b> switch can be used multiple times to specify different &lt;key&gt; and/or <b>&lt;value&gt;</b> arguments. If the same <b>&lt;key&gt;</b> is specified more than once, the <b>&lt;value&gt;``s are concatenated with a</b> <b>comma (</b>,``) separating them.</p>
<p>Note that the <b>--mca</b> switch is simply a shortcut for setting environment variables. The same effect may be accomplished by setting corresponding environment variables before running <b>mpirun</b>. The form of the environment variables that Open MPI sets is:</p> 
<pre>OMPI_MCA_&lt;key&gt;=&lt;value&gt;
</pre>
<p>Thus, the <b>--mca</b> switch overrides any previously set environment variables. The <b>--mca</b> settings similarly override MCA parameters set in the <b>$OPAL_PREFIX/etc/openmpi-mca-params.conf</b> or <b>$HOME/.openmpi/mca-params.conf</b> file.</p>
<p>Unknown <b>&lt;key&gt;</b> arguments are still set as environment variable — they are not checked (by mpirun) for correctness. Illegal or incorrect <b>&lt;value&gt;</b> arguments may or may not be reported — it depends on the specific MCA module.</p>
<p>To find the available component types under the MCA architecture, or to find the available parameters for a specific component, use the ompi_info command. See the <a href="/docs/linux/man/1-ompi_info/">ompi_info</a>(1) man page for detailed information on this command.</p> <h3>Setting MCA parameters and environment variables from file</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>The <b>--tune</b> command line option and its synonym <b>--mca</b> <b>mca_base_envar_file_prefix</b> allows a user to set MCA parameters and environment variables with the syntax described below. This option requires a single file or list of files separated by “,” to follow.</p>
<p>A valid line in the file may contain zero or more <b>-x</b> or <b>--mca</b>. The following patterns are supported:</p> <ul> <li><b>--mca var val</b></li> <li><b>--mca var &quot;val&quot;</b></li> <li><b>-x var=val</b></li> <li><b>-x var</b></li>
</ul><p>If any argument is duplicated in the file, the last value read will be used.</p>
<p>MCA parameters and environment specified on the command line have higher precedence than variables specified in the file.</p> <h3>Running as root</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p><b>Warning:</b></p> <p>The Open MPI team <b>strongly</b> advises against executing <b>mpirun</b> as the root user. MPI applications should be run as regular (non-root) users.</p><p><b>mpirun</b> will refuse to run as root by default.</p>
<p>To override this default, you can add the <b>--allow-run-as-root</b> option to the mpirun command line, or you can set the environmental parameters <b>OMPI_ALLOW_RUN_AS_ROOT=1</b> and <b>OMPI_ALLOW_RUN_AS_ROOT_CONFIRM=1</b>. Note that it takes setting two environment variables to effect the same behavior as <b>--allow-run-as-root</b> in order to stress the Open MPI team’s strong advice against running as the root user.</p>
<p>After extended discussions with communities who use containers (where running as the root user is the default), there was a persistent desire to be able to enable root execution of <b>mpirun</b> via an environmental control (vs. the existing <b>--allow-run-as-root</b> command line parameter). The compromise of using two environment variables was reached: it allows root execution via an environmental control, but it conveys the Open MPI team’s strong recommendation against this behavior.</p> <h3>Exit status</h3> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>There is no standard definition for what <b>mpirun</b> should return as an exit status. After considerable discussion, we settled on the following method for assigning the <b>mpirun</b> exit status (note: in the following description, the “primary” job is the initial application started by mpirun — all jobs that are spawned by that job are designated “secondary” jobs):</p> <ul> <li>If all processes in the primary job normally terminate with exit status 0, <b>mpirun</b> returns 0.</li> <li>If one or more processes in the primary job normally terminate with non-zero exit status, <b>mpirun</b> returns the exit status of the process with the lowest <b>MPI_COMM_WORLD</b> rank to have a non-zero status.</li> <li>If all processes in the primary job normally terminate with exit status 0, and one or more processes in a secondary job normally terminate with non-zero exit status, <b>mpirun</b>:</li>
</ul> <dl> 
<dt>1.</dt> 
<dd>Returns the exit status of the process with the lowest <b>MPI_COMM_WORLD</b> rank in the lowest jobid to have a non-zero status, and</dd> 
<dt>2.</dt> 
<dd>Outputs a message summarizing the exit status of the primary and all secondary jobs.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>If the command line option <b>--report-child-jobs-separately</b> is set, we will return <i>only</i> the exit status of the primary job. Any non-zero exit status in secondary jobs will be reported solely in a summary print statement.</dd>
</dl><p>By default, the job will abort when any process terminates with non-zero status. The MCA parameter <b>--prtemca state_base_error_non_zero_exit</b> can be set to “false” (or “0”) to cause Open MPI to not abort a job if one or more processes return a non-zero status. In that situation the Open MPI records and notes that processes exited with non-zero termination status to report the appropriate exit status of <b>mpirun</b> (per bullet points above).</p> <h2>EXAMPLES</h2> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p>Be sure also to see the examples throughout the sections above.</p> 
<pre>shell$ mpirun -n 4 --mca btl tcp,sm,self prog1
</pre>
<p>Run 4 copies of <b>prog1</b> using the <b>tcp</b>, <b>sm</b> (shared memory), and <b>self</b> (process loopback) BTL’s for the transport of MPI messages.</p> <h2>RETURN VALUE</h2> <dl> 
<dt>This is old, hard-coded content</dt> 
<dd> <p>Is this content still current / accurate? Should it be updated and retained, or removed?</p> </dd>
</dl>
<p><b>mpirun</b> returns 0 if all processes started by mpirun exit after calling MPI_FINALIZE(3). A non-zero value is returned if an internal error occurred in mpirun, or one or more processes exited before calling MPI_FINALIZE(3). If an internal error occurred in mpirun, the corresponding error code is returned. In the event that one or more processes exit before calling MPI_FINALIZE(3), the return value of the <b>MPI_COMM_WORLD</b> rank of the process that mpirun first notices died before calling MPI_FINALIZE(3) will be returned. Note that, in general, this will be the first process that died but is not guaranteed to be so.</p>
<p>If the <b>--timeout</b> command line option is used and the timeout expires before the job completes (thereby forcing mpirun to kill the job) mpirun will return an exit status equivalent to the value of ETIMEDOUT (which is typically 110 on Linux and OS X systems).</p>
<p><b>See also:</b></p> <p>MPI_INIT(3), MPI_INIT_THREAD(3), MPI_FINALIZE(3), <a href="/docs/linux/man/1-ompi_info/">ompi_info</a>(1)</p><h2>Copyright</h2>
<p>2003-2026, The Open MPI Community</p>
