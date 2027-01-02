---
title: "lamssi_boot(7)"
name: "lamssi_boot"
section: "7"
letter: "l"
url: "/docs/linux/man/7-lamssi_boot/"
description: "lamssi_boot – overview of LAM's boot SSI modules"
---

<p>lamssi_boot – overview of LAM's boot SSI modules</p> <h2>DESCRIPTION</h2>
<p>The &quot;kind&quot; for boot SSI modules is &quot;boot&quot;. Specifically, the string &quot;boot&quot; (without the quotes) is the prefix that can be used as the prefix to arguments when passing values to boot modules at run time. For example:</p>
<dl> 
<dt>lamboot -ssi boot rsh hostfile</dt> 
<dd>Specifies to use the &quot;rsh&quot; boot module, and lamboot across all the nodes listed in the file <i>hostfile</i>.</dd>
</dl>
<p>LAM currently has several boot modules: bproc, globus, rsh (which includes ssh), slurm, and tm.</p> <h2>ADDITIONAL INFORMATION</h2>
<p>The LAM/MPI User's Guide contains much detail about all of the boot modules. All users are strongly encouraged to read it. This man page is a summary of the available information.</p> <h2>SELECTING A BOOT MODULE</h2>
<p>Only one boot module may be selected per command execution. Hence, the selection of which module occurs once when a given command initializes. Once the module is chosen, it is used for the duration of the program run.</p>
<p>In most cases, LAM will automatically select the &quot;best&quot; module at run-time. LAM will query all available modules at run time to obtain a list of priorities. The module with the highest priority will be used. If multiple modules return the same priority, LAM will select one at random. Priorities are in the range of 0 to 100, with 0 being the lowest priority and 100 being the highest. At run time, each module will examine the run-time environment and return a priority value that is appropriate.</p>
<p>For example, when running a PBS job, the <i>tm</i> module will return a sufficiently high priority value such that it will be selected and the other available modules will not.</p>
<p>Most modules allow run time parameters to override the priorities that they return that allow changing the order (and therefore ultimate selection) of the available boot modules. See below.</p>
<p>Alternatively, a specific module may be selected by the user by specifying a value for the <i>boot</i> parameter (either by environment variable or by the <i>-ssi</i> command line parameter). In this case, no other modules will be queried by LAM. If the named module returns a valid priority, it will be used. For example:</p>
<dl> 
<dt>lamboot -ssi boot rsh hostfile</dt> 
<dd>Tells LAM to only query the <i>rsh</i> boot module and see if it is available to run.</dd>
</dl>
<p>If the boot module that is selected is unable to run (e.g., attempting to use the tm boot module when not running in a PBS job), an appropriate error message will be printed and execution will abort.</p> <h2>AVAILABLE MODULES</h2>
<p>As with all SSI modules, it is possible to pass parameters at run time. This section discusses the built-in LAM boot modules, as well as the run-time parameters that they accept.</p>
<p>In the discussion below, parameters to boot modules are discussed in terms of <i>name</i> and <i>value</i>. The <i>name</i> and <i>value</i> may be specified as command line arguments to the <i>lamboot</i>, <i>lamgrow</i>, <i>recon</i>, and <i>lamwipe</i> commands with the <i>-ssi</i> switch, or they may be set in environment variables of the form LAM_MPI_SSI_<i>name</i>=<i>value</i>. Note that using the <i>-ssi</i> command line switch will take precendence over any previously-set environment variables.</p> <h3>bproc Boot Module</h3>
<p>The bproc boot module uses native bproc functionality (e.g., the <i>bproc_execmove</i> library call) to launch jobs on slaves nodes from the head node. Checks are made before launching to ensure that the nodes are available and are &quot;owned&quot; by the user and/or the user's group. Appropriate error messages will be displayed if the user is unable to execute on the target nodes.</p>
<p>Hostnames should be specified using bproc notation: -1 indicates the head node, and integer numbers starting with 0 represent slave nodes. The string &quot;localhost&quot; will automatically be converted to &quot;-1&quot;.</p>
<p>The default behavior is to mark the bproc head node as &quot;non-scheduledable&quot;, meaning that the expansion of &quot;N&quot; and &quot;C&quot; when used with <i>mpirun</i> and <i>lamexec</i> will exclude the bproc head node. For example, &quot;mpirun C my_mpi_program&quot; will run copies of <i>my_mpi_program</i> on all lambooted slave nodes, but not the bproc head node.</p>
<p>Note that the bproc boot module is <i>only</i> usable from the bproc head node.</p>
<p>The <i>bproc</i> boot module only has one tunable parameter:</p>
<dl> 
<dt>boot_bproc_priority</dt> 
<dd>Using the priority argument can override LAM's automatic run-time boot module selection algorithms. This parameter only has effect when the <i>tm</i> module is eligible to be run (i.e., when running on a bproc cluster).</dd>
</dl>
<p>See the bproc notes in the user documentation for more details.</p> <h3>globus Boot Module</h3>
<p>The globus boot module uses the globus-job-run command to launch executables on remote nodes. It is currently limited to only allowing jobs that can use the fork job manager on the Globus gatekeeper. Other job managers are not yet supported.</p>
<p>LAM will effectively never select the <i>globus</i> boot module by default because it has an extremely low default priority; it must be manually selected with the boot SSI parameter or have its priority raised. Additionally, LAM must be able to find the globus-job-run command in your <i>PATH</i>.</p>
<p>The boot schema requires hosts to be listed as the Globus contact string. For example:</p>
<p>&quot;host1:port1:/O=xxx/OU=yyy/CN=aaa bbb ccc&quot;</p>
<p>Note the use of quotes because the CN includes spaces -- the entire contact name must be enclosed in quotes. Additionally, since globus-job-run does not invoke the user's &quot;dot&quot; files on the remote nodes, no PATH or environment is setup. Hence, the attribute <i>lam_install_path</i> must be specified for each contact string in the hostfile so that LAM knows where to find its executables on the remote nodes. For example:</p>
<p>&quot;host1:port1:/O=xxx/OU=yyy/CN=aaa bbb ccc&quot; lam_install_path=/home/lam</p>
<p>The <i>globus</i> boot module only has one tunable parameter:</p>
<dl> 
<dt>boot_globus_priority</dt> 
<dd>Using the priority argument can override LAM's automatic run-time boot module selection algorithms.</dd>
</dl> <h3>rsh Boot Module</h3>
<p>The rsh boot module uses rsh or ssh (or any other command line agent that acts like rsh/ssh) to launch executables on remote nodes. It requires that executables can be started on remote nodes without being prompted for a password, and without outputting anything to stderr.</p>
<p>The <i>rsh</i> boot module is always available, and unless overridden, always assigns itself a priority of 0.</p>
<p>The <i>rsh</i> module accepts a few run-time parameters:</p>
<dl> 
<dt>boot_rsh_agent</dt> 
<dd>Used to override the compiled-in default remote agent program that was selected when LAM is compiled. For example, this parameter can be set to use &quot;ssh&quot; if LAM was compiled to use &quot;rsh&quot; by default. Previous versions of LAM/MPI used the LAMRSH environment variable for this purpose. While the LAMRSH environment variable still works, its use is deprecated in favor of the <i>boot_rsh_agent</i> SSI module argument.</dd> 
<dt>boot_rsh_priority</dt> 
<dd>Using the priority argument can override LAM's automatic run-time boot module selection algorithms.</dd> 
<dt>boot_rsh_username</dt> 
<dd>If the user has a different username on the remote machine, this parameter can be used to pass the <i>-l</i> argument to the underlying remote agent. Note that this is a coarse-grained control -- this one username will be used for all remote nodes. If more fine-grained control is required, the username should be specified in the boot schema file on a per-host basis.</dd>
</dl> <h3>slurm Boot Module</h3>
<p>The <i>slurm</i> boot module uses the <i>srun</i> command to launch the LAM daemons in a SLURM execution environment (i.e., it detects that it is running under SLURM and automatically sets its priority to 50). It can be used in two different modes: batch (where a script is submitted to SLURM and it is run on the first node in the node allocation) and allocate (where the <i>-A</i> option is used to srun to obtain an interactive allocation). The <i>slurm</i> boot module does <i>not</i> support running in a script that is launched by SLURM on all nodes in an allocation.</p>
<p>No boot schema file is required when using the <i>slurm</i> boot module; LAM will automatically determine the host and CPU count from SLURM itself.</p>
<p>The <i>slurm</i> boot module only has one tunable parameter:</p>
<dl> 
<dt>boot_slurm_priority</dt> 
<dd>Using the priority argument can override LAM's automatic run-time boot module selection algorithms. This parameter only has effect when the <i>slurm</i> module is eligible to be run (i.e., when running in a SLURM allocation).</dd>
</dl> <h3>tm Boot Module</h3>
<p>The <i>tm</i> boot module uses the Task Management (TM) interface to launch executables on remote nodes. Currently, only OpenPBS and PBSPro are the only two systems that implement the TM interface. Hence, when LAM detects that it is running in a PBS job, it will automatically set the <i>tm</i> priority to 50. When not running in a PBS job, the <i>tm</i> module will not be available.</p>
<p>The <i>tm</i> boot module only has one tunable parameter:</p>
<dl> 
<dt>boot_tm_priority</dt> 
<dd>Using the priority argument can override LAM's automatic run-time boot module selection algorithms. This parameter only has effect when the <i>tm</i> module is eligible to be run (i.e., when running in a PBS job).</dd>
</dl> <h2>SEE ALSO</h2>
<p>lamssi(7), <a href="/docs/linux/man/1-mpirun/">mpirun</a>(1), LAM User's Guide</p>
