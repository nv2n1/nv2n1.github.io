---
title: "pdsh.bin(1)"
name: "pdsh-bin"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdsh-bin/"
description: "pdsh – issue commands to groups of hosts in parallel"
---

<p>pdsh – issue commands to groups of hosts in parallel</p>
 <h2>SYNOPSIS</h2>
<pre><code>pdsh [options]... command</code></pre><h2>DESCRIPTION</h2>
<p><b>pdsh</b> is a variant of the <a href="/docs/linux/man/1-rsh/">rsh</a>(1) command. Unlike <a href="/docs/linux/man/1-rsh/">rsh</a>(1), which runs commands on a single remote host, <b>pdsh</b> can run multiple remote commands in parallel. <b>pdsh</b> uses a &quot;sliding window&quot; (or <i>fanout</i>) of threads to conserve resources on the initiating host while allowing some connections to time out.</p>
<p>When <b>pdsh</b> receives SIGINT (ctrl-C), it lists the status of current threads. A second SIGINT within one second terminates the program. Pending threads may be canceled by issuing ctrl-Z within one second of ctrl-C. Pending threads are those that have not yet been initiated, or are still in the process of connecting to the remote host.</p>

<p>If a remote command is not specified on the command line, <b>pdsh</b> runs interactively, prompting for commands and executing them when terminated with a carriage return. In interactive mode, target nodes that time out on the first command are not contacted for subsequent commands, and commands prefixed with an exclamation point will be executed on the local system.</p>
<p>The core functionality of <b>pdsh</b> may be supplemented by dynamically loadable modules. The modules may provide a new connection protocol (replacing the standard <a href="/docs/linux/man/3-rcmd/">rcmd</a>(3) protocol used by <a href="/docs/linux/man/1-rsh/">rsh</a>(1)), filtering options (e.g. removing hosts that are &quot;down&quot; from the target list), and/or host selection options (e.g., <i>-a</i> selects all hosts from a configuration file.). By default, <b>pdsh</b> must have at least one &quot;rcmd&quot; module loaded. See the <b>RCMD MODULES</b> section for more information.</p>
 <h2>RCMD MODULES</h2>
<p>The method by which <b>pdsh</b> runs commands on remote hosts may be selected at runtime using the <i>-R</i> option (See <i>OPTIONS</i> below). This functionality is ultimately implemented via dynamically loadable modules, and so the list of available options may be different from installation to installation. A list of currently available rcmd modules is printed when using any of the <i>-h</i>, <i>-V</i>, or <i>-L</i> options. The default rcmd module will also be displayed with the <i>-h</i> and <i>-V</i> options.</p>
<p>A list of <i>rcmd</i> modules currently distributed with <b>pdsh</b> follows.</p>
<dl> 
<dt>rsh</dt> 
<dd>Uses an internal, thread-safe implementation of BSD <a href="/docs/linux/man/3-rcmd/">rcmd</a>(3) to run commands using the standard <a href="/docs/linux/man/1-rsh/">rsh</a>(1) protocol.</dd> 
<dt>exec</dt> 
<dd>Executes an arbitrary command for each target host. The first of the <b>pdsh</b> remote arguments is the local command to execute, followed by any further arguments. Some simple parameters are substitued on the command line, including <i>%h</i> for the target hostname, <i>%u</i> for the remote username, and <i>%n</i> for the remote rank [0-n] (To get a literal <i>%</i> use <i>%%</i>). For example, the following would duplicate using the <b>ssh</b> module to run <b><a href="/docs/linux/man/1-hostname/">hostname</a></b>(1) across the hosts foo[0-10]:  <pre>   pdsh -R exec -w foo[0-10] ssh -x -l %u %h hostname</pre> <p>and this command line would run <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) in parallel across the files console.foo[0-10]:</p>  <pre>   pdsh -R exec -w foo[0-10] grep BUG console.%h</pre>  </dd> 
<dt>ssh</dt> 
<dd>Uses a variant of <a href="/docs/linux/man/3-popen/">popen</a>(3) to run multiple copies of the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) command.</dd> 
<dt>mrsh</dt> 
<dd>This module uses the mrsh(1) protocol to execute jobs on remote hosts. The mrsh protocol uses a credential based authentication, forgoing the need to allocate reserved ports. In other aspects, it acts just like rsh. Remote nodes must be running mrshd(8) in order for the mrsh module to work.</dd> 
<dt>krb4</dt> 
<dd>The krb4 module allows users to execute remote commands after authenticating with kerberos. Of course, the remote rshd daemons must be kerberized.</dd> 
<dt>xcpu</dt> 
<dd>The xcpu module uses the xcpu service to execute remote commands.  </dd>
</dl> <h2>OPTIONS</h2>
<p>The list of available options is determined at runtime by supplementing the list of standard <b>pdsh</b> options with any options provided by loaded <i>rcmd</i> and <i>misc</i> modules. In some cases, options provided by modules may conflict with each other. In these cases, the modules are incompatible and the first module loaded wins.</p>
 <h2>Standard target nodelist options</h2>
<dl> 
<dt><b>-w</b> <i>TARGETS,...</i></dt> 
<dd>Target and or filter the specified list of hosts. Do not use with any other node selection options (e.g. <i>-a</i>, <i>-g</i>, if they are available). No spaces are allowed in the comma-separated list. Arguments in the <i>TARGETS</i> list may include normal host names, a range of hosts in hostlist format (See <b>HOSTLIST EXPRESSIONS</b>), or a single `-' character to read the list of hosts on stdin. <p>If a host or hostlist is preceded by a `-' character, this causes those hosts to be explicitly excluded. If the argument is preceded by a single `^' character, it is taken to be the path to file containing a list of hosts, one per line. If the item begins with a `/' character, it is taken as a regular expression on which to filter the list of hosts (a regex argument may also be optionally trailed by another '/', e.g. /node.*/). A regex or file name argument may also be preceeded by a minus `-' to exclude instead of include thoses hosts.</p> <p>A list of hosts may also be preceded by &quot;user@&quot; to specify a remote username other than the default, or &quot;rcmd_type:&quot; to specify an alternate rcmd connection type for these hosts. When used together, the rcmd type must be specified first, e.g. &quot;ssh:user1@host0&quot; would use ssh to connect to host0 as user &quot;user1.&quot;</p>   </dd> 
<dt><i><b>-x</b> <i>host,host,...</i></i></dt> 
<dd>Exclude the specified hosts. May be specified in conjunction with other target node list options such as <i>-a</i> and <i>-g</i> (when available). Hostlists may also be specified to the <i>-x</i> option (see the <b>HOSTLIST EXPRESSIONS</b> section below). Arguments to <i>-x</i> may also be preceeded by the filename (`^') and regex ('/') characters as described above, in which case the resulting hosts are excluded as if they had been given to <b>-w</b> and preceeded with the minus `-' character.  </dd>
</dl> <h2>Standard pdsh options</h2>
<dl> 
<dt><i>-S</i></dt> 
<dd>Return the largest of the remote command return values.</dd> 
<dt><i>-k</i></dt> 
<dd>Fail fast on connect failure or non-zero return code.</dd> 
<dt><i>-h</i></dt> 
<dd>Output usage menu and quit. A list of available rcmd modules will also be printed at the end of the usage message.</dd> 
<dt><i>-s</i></dt> 
<dd>Only on AIX, separate remote command stderr and stdout into two sockets.</dd> 
<dt><i>-q</i></dt> 
<dd>List option values and the target nodelist and exit without action.</dd> 
<dt><i>-b</i></dt> 
<dd>Disable ctrl-C status feature so that a single ctrl-C kills parallel job. (Batch Mode)</dd> 
<dt><i>-l user</i></dt> 
<dd>This option may be used to run remote commands as another user, subject to authorization. For BSD rcmd, this means the invoking user and system must be listed in the user´s .rhosts file (even for root).</dd> 
<dt><i>-t seconds</i></dt> 
<dd>Set the connect timeout. Default is 10 seconds. This option may also be set via the PDSH_CONNECT_TIMEOUT environment variable.</dd> 
<dt><i>-u seconds</i></dt> 
<dd>Set a limit on the amount of time a remote command is allowed to execute. Default is no limit. See note in LIMITATIONS if using <i>-u</i> with ssh. This option may also be set via the PDSH_COMMAND_TIMEOUT environment variable.</dd> 
<dt><i>-f number</i></dt> 
<dd>Set the maximum number of simultaneous remote commands to <i>number</i>. The default is 32.</dd> 
<dt><i>-R name</i></dt> 
<dd>Set rcmd module to <i>name</i>. This option may also be set via the PDSH_RCMD_TYPE environment variable. A list of available rcmd modules may be obtained via the <i>-h</i>, <i>-V</i>, or <i>-L</i> options. The default will be listed with <i>-h</i> or <i>-V</i><i>.</i></dd> 
<dt><i>-M name,...</i></dt> 
<dd>When multiple <b>misc</b> modules provide the same options to <b>pdsh</b>, the first module initialized &quot;wins&quot; and subsequent modules are not loaded. The <i>-M</i> option allows a list of modules to be specified that will be force-initialized before all others, in-effect ensuring that they load without conflict (unless they conflict with eachother). This option may also be set via the PDSH_MISC_MODULES environment variable.</dd> 
<dt><i>-L</i></dt> 
<dd>List info on all loaded <b>pdsh</b> modules and quit.</dd> 
<dt><i>-N</i></dt> 
<dd>Disable hostname: prefix on lines of output.</dd> 
<dt><i>-d</i></dt> 
<dd>Include more complete thread status when SIGINT is received, and display connect and command time statistics on stderr when done. Also, display any module loading errors to stderr, including option conflicts.</dd> 
<dt><i>-V</i></dt> 
<dd>Output <b>pdsh</b> version information, along with list of currently loaded modules, and exit.  </dd>
</dl> <h2>machines module options</h2>
<dl> 
<dt><i>-a</i></dt> 
<dd>Target all nodes from machines file.  </dd>
</dl> <h2>genders module options</h2>
<p>In addition to the genders options presented below, the genders attribute pdsh_rcmd_type may also be used in the genders database to specify an alternate rcmd connect type than the pdsh default for hosts with this attribute. For example, the following line in the genders file</p>
<pre>  host0 pdsh_rcmd_type=ssh
</pre>
<p>would cause <b>pdsh</b> to use ssh to connect to host0, even if rsh were the default. This can be overridden on the commandline with the &quot;rcmd_type:host0&quot; syntax.</p>

<dl> 
<dt><i>-A</i></dt> 
<dd>Target all nodes in genders database. The <i>-A</i> option will target every host listed in genders -- if you want to omit some hosts by default, see the <i>-a</i> option below.</dd> 
<dt><i>-a</i></dt> 
<dd>Target all nodes in genders database except those with the &quot;pdsh_all_skip&quot; attribute. This is shorthand for running &quot;pdsh -A -X pdsh_all_skip ...&quot;</dd> 
<dt><i>-g attr[=val][,attr[=val],...]</i></dt> 
<dd>Target nodes that match any of the specified genders attributes (with optional values). Conflicts with the <i>-a</i> option. If used in combination with other node selection options like <i>-w</i>, the <i>-g</i> option will select from the supplied node list, instead of from the genders file as a whole. Otherwise, This option targets the alternate hostnames in the genders database by default. The <i>-i</i> option provided by the genders module may be used to translate these to the canonical genders hostnames. If the installed version of genders supports it, attributes supplied to <i>-g</i> may also take the form of genders <b>queries</b>. Genders <b>queries</b> will query the genders database for the union, intersection, difference, or complement of genders attributes and values. The set operation union is represented by two pipe symbols ('||'), intersection by two ampersand symbols ('&amp;&amp;'), difference by two minus symbols ('--'), and complement by a tilde ('~'). Parentheses may be used to change the order of operations. See the <a href="/docs/linux/man/1-nodeattr/">nodeattr</a>(1) manpage for examples of genders <b>queries</b>.</dd> 
<dt><i>-X attr[=val][,attr[=val],...]</i></dt> 
<dd>Exclude nodes that match any of the specified genders attributes (optionally with values). This option may be used in combination with any other of the node selection options (e.g. <i>-w</i>, <i>-g</i>, <i>-a</i>, <i>-X</i> may also take the form of genders <b>queries</b>. Please see documentation for the genders <i>-g</i> option for more information about genders <b>queries</b>.</dd> 
<dt><i>-i</i></dt> 
<dd>Request translation between canonical and alternate hostnames.</dd> 
<dt><i>-F filename</i></dt> 
<dd>Read genders information from <i>filename</i> instead of the system default genders file. If <i>filename</i> doesn't specify an absolute path then it is taken to be relative to the directory specified by the <i>PDSH_GENDERS_DIR</i> environment variable (/etc by default). An alternate genders file may also be specified via the <i>PDSH_GENDERS_FILE</i> environment variable.  </dd>
</dl> <h2>nodeupdown module options</h2>
<dl> 
<dt><i>-v</i></dt> 
<dd>Eliminate target nodes that are considered &quot;down&quot; by libnodeupdown.  </dd>
</dl> <h2>slurm module options</h2>
<p>The <b>slurm</b><i> module allows </i><b>pdsh</b> to target nodes based on currently running SLURM jobs. The <b>slurm</b> module is typically called after all other node selection options have been processed, and if no nodes have been selected, the module will attempt to read a running jobid from the SLURM_JOBID environment variable (which is set when running under a SLURM allocation). If SLURM_JOBID references an invalid job, it will be silently ignored.</p>
<dl> 
<dt><i>-j jobid[,jobid,...]</i></dt> 
<dd>Target list of nodes allocated to the SLURM job <i>jobid</i>. This option may be used multiple times to target multiple SLURM jobs. The special argument &quot;all&quot; can be used to target all nodes running SLURM jobs, e.g. <i>-j all</i>.</dd> 
<dt><i>-P partition[,partition,...]</i></dt> 
<dd>Target list of nodes containing in the SLURM partition <i>partition</i>. This option may be used multiple times to target multiple SLURM partitions and/or partitions may be given in a comma-delimited list.</dd> 
<dt><i>-C feature[,feature,...]</i></dt> 
<dd>Restrict selected nodes to those SLURM nodes that have one of the specified <i>feature</i>s active. This option should be used in combination with other node selectors, and filters the resulting list. Any nodes that do not have one of the specified features (or is not a SLURM node) will be excluded.  </dd>
</dl> <h2>torque module options</h2>
<p>The <b>torque</b><i> module allows </i><b>pdsh</b> to target nodes based on currently running Torque/PBS jobs. Similar to the slurm module, the <b>torque</b> module is typically called after all other node selection options have been processed, and if no nodes have been selected, the module will attempt to read a running jobid from the PBS_JOBID environment variable (which is set when running under a Torque allocation).</p>
<dl> 
<dt><i>-j jobid[,jobid,...]</i></dt> 
<dd>Target list of nodes allocated to the Torque job <i>jobid</i>. This option may be used multiple times to target multiple Torque jobs.  </dd>
</dl> <h2>dshgroup module options</h2>
<p>The dshgroup module allows pdsh to use dsh (or Dancer's shell) style group files from /etc/dsh/group/ or ~/.dsh/group/. The default search path may be overridden with the DSHGROUP_PATH environment variable, a colon-separated list of directories to search. The default value for DSHGROUP_PATH is /etc/dsh/group.</p>
<dl> 
<dt><i>-g groupname,...</i></dt> 
<dd>Target nodes in dsh group file &quot;groupname&quot; found in either ~/.dsh/group/groupname or /etc/dsh/group/groupname.</dd> 
<dt><i>-X groupname,...</i></dt> 
<dd>Exclude nodes in dsh group file &quot;groupname.&quot;</dd>
</dl>
<p>As an enhancement in <b>pdsh</b>, dshgroup files may optionally include other dshgroup files via a special <i>#include STRING</i> syntax. The argument to <i>#include</i> may be either a file path, or a group name, in which case the path used to search for the group file is the same as if the group had been specified to <i>-g</i>.</p>
 <h2>netgroup module options</h2>
<p>The netgroup module allows pdsh to use standard netgroup entries to build lists of target hosts. (/etc/netgroup or NIS)</p>
<dl> 
<dt><i>-g groupname,...</i></dt> 
<dd>Target nodes in netgroup &quot;groupname.&quot;</dd> 
<dt><i>-X groupname,...</i></dt> 
<dd>Exclude nodes in netgroup &quot;groupname.&quot;  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>PDSH_RCMD_TYPE</dt> 
<dd>Equivalent to the <i>-R</i> option, the value of this environment variable will be used to set the default rcmd module for pdsh to use (e.g. ssh, rsh).</dd> 
<dt>PDSH_SSH_ARGS</dt> 
<dd>Override the standard arguments that <b>pdsh</b> passes to the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) command (&quot;-2 -a -x -l%u %h&quot;). The use of the parameters <b>%u</b>, <b>%h</b>, and <b>%n</b> (as documented in the <b>rcmd/exec</b> section above) is optional. If these parameters are missing, <b>pdsh</b> will append them to the ssh commandline because it is assumed they are mandatory.</dd> 
<dt>PDSH_SSH_ARGS_APPEND</dt> 
<dd>Append additional options to the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) command invoked by <b>pdsh</b>. For example, PDSH_SSH_ARGS_APPEND=&quot;-q&quot; would run ssh in quiet mode, or &quot;-v&quot; would increase the verbosity of ssh. (Note: these arguments are actually prepended to the ssh commandline to ensure they appear before any target hostname argument to ssh.)</dd> 
<dt>WCOLL</dt> 
<dd>If no other node selection option is used, the WCOLL environment variable may be set to a filename from which a list of target hosts will be read. The file should contain a list of hosts, one per line (though each line may contain a hostlist expression. See <i>HOSTLIST EXPRESSIONS</i> section below).</dd> 
<dt>DSHPATH</dt> 
<dd>If set, the path in DSHPATH will be used as the PATH for the remote processes.</dd> 
<dt>FANOUT</dt> 
<dd>Set the <b>pdsh</b> fanout (See description of <i>-f</i> above).  </dd>
</dl> <h2>HOSTLIST EXPRESSIONS</h2>
<p>As noted in sections above <b>pdsh</b> accepts lists of hosts the general form: prefix[n-m,l-k,...], where n &lt; m and l &lt; k, etc., as an alternative to explicit lists of hosts. This form should not be confused with regular expression character classes (also denoted by ``[]''). For example, foo[19] does not represent an expression matching foo1 or foo9, but rather represents the degenerate hostlist: foo19.</p>
<p>The hostlist syntax is meant only as a convenience on clusters with a &quot;prefixNNN&quot; naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the hostlist foo[1,9].</p>
<p>Some examples of usage follow:</p>

<pre>Run command on foo01,foo02,...,foo05
    pdsh -w foo[01-05] command
Run command on foo7,foo9,foo10
	pdsh -w foo[7,9-10] command
Run command on foo0,foo4,foo5
	pdsh -w foo[0-5] -x foo[1-3] command
</pre>
<p>A suffix on the hostname is also supported:</p>

<pre>Run command on foo0-eth0,foo1-eth0,foo2-eth0,foo3-eth0
   pdsh -w foo[0-3]-eth0 command
</pre>
<p>As a reminder to the reader, some shells will interpret brackets ('[' and ']') for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes. For example, in tcsh, the first example above should be executed as:</p>
<p>	pdsh -w &quot;foo[01-05]&quot; command</p>
 <h2>ORIGIN</h2>
<p>Originally a rewrite of IBM dsh(1) by Jim Garlick &lt;garlick@llnl.gov&gt; on LLNL's ASCI Blue-Pacific IBM SP system. It is now used on Linux clusters at LLNL.</p>
 <h2>LIMITATIONS</h2>
<p>When using <b>ssh</b> for remote execution, expect the stderr of ssh to be folded in with that of the remote command. When invoked by <b>pdsh</b>, it is not possible for <b>ssh</b> to prompt for passwords if RSA/DSA keys are configured properly, etc.. For <b>ssh</b> implementations that suppport a connect timeout option, <b>pdsh</b> attempts to use that option to enforce the timeout (e.g. -oConnectTimeout=T for OpenSSH), otherwise connect timeouts are not supported when using <b>ssh</b>. Finally, there is no reliable way for <b>pdsh</b> to ensure that remote commands are actually terminated when using a command timeout. Thus if <i>-u</i> is used with <b>ssh</b> commands may be left running on remote hosts even after timeout has killed local <b>ssh</b> processes.</p>
<p>The number of nodes that <b>pdsh</b> can simultaneously execute remote jobs on is limited by the maximum number of threads that can be created concurrently, as well as the availability of reserved ports in the rsh module. On systems that implement Posix threads, the limit is typically defined by the constant PTHREADS_THREADS_MAX.</p>
  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rsh/">rsh</a>(1), <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <a href="/docs/linux/man/1-dshbak/">dshbak</a>(1), <a href="/docs/linux/man/1-pdcp/">pdcp</a>(1)</p>
