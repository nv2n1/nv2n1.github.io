---
title: "parallel-ssh(1)"
name: "parallel-ssh"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parallel-ssh/"
description: "parallel-ssh – parallel ssh program"
---

<p>parallel-ssh – parallel ssh program</p>

 <h2>SYNOPSIS</h2>
<p>parallel-ssh [-vAiIP] [-h hosts_file] [-H [user@]host[:port]] [-g pattern] [-l user] [-p par] [-o outdir] [-e errdir] [-t timeout] [-O options] [-x args] [-X arg] command ...</p><p>parallel-ssh -I [-vAiIP] [-h hosts_file] [-H [user@]host[:port]] [-g pattern] [-l user] [-p par] [-o outdir] [-e errdir] [-t timeout] [-O options] [-x args] [-X arg] [command ...]</p><h2>DESCRIPTION</h2>
<p><b>parallel-ssh</b> is a program for executing ssh in parallel on a number of hosts. It provides features such as sending input to all of the processes, passing a password to ssh, saving output to files, and timing out.</p>
<p>The PSSH_NODENUM, PSSH_NUMNODES, PSSH_HOST environment variables are sent to the remote host. The PSSH_NODENUM variable is assigned a unique number for each ssh connection, starting with 0 and counting up. The PSSH_NUMNODES variable is assigned the total number of node being used. The PSSH_HOST variable is assigned the name of the host as specified in the hosts list. Note that sshd drops environment variables by default, so sshd_config on the remote host must include the line:</p>
<p>AcceptEnv PSSH_NODENUM PSSH_NUMNODES PSSH_HOST</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b><i> host_file</i></dt> 
 
<dt><b>--hosts</b><i> host_file</i></dt> 
<dd>Read hosts from the given <i>host_file</i>. Lines in the host file are of the form [<i>user</i>@]<i>host</i>[:<i>port</i>] and can include blank lines and comments (lines beginning with &quot;#&quot;). If multiple host files are given (the <b>-h</b> option is used more than once), then parallel-ssh behaves as though these files were concatenated together. If a host is specified multiple times, then parallel-ssh will connect the given number of times.  </dd> 
<dt><b>-H</b></dt> 
<dd>[<i>user</i>@]<i>host</i>[:<i>port</i>]</dd> 
<dt><b>--host</b></dt> 
<dd>[<i>user</i>@]<i>host</i>[:<i>port</i>]</dd> 
<dt><b>-H</b></dt> 
<dd>&quot;[<i>user</i>@]<i>host</i>[:<i>port</i>] [ [<i>user</i>@]<i>host</i>[:<i>port</i> ] ... ]&quot;</dd> 
<dt><b>--host</b></dt> 
<dd>&quot;[<i>user</i>@]<i>host</i>[:<i>port</i>] [ [<i>user</i>@]<i>host</i>[:<i>port</i> ] ... ]&quot;</dd>
<dd>Add the given host strings to the list of hosts. This option may be given multiple times, and may be used in conjunction with the <b>-h</b> option.  </dd></dl>
<dl> 
<dt><b>-g</b><i> pattern</i></dt> 
 
<dt><b>--host-glob</b><i> pattern</i></dt> 
<dd>Filter hosts with glob pattern <i>pattern</i>. This uses the same syntax as shell globs. Make sure to quote the pattern to prevent shell from expanding it. Examples are &quot;*web*&quot; and &quot;company_*&quot;.  </dd> 
<dt><b>-l</b><i> user</i></dt> 
 
<dt><b>--user</b><i> user</i></dt> 
<dd>Use the given username as the default for any host entries that don't specifically specify a user.  </dd> 
<dt><b>-p</b><i> parallelism</i></dt> 
 
<dt><b>--par</b><i> parallelism</i></dt> 
<dd>Use the given number as the maximum number of concurrent connections.  </dd> 
<dt><b>-t</b><i> timeout</i></dt> 
 
<dt><b>--timeout</b><i> timeout</i></dt> 
<dd>Make connections time out after the given number of seconds. With a value of 0, parallel-ssh will not timeout any connections.  </dd> 
<dt><b>-o</b><i> outdir</i></dt> 
 
<dt><b>--outdir</b><i> outdir</i></dt> 
<dd>Save standard output to files in the given directory. Filenames are of the form [<i>user</i>@]<i>host</i>[:<i>port</i>][.<i>num</i>] where the user and port are only included for hosts that explicitly specify them. The number is a counter that is incremented each time for hosts that are specified more than once.  </dd> 
<dt><b>-e</b><i> errdir</i></dt> 
 
<dt><b>--errdir</b><i> errdir</i></dt> 
<dd>Save standard error to files in the given directory. Filenames are of the same form as with the <b>-o</b> option.  </dd> 
<dt><b>-x</b><i> args</i></dt> 
 
<dt><b>--extra-args</b><i> args</i></dt> 
<dd>Passes extra SSH command-line arguments (see the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) man page for more information about SSH arguments). This option may be specified multiple times. The arguments are processed to split on whitespace, protect text within quotes, and escape with backslashes. To pass arguments without such processing, use the <b>-X</b> option instead.  </dd> 
<dt><b>-X</b><i> arg</i></dt> 
 
<dt><b>--extra-arg</b><i> arg</i></dt> 
<dd>Passes a single SSH command-line argument (see the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) man page for more information about SSH arguments). Unlike the <b>-x</b> option, no processing is performed on the argument, including word splitting. To pass multiple command-line arguments, use the option once for each argument.  </dd> 
<dt><b>-O</b><i> options</i></dt> 
 
<dt><b>--options</b><i> options</i></dt> 
<dd>SSH options in the format used in the SSH configuration file (see the <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5) man page for more information). This option may be specified multiple times.  </dd> 
<dt><b>-A</b></dt> 
 
<dt><b>--askpass</b></dt> 
<dd>Prompt for a password and pass it to ssh. The password may be used for either to unlock a key or for password authentication. The password is transferred in a fairly secure manner (e.g., it will not show up in argument lists). However, be aware that a root user on your system could potentially intercept the password.  </dd> 
<dt><b>-i</b></dt> 
 
<dt><b>--inline</b></dt> 
<dd>Display standard output and standard error as each host completes.  </dd> 
<dt><b>--inline-stdout</b></dt> 
<dd>Display standard output (but not standard error) as each host completes.  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Include error messages from ssh with the <b>-i</b> and <b>-e</b> options.  </dd> 
<dt><b>-I</b></dt> 
 
<dt><b>--send-input</b></dt> 
<dd>Read input and send to each ssh process. Since ssh allows a command script to be sent on standard input, the <b>-I</b> option may be used in lieu of the command argument.  </dd> 
<dt><b>-P</b></dt> 
 
<dt><b>--print</b></dt> 
<dd>Display output as it arrives. This option is of limited usefulness because output from different hosts are interleaved.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Connect to host1 and host2, and print &quot;hello, world&quot; from each:</p>
<p>parallel-ssh -i -H &quot;host1 host2&quot; echo &quot;hello, world&quot;</p>

<p>Print &quot;hello, world&quot; from each host specified in the file hosts.txt:</p>
<p>parallel-ssh -i -h hosts.txt echo &quot;hello, world&quot;</p>

<p>Run a command as root with a prompt for the root password:</p>
<p>parallel-ssh -i -h hosts.txt -A -l root echo hi</p>

<p>Run a long command without timing out:</p>
<p>parallel-ssh -i -h hosts.txt -t 0 sleep 10000</p>

<p>If the file hosts.txt has a large number of entries, say 100, then the parallelism option may also be set to 100 to ensure that the commands are run concurrently:</p>
<p>parallel-ssh -i -h hosts.txt -p 100 -t 0 sleep 10000</p>

<p>Run a command without checking or saving host keys:</p>
<p>parallel-ssh -i -H host1 -H host2 -x &quot;-O StrictHostKeyChecking=no -O UserKnownHostsFile=/dev/null -O GlobalKnownHostsFile=/dev/null&quot; echo hi</p>

<p>Print the node number for each connection (this will print 0, 1, and 2):</p>
<p>parallel-ssh -i -H host1 -H host1 -H host2 'echo $PSSH_NODENUM'</p>
 <h2>TIPS</h2>
<p>If you have a set of hosts that you connect to frequently with specific options, it may be helpful to create an alias such as:</p>
<p>alias parallel-ssh_servers=&quot;parallel-ssh -h /path/to/server_list.txt -l root -A&quot;</p>

<p>Note that when an ssh command is terminated, it does not kill remote processes (OpenSSH bug #396 has been open since 2002). One workaround is to instruct ssh to allocate a pseudo-terminal, which makes it behave more like a normal interactive ssh session. To do this, use parallel-ssh's &quot;-x&quot; option to pass &quot;-tt&quot; to ssh. For example:</p>
<p>parallel-ssh -i -x &quot;-tt&quot; -h hosts.txt -t 10 sleep 1000</p><p>will ensure that all of the sleep commands will terminate (with SIGHUP) after the 10 second timeout.</p>
<p>By default, ssh uses full buffering for non-interactive commands. Line buffering may be preferable to full buffering if you intend to look at the files in an output directory as a command is running. To switch ssh to use line buffering, use its &quot;-tt&quot; option (which allocates a pseudo-terminal) using the &quot;-x&quot; option in parallel-ssh.</p>

<p>The ssh_config file can include an arbitrary number of Host sections. Each host entry specifies ssh options which apply only to the given host. Host definitions can even behave like aliases if the HostName option is included. This ssh feature, in combination with parallel-ssh host files, provides a tremendous amount of flexibility.</p>

 <h2>EXIT STATUS</h2>
<p>The exit status codes from parallel-ssh are as follows:</p>

<dl> 
<dt><b>0</b></dt> 
<dd>Success  </dd> 
<dt><b>1</b></dt> 
<dd>Miscellaneous error  </dd> 
<dt><b>2</b></dt> 
<dd>Syntax or usage error  </dd> 
<dt><b>3</b></dt> 
<dd>At least one process was killed by a signal or timed out.  </dd> 
<dt><b>4</b></dt> 
<dd>All processes completed, but at least one ssh process reported an error (exit status 255).  </dd> 
<dt><b>5</b></dt> 
<dd>There were no ssh errors, but at least one remote command had a non-zero exit status.   </dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Brent N. Chun &lt;bnc@theether.org&gt; and Andrew McNabb &lt;amcnabb@mcnabbs.org&gt;.</p>
<p>https://github.com/lilydjwg/parallel-ssh</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5), <b>parallel-scp</b>(1), <b>parallel-rsync</b>(1), <b>parallel-slurp</b>(1), <b>parallel-nuke</b>(1),</p>
