---
title: "dsh(1)"
name: "dsh"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dsh/"
description: "dsh – Distributed shell, or dancer's shell"
---

<p>dsh – Distributed shell, or dancer's shell</p> <h2>SYNOPSIS</h2>
<pre><code>dsh [-m machinename | -a | -g groupname] [-r remoteshellname] [-c | -w | -i | -F forklimit ] -- commandline</code></pre><h2>DESCRIPTION</h2>
<p><b>dsh</b> executes command remotely on several different machines at the same time. An utility to effectively do a <b>for a in $(seq 1 10); do rsh $a command; done</b> in bourne shell.</p>
 <h2>OPTIONS</h2>
<p>The options available are as follows.</p>
<dl> 
<dt><b>--verbose | -v</b></dt> 
<dd>Give verbose output of the execution process.</dd> 
<dt><b>--quiet | -q</b></dt> 
<dd>Makes output quieter.</dd> 
<dt><b>--machine | -m </b><i>[machinename[,machinename]*]</i></dt> 
<dd>Adds <i>machinename</i> to the list of machines that the command is exeuted. The syntax of <i>machinename</i> allows <i>username@machinename</i> where remote shell is invoked with the option to make it of <i>username.</i> <p>From version 0.21.4, it is possible to specify in the format of <i>username@machinename,username@machinename,username@machinename</i> so that multiple hosts can be specified with comma-delimited values.</p>  </dd> 
<dt><b>--all | -a </b></dt> 
<dd>Add all machines found in <b>/etc/dsh/machines.list</b> to the list of machines that the specified command is executed.  </dd> 
<dt><b>--group </b><i>groupname</i><b> | -g </b><i>groupname </i></dt> 
<dd>Add all machines found in <b>/etc/dsh/group/</b><i>groupname</i> to the list of machines that the specified command is executed. <p>If groupname is on the form <b>@netgroup</b> then the machines in the given netgroup is used to specify the list of machines to execute on.</p>  </dd> 
<dt><b>--file </b><i>machinefile</i><b> | -f </b><i>machinefile</i></dt> 
<dd>Add all machines found in the specified file to the list of machines that the specified command is executed. <p>The file should list one machine specification per line (with the same syntax as the <i>machinename</i> argument). Lines starting with &quot;#&quot; are ignored.</p> <p>From version 0.21.4, Specifying the same machine several times using any of the machine specification options will result in multiple invocations merged into one.</p>  </dd> 
<dt><b>--remoteshell </b><i>shellname </i><b>| -r </b><i>shellname </i></dt> 
<dd>Execute remote shell <i>shellname</i> as the remote shell. Usually any of &quot;rsh&quot;, &quot;remsh&quot; or &quot;ssh&quot; are available  </dd> 
<dt><b>--remoteshellopt </b><i>rshoption </i><b>| -o </b><i>rshoption </i></dt> 
<dd>Add one option <i>rshoption</i> to the list of options passed on to the remote shell.  </dd> 
<dt><b>--help | -h </b></dt> 
<dd>Output help message and exits.  </dd> 
<dt><b>--wait-shell | -w </b></dt> 
<dd>Executes on each machine and waits for the execution finishing before moving on to the next machine.  </dd> 
<dt><b>--concurrent-shell | -c </b></dt> 
<dd>Executes shell concurrently.  </dd> 
<dt><b>--show-machine-names | -M </b></dt> 
<dd>Prepends machine names on the standard output. Useful to be used in conjunction with the <b>--concurrent-shell</b> option so that the output is slightly more parsable.  </dd> 
<dt><b>--hide-machine-names | -H </b></dt> 
<dd>Do not prepend machine names on the standard output.  </dd> 
<dt><b>--duplicate-input | -i </b></dt> 
<dd>Duplicates the input to dsh process to individual process that are remotely invoked. Needs to have <b>--concurrent-shell</b> set. <p>Due to limitations in current implementation, it is only useful for running shell. Terminate the shell session with ctrl-D.</p>  </dd> 
<dt><b>--bufsize | -b [</b><i>buffer-size in bytes</i><b>]</b></dt> 
<dd>Sets the buffer size used in replicating input for <b>--duplicate-input</b> option.  </dd> 
<dt><b>--version | -V </b></dt> 
<dd>Outputs version information and exits.  </dd> 
<dt><b>--num-topology | -N </b></dt> 
<dd>Changes the current topology from 1. 1 is the default behavior of spawning the shell from one node to every node. Changing the number to a value greater than 2 would result in dsh being spawned on other machines as well.  </dd> 
<dt><b>--forklimit | -F </b><i>fork limit</i></dt> 
<dd>Similar to <b>-c</b> with a limit on the number of simultaneous connections. dsh will wait before creating new connection if the limit is reached. Useful when the number of nodes to be accessed is going somewhere above 200, and using <b>-N</b> option is not possible.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The first non-zero exit code of child processes is returned, or zero if none returned non-zero exit code.</p>
<p>1 if error is found in command-line specifications. 2 if signal is received from child processes.</p>

 <h2>EXAMPLES</h2>
<dl> 
<dt><b>dsh -a w </b></dt> 
<dd>Shows list of users logged in on all workstations.</dd> 
<dt><b>dsh -r ssh -a -- w </b></dt> 
<dd>Shows list of users logged in on all workstations, and use ssh command to connect. (It should be of note that when using ssh, ssh-agent is handy.)</dd> 
<dt><b>dsh -r ssh -m node1 -m node2 -c -- 'echo $HOSTNAME $(cat/proc/loadavg )'</b></dt> 
<dd>Shows the load average of machines node1 and node2.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dsh/machines.list | $(HOME)/.dsh/machines.list</b></dt> 
<dd>List of machine names to be used for when <b>-a</b> command-line option is specified.</dd> 
<dt><b>/etc/dsh/group/</b><i>groupname</i><b> | $(HOME)/.dsh/group/</b><i>groupname</i></dt> 
<dd>List of machine names to be used for when <b>-g </b><i>groupname</i> command-line option is specified.</dd> 
<dt><b>/etc/dsh/dsh.conf | $(HOME)/.dsh/dsh.conf </b></dt> 
<dd>Configuration file containing the day-to-day default.</dd>
</dl> <h2>BUGS</h2>
<p>There should be a <b>dcp</b> for copying files to remote systems.</p>
<p>Configuration files should really be able to do something more than it does now.</p>
 <h2>AUTHOR</h2>
<p>Junichi Uekawa (dancer@debian.org)</p>
<p>Upstream page is available at <b>http://www.netfort.gr.jp/~dancer/software/dsh.html</b></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsh/">rsh</a></b>(1), <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b>remsh</b>(1), <b>dsh.conf</b>(5), <b><a href="/docs/linux/man/1-cssh/">cssh</a></b>(1), <b>dish</b>(1), <b><a href="/docs/linux/man/1-pssh/">pssh</a></b>(1), <b>taktuk</b>(1) </p>
