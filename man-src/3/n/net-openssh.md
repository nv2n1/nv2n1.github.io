---
title: "Net::OpenSSH(3)"
name: "net-openssh"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh/"
description: "Net::OpenSSH – Perl SSH client package implemented on top of OpenSSH"
---

<p>Net::OpenSSH – Perl SSH client package implemented on top of OpenSSH</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH;
  my $ssh = Net::OpenSSH-&gt;new($host);
  $ssh-&gt;error and
    die "Couldn't establish SSH connection: ". $ssh-&gt;error;
  $ssh-&gt;system("ls /tmp") or
    die "remote command failed: " . $ssh-&gt;error;
  my @ls = $ssh-&gt;capture("ls");
  $ssh-&gt;error and
    die "remote ls command failed: " . $ssh-&gt;error;
  my ($out, $err) = $ssh-&gt;capture2("find /root");
  $ssh-&gt;error and
    die "remote find command failed: " . $ssh-&gt;error;
  my ($rin, $pid) = $ssh-&gt;pipe_in("cat &gt;/tmp/foo") or
    die "pipe_in method failed: " . $ssh-&gt;error;
  print $rin "hello\n";
  close $rin;
  my ($rout, $pid) = $ssh-&gt;pipe_out("cat /tmp/foo") or
    die "pipe_out method failed: " . $ssh-&gt;error;
  while (&lt;$rout&gt;) { print }
  close $rout;
  my ($in, $out ,$pid) = $ssh-&gt;open2("foo");
  my ($pty, $pid) = $ssh-&gt;open2pty("foo");
  my ($in, $out, $err, $pid) = $ssh-&gt;open3("foo");
  my ($pty, $err, $pid) = $ssh-&gt;open3pty("login");
  my $sftp = $ssh-&gt;sftp();
  $sftp-&gt;error and die "SFTP failed: " . $sftp-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Net::OpenSSH is a secure shell client package implemented on top of OpenSSH binary client (&quot;ssh&quot;).</p> <h3>Under the hood</h3>
<p>This package is implemented around the multiplexing feature found in later versions of OpenSSH. That feature allows one to run several sessions over a single SSH connection (OpenSSH 4.1 was the first one to provide all the required functionality).</p>
<p>When a new Net::OpenSSH object is created, the OpenSSH &quot;ssh&quot; client is run in master mode, establishing a persistent (for the lifetime of the object) connection to the server.</p>
<p>Then, every time a new operation is requested a new &quot;ssh&quot; process is started in slave mode, effectively reusing the master SSH connection to send the request to the remote side.</p> <h3>Net::OpenSSH Vs. Net::SSH::.* modules</h3>
<p>Why should you use Net::OpenSSH instead of any of the other Perl SSH clients available?</p>
<p>Well, this is my (biased) opinion:</p>
<p>Net::SSH::Perl is not well maintained nowadays (update: a new maintainer has stepped in so this situation could change!!!), requires a bunch of modules (some of them very difficult to install) to be acceptably efficient and has an API that is limited in some ways.</p>
<p>Net::SSH2 is much better than Net::SSH::Perl, but not completely stable yet. It can be very difficult to install on some specific operating systems and its API is also limited, in the same way as Net::SSH::Perl.</p>
<p>Using Net::SSH::Expect, in general, is a bad idea. Handling interaction with a shell via Expect in a generic way just can not be reliably done.</p>
<p>Net::SSH is just a wrapper around any SSH binary commands available on the machine. It can be very slow as they establish a new SSH connection for every operation performed.</p>
<p>In comparison, Net::OpenSSH is a pure perl module that does not have any mandatory dependencies (obviously, besides requiring OpenSSH binaries).</p>
<p>Net::OpenSSH has a very perlish interface. Most operations are performed in a fashion very similar to that of the Perl builtins and common modules (e.g. IPC::Open2).</p>
<p>It is also very fast. The overhead introduced by launching a new ssh process for every operation is not appreciable (at least on my Linux box). The bottleneck is the latency intrinsic to the protocol, so Net::OpenSSH is probably as fast as an SSH client can be.</p>
<p>Being based on OpenSSH is also an advantage: a proved, stable, secure (to paranoid levels), inseparably and well maintained implementation of the SSH protocol is used.</p>
<p>On the other hand, Net::OpenSSH does not work on Windows, not even under Cygwin.</p>
<p>Net::OpenSSH specifically requires the OpenSSH SSH client (AFAIK, the multiplexing feature is not available from any other SSH client). However, note that it will interact with any server software, not just servers running OpenSSH &quot;sshd&quot;.</p>
<p>For password authentication, IO::Pty has to be installed. Other modules and binaries are also required to implement specific functionality (for instance Net::SFTP::Foreign, Expect or <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)).</p>
<p>Net::OpenSSH and Net::SSH2 do not support version 1 of the SSH protocol.</p> <h2>API</h2> <h3>Optional arguments</h3>
<p>Almost all methods in this package accept as first argument an optional reference to a hash containing parameters (&quot;\%opts&quot;). For instance, these two method calls are equivalent:</p>

<pre>  my $out1 = $ssh-&gt;capture(@cmd);
  my $out2 = $ssh-&gt;capture({}, @cmd);
</pre> <h3>Error handling</h3>
<p>Most methods return undef (or an empty list) to indicate failure.</p>
<p>The &quot;error&quot; method can always be used to explicitly check for errors. For instance:</p>

<pre>  my ($output, $errput) = $ssh-&gt;capture2({timeout =&gt; 1}, &quot;find /&quot;);
  $ssh-&gt;error and die &quot;ssh failed: &quot; . $ssh-&gt;error;
</pre> <h3>Net::OpenSSH methods</h3>
<p>These are the methods provided by the package:</p>
<dl> 
<dt>Net::OpenSSH-&gt;new($host, %opts)</dt> 
<dd>Creates a new SSH master connection <p>$host can be a hostname or an IP address. It may also contain the name of the user, her password and the TCP port number where the server is listening:</p>  <pre>   my $ssh1 = Net::OpenSSH-&gt;new('jack@foo.bar.com');
   my $ssh2 = Net::OpenSSH-&gt;new('jack:secret@foo.bar.com:10022');
   my $ssh3 = Net::OpenSSH-&gt;new('jsmith@2001:db8::1428:57ab'); # IPv6
    </pre> <p>IPv6 addresses may optionally be enclosed in brackets:</p>  <pre>   my $ssh4 = Net::OpenSSH-&gt;new('jsmith@[::1]:1022');
    </pre> <p>This method always succeeds in returning a new object. Error checking has to be performed explicitly afterwards:</p>  <pre>  my $ssh = Net::OpenSSH-&gt;new($host, %opts);
  $ssh-&gt;error and die &quot;Can't ssh to $host: &quot; . $ssh-&gt;error;
    </pre> <p>If you have problems getting Net::OpenSSH to connect to the remote host read the troubleshooting chapter near the end of this document.</p> <p>Accepted options:</p> </dd>
</dl> <dl> 
<dt>user =&gt; $user_name</dt> 
<dd>Login name</dd> 
<dt>port =&gt; $port</dt> 
<dd>TCP port number where the server is running</dd> 
<dt>password =&gt; $password</dt> 
<dd>User given password for authentication. <p>Note that using password authentication in automated scripts is a very bad idea. When possible, you should use public key authentication instead.</p> </dd> 
<dt>passphrase =&gt; $passphrase</dt> 
<dd>Uses given passphrase to open private key.</dd> 
<dt>key_path =&gt; $private_key_path</dt> 
<dd>Uses the key stored on the given file path for authentication.</dd> 
<dt>gateway =&gt; $gateway</dt> 
<dd>If the given argument is a gateway object as returned by &quot;find_gateway&quot; in Net::OpenSSH::Gateway method, use it to connect to the remote host. <p>If it is a hash reference, call the &quot;find_gateway&quot; method first.</p> <p>For instance, the following code fragments are equivalent:</p>  <pre>  my $gateway = Net::OpenSSH::Gateway-&gt;find_gateway(
          proxy =&gt; 'http://proxy.corporate.com');
  $ssh = Net::OpenSSH-&gt;new($host, gateway =&gt; $gateway);
    </pre> <p>and</p>  <pre>  $ssh = Net::OpenSSH-&gt;new($host,
          gateway =&gt; { proxy =&gt; 'http://proxy.corporate.com'});
    </pre> </dd> 
<dt>proxy_command =&gt; $proxy_command</dt> 
<dd>Use the given command to establish the connection to the remote host (see &quot;ProxyCommand&quot; on <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5)).</dd> 
<dt>batch_mode =&gt; 1</dt> 
<dd>Disables querying the user for password and passphrases.</dd> 
<dt>ctl_dir =&gt; $path</dt> 
<dd>Directory where the SSH master control socket will be created. <p>This directory and its parents must be writable only by the current effective user or root, otherwise the connection will be aborted to avoid insecure operation.</p> <p>By default &quot;~/.libnet-openssh-perl&quot; is used.</p> </dd> 
<dt>ctl_path =&gt; $path</dt> 
<dd>Path to the SSH master control socket. <p>Usually this option should be avoided as the module is able to pick an unused socket path by itself. An exception to that rule is when the &quot;external_master&quot; feature is enabled.</p> <p>Note that the length of the path is usually limited to between 92 and 108 bytes, depending of the underlying operating system.</p> </dd> 
<dt>ssh_cmd =&gt; $cmd</dt> 
<dd>Name or full path to OpenSSH &quot;ssh&quot; binary. For instance:  <pre>  my $ssh = Net::OpenSSH-&gt;new($host, ssh_cmd =&gt; '/opt/OpenSSH/bin/ssh');
    </pre> </dd> 
<dt>scp_cmd =&gt; $cmd</dt> 
<dd>Name or full path to OpenSSH &quot;scp&quot; binary. <p>By default it is inferred from the &quot;ssh&quot; one.</p> </dd> 
<dt>rsync_cmd =&gt; $cmd</dt> 
<dd>Name or full path to &quot;rsync&quot; binary. Defaults to &quot;rsync&quot;.</dd> 
<dt>remote_shell =&gt; $name</dt> 
<dd>Name of the remote shell. Used to select the argument quoter backend.</dd> 
<dt>timeout =&gt; $timeout</dt> 
<dd>Maximum acceptable time that can elapse without network traffic or any other event happening on methods that are not immediate (for instance, when establishing the master SSH connection or inside methods &quot;capture&quot;, &quot;system&quot;, &quot;scp_get&quot;, etc.). <p>See also &quot;Timeouts&quot;.</p> </dd> 
<dt>kill_ssh_on_timeout =&gt; 1</dt> 
<dd>This option tells Net::OpenSSH to kill the local slave SSH process when some operation times out. <p>See also &quot;Timeouts&quot;.</p> </dd> 
<dt>strict_mode =&gt; 0</dt> 
<dd>By default, the connection will be aborted if the path to the socket used for multiplexing is found to be non-secure (for instance, when any of the parent directories is writable by other users). <p>This option can be used to disable that feature. Use with care!!!</p> </dd> 
<dt>async =&gt; 1</dt> 
<dd>By default, the constructor waits until the multiplexing socket is available. That option can be used to defer the waiting until the socket is actually used. <p>For instance, the following code connects to several remote machines in parallel:</p>  <pre>  my (%ssh, %ls);
  # multiple connections are established in parallel:
  for my $host (@hosts) {
      $ssh{$host} = Net::OpenSSH-&gt;new($host, async =&gt; 1);
  }
  # then to run some command in all the hosts (sequentially):
  for my $host (@hosts) {
      $ssh{$host}-&gt;system('ls /');
  }
    </pre> </dd> 
<dt>connect =&gt; 0</dt> 
<dd>Do not launch the master SSH process yet.</dd> 
<dt>master_opts =&gt; [...]</dt> 
<dd>Additional options to pass to the &quot;ssh&quot; command when establishing the master connection. For instance:  <pre>  my $ssh = Net::OpenSSH-&gt;new($host,
      master_opts =&gt; [-o =&gt; &quot;ProxyCommand corkscrew httpproxy 8080 $host&quot;]);
    </pre> </dd> 
<dt>default_ssh_opts =&gt; [...]</dt> 
<dd>Default slave SSH command line options for &quot;open_ex&quot; and derived methods. <p>For instance:</p>  <pre>  my $ssh = Net::OpenSSH-&gt;new($host,
      default_ssh_opts =&gt; [-o =&gt; &quot;ConnectionAttempts=0&quot;]);
    </pre> </dd> 
<dt>forward_agent =&gt; 1</dt> 
 
<dt>forward_agent =&gt; 'always'</dt> 
<dd>Enables forwarding of the authentication agent. <p>When &quot;always&quot; is passed as the argument, agent forwarding will be enabled by default in all the channels created from the object. Otherwise, it will have to be explicitly requested when calling the channel creating methods (i.e. &quot;open_ex&quot; and its derivations).</p> <p>This option can not be used when passing a passphrase (via &quot;passphrase&quot;) to unlock the login private key.</p> <p>Note that Net::OpenSSH will not run &quot;ssh-agent&quot; for you. This has to be done ahead of time and the environment variable &quot;SSH_AUTH_SOCK&quot; set pointing to the proper place.</p> </dd> 
<dt>forward_X11 =&gt; 1</dt> 
<dd>Enables forwarding of the X11 protocol</dd> 
<dt>default_stdin_fh =&gt; $fh</dt> 
 
<dt>default_stdout_fh =&gt; $fh</dt> 
 
<dt>default_stderr_fh =&gt; $fh</dt> 
<dd>Default I/O streams for &quot;open_ex&quot; and derived methods (currently, that means any method but &quot;pipe_in&quot; and &quot;pipe_out&quot; and I plan to remove those exceptions soon!). <p>For instance:</p>  <pre>  open my $stderr_fh, '&gt;&gt;', '/tmp/$host.err' or die ...;
  open my $stdout_fh, '&gt;&gt;', '/tmp/$host.log' or die ...;
  my $ssh = Net::OpenSSH-&gt;new($host, default_stderr_fh =&gt; $stderr_fh,
                                     default_stdout_fh =&gt; $stdout_fh);
  $ssh-&gt;error and die &quot;SSH connection failed: &quot; . $ssh-&gt;error;
  $ssh-&gt;scp_put(&quot;/foo/bar*&quot;, &quot;/tmp&quot;)
    or die &quot;scp failed: &quot; . $ssh-&gt;error;
    </pre> </dd> 
<dt>default_stdin_file = $fn</dt> 
 
<dt>default_stdout_file = $fn</dt> 
 
<dt>default_stderr_file = $fn</dt> 
<dd>Opens the given file names and use them as the defaults.</dd> 
<dt>master_stdout_fh =&gt; $fh</dt> 
 
<dt>master_stderr_fh =&gt; $fh</dt> 
<dd>Redirect corresponding stdio streams of the master SSH process to given filehandles.</dd> 
<dt>master_stdout_discard =&gt; $bool</dt> 
 
<dt>master_stderr_discard =&gt; $bool</dt> 
<dd>Discard corresponding stdio streams.</dd> 
<dt>expand_vars =&gt; $bool</dt> 
<dd>Activates variable expansion inside command arguments and file paths. <p>See &quot;Variable expansion&quot; below.</p> </dd> 
<dt>vars =&gt; \%vars</dt> 
<dd>Initial set of variables.</dd> 
<dt>external_master =&gt; 1</dt> 
<dd>Instead of launching a new OpenSSH client in master mode, the module tries to reuse an already existent one. &quot;ctl_path&quot; must also be passed when this option is set. See also &quot;get_ctl_path&quot;. <p>Example:</p>  <pre>  $ssh = Net::OpenSSH-&gt;new('foo', external_master =&gt; 1, ctl_path = $path);
    </pre> <p>When &quot;external_master&quot; is set, the hostname argument becomes optional (0.0.0.0 is passed to OpenSSH which does not use it at all).</p> </dd> 
<dt>default_encoding =&gt; $encoding</dt> 
 
<dt>default_stream_encoding =&gt; $encoding</dt> 
 
<dt>default_argument_encoding =&gt; $encoding</dt> 
<dd>Set default encodings. See &quot;Data encoding&quot;.</dd> 
<dt>password_prompt =&gt; $string</dt> 
 
<dt>password_prompt =&gt; $re</dt> 
<dd>By default, when using password authentication, the module expects the remote side to send a password prompt matching &quot;/[?:]/&quot;. <p>This option can be used to override that default for the rare cases when a different prompt is used.</p> <p>Examples:</p>  <pre>   password_prompt =&gt; ']'; # no need to escape ']'
   password_prompt =&gt; qr/[:?&gt;]/;
    </pre> </dd> 
<dt>login_handler =&gt; \&amp;custom_login_handler</dt> 
<dd>Some remote SSH server may require a custom login/authentication interaction not natively supported by Net::OpenSSH. In that cases, you can use this option to replace the default login logic. <p>The callback will be invoked repeatedly as &quot;custom_login_handler($ssh, $pty, $data)&quot; where $ssh is the current Net::OpenSSH object, &quot;pty&quot; a IO::Pty object attached to the slave &quot;ssh&quot; process tty and $data a reference to an scalar you can use at will.</p> <p>The login handler must return 1 after the login process has completed successfully or 0 in case it still needs to do something else. If some error happens, it must die.</p> <p>Note, that blocking operations should not be performed inside the login handler (at least if you want the &quot;async&quot; and &quot;timeout&quot; features to work).</p> <p>See also the sample script &quot;login_handler.pl&quot; in the &quot;examples&quot; directory.</p> <p>Usage of this option is incompatible with the &quot;password&quot; and &quot;passphrase&quot; options, you will have to handle password or passphrases from the custom handler yourself.</p> </dd> 
<dt>master_setpgrp =&gt; 1</dt> 
<dd>When this option is set, the master process is run as a different process group. As a consequence it will not die when the user presses Ctrl-C at the terminal. <p>In order to allow the master SSH process to request any information from the user, the module may set it as the terminal controlling process while the connection is established (using &quot;tcsetpgrp&quot; in POSIX). Afterwards, the terminal controlling process is reset.</p> <p>This feature is highly experimental. Report any problems you may find, please.</p> </dd> 
<dt>master_pty_force =&gt; 1</dt> 
<dd>By default, Net::OpenSSH attaches the master SSH process to a pty only when some kind of interactive authentication is requested. If this flag is set a pty will be attached always. <p>That allows to get better diagnostics for some kind of errors (as for instance, bad host keys) and also allows to retrieve the pty log using get_master_pty_log.</p> </dd>
</dl> 
<dl> 
<dt>$ssh-&gt;error</dt> 
<dd>Returns the error condition for the last performed operation. <p>The returned value is a dualvar as $! (see &quot;$!&quot; in perlvar) that renders an informative message when used in string context or an error number in numeric context (error codes appear in Net::OpenSSH::Constants).</p> </dd> 
<dt>$ssh-&gt;get_master_pty_log</dt> 
<dd>In order to handle password authentication or entering the passphrase for a private key, Net::OpenSSH may run the master SSH process attached to a pty. <p>In that case and after a constructor call returns a connection failure error, this method can be called to retrieve the output captured at the pty (the log is discarded when the connection is established successfully).</p> <p>Any data consumed from the pty by custom login handlers will be missing from the the returned log.</p> </dd> 
<dt>$ssh-&gt;get_user</dt> 
 
<dt>$ssh-&gt;get_host</dt> 
 
<dt>$ssh-&gt;get_port</dt> 
<dd>Return the corresponding SSH login parameters.</dd> 
<dt>$ssh-&gt;get_ctl_path</dt> 
<dd>Returns the path to the socket where the OpenSSH master process listens for new multiplexed connections.</dd> 
<dt>($in, $out, $err, $pid) = $ssh-&gt;open_ex(\%opts, @cmd)</dt> 
<dd><i>Note: this is a low level method which, probably, you do</i> <i>not need to use!</i> <p>That method starts the command @cmd on the remote machine creating new pipes for the IO channels as specified on the %opts hash.</p> <p>If @cmd is omitted, the remote user shell is run.</p> <p>Returns four values, the first three ($in, $out and $err) correspond to the local side of the pipes created (they can be undef) and the fourth ($pid) to the PID of the new SSH slave process. An empty list is returned on failure.</p> <p>Note that &quot;waitpid&quot; has to be used afterwards to reap the slave SSH process.</p> <p>Accepted options:</p> </dd>
</dl> <dl> 
<dt>stdin_pipe =&gt; 1</dt> 
<dd>Creates a new pipe and connects the reading side to the stdin stream of the remote process. The writing side is returned as the first value ($in).</dd> 
<dt>stdin_pty =&gt; 1</dt> 
<dd>Similar to &quot;stdin_pipe&quot;, but instead of a regular pipe it uses a pseudo-tty (pty). <p>Note that on some operating systems (e.g. HP-UX, AIX), ttys are not reliable. They can overflow when large chunks are written or when data is written faster than it is read.</p> </dd> 
<dt>stdin_fh =&gt; $fh</dt> 
<dd>Duplicates $fh and uses it as the stdin stream of the remote process.</dd> 
<dt>stdin_file =&gt; $filename</dt> 
 
<dt>stdin_file =&gt; \@open_args</dt> 
<dd>Opens the file of the given name for reading and uses it as the remote process stdin stream. <p>If an array reference is passed its contents are used as the arguments for the underlying open call. For instance:</p>  <pre>  $ssh-&gt;system({stdin_file =&gt; ['-|', 'gzip -c -d file.gz']}, $rcmd);
    </pre> </dd> 
<dt>stdin_discard =&gt; 1</dt> 
<dd>Uses /dev/null as the remote process stdin stream.</dd> 
<dt>stdout_pipe =&gt; 1</dt> 
<dd>Creates a new pipe and connects the writing side to the stdout stream of the remote process. The reading side is returned as the second value ($out).</dd> 
<dt>stdout_pty =&gt; 1</dt> 
<dd>Connects the stdout stream of the remote process to the pseudo-pty. This option requires &quot;stdin_pty&quot; to be also set.</dd> 
<dt>stdout_fh =&gt; $fh</dt> 
<dd>Duplicates $fh and uses it as the stdout stream of the remote process.</dd> 
<dt>stdout_file =&gt; $filename</dt> 
 
<dt>stdout_file =&gt; \@open_args</dt> 
<dd>Opens the file of the given filename and redirect stdout there.</dd> 
<dt>stdout_discard =&gt; 1</dt> 
<dd>Uses /dev/null as the remote process stdout stream.</dd> 
<dt>stdinout_socket =&gt; 1</dt> 
<dd>Creates a new socketpair, attaches the stdin an stdout streams of the slave SSH process to one end and returns the other as the first value ($in) and undef for the second ($out). <p>Example:</p>  <pre>  my ($socket, undef, undef, $pid) = $ssh-&gt;open_ex({stdinout_socket =&gt; 1},
                                                   '/bin/netcat $dest');
    </pre> <p>See also &quot;open2socket&quot;.</p> </dd> 
<dt>stdinout_dpipe =&gt; $cmd</dt> 
 
<dt>stdinout_dpipe =&gt; \@cmd</dt> 
<dd>Runs the given command locally attaching its stdio streams to those of the remote SSH command. Conceptually it is equivalent to the <b>dpipe</b>(1) shell command.</dd> 
<dt>stderr_pipe =&gt; 1</dt> 
<dd>Creates a new pipe and connects the writing side to the stderr stream of the remote process. The reading side is returned as the third value ($err). <p>Example:</p>  <pre>  my $pid = $ssh-&gt;open_ex({stdinout_dpipe =&gt; 'vncviewer -stdio'},
                          x11vnc =&gt; '-inetd');
    </pre> </dd> 
<dt>stderr_fh =&gt; $fh</dt> 
<dd>Duplicates $fh and uses it as the stderr stream of the remote process.</dd> 
<dt>stderr_file =&gt; $filename</dt> 
<dd>Opens the file of the given name and redirects stderr there.</dd> 
<dt>stderr_to_stdout =&gt; 1</dt> 
<dd>Makes stderr point to stdout.</dd> 
<dt>tty =&gt; $bool</dt> 
<dd>Tells &quot;ssh&quot; to allocate a pseudo-tty for the remote process. By default, a tty is allocated if remote command stdin stream is attached to a tty. <p>When this flag is set and stdin is not attached to a tty, the ssh master and slave processes may generate spurious warnings about failed tty operations. This is caused by a bug present in older versions of OpenSSH.</p> </dd> 
<dt>close_slave_pty =&gt; 0</dt> 
<dd>When a pseudo pty is used for the stdin stream, the slave side is automatically closed on the parent process after forking the ssh command. <p>This option disables that feature, so that the slave pty can be accessed on the parent process as &quot;$pty-&gt;slave&quot;. It will have to be explicitly closed (see IO::Pty)</p> </dd> 
<dt>quote_args =&gt; $bool</dt> 
<dd>See &quot;Shell quoting&quot; below.</dd> 
<dt>remote_shell =&gt; $shell</dt> 
<dd>Sets the remote shell. Allows one to change the argument quoting mechanism in a per-command fashion. <p>This may be useful when interacting with a Windows machine where argument parsing may be done at the command level in custom ways.</p> <p>Example:</p>  <pre>  $ssh-&gt;system({remote_shell =&gt; 'MSWin'}, echo =&gt; $line);
  $ssh-&gt;system({remote_shell =&gt; 'MSCmd,MSWin'}, type =&gt; $file);
    </pre> </dd> 
<dt>forward_agent =&gt; $bool</dt> 
<dd>Enables/disables forwarding of the authentication agent. <p>This option can only be used when agent forwarding has been previously requested on the constructor.</p> </dd> 
<dt>forward_X11 =&gt; $bool</dt> 
<dd>Enables/disables forwarding of the X11 protocol. <p>This option can only be used when X11 forwarding has been previously requested on the constructor.</p> </dd> 
<dt>ssh_opts =&gt; \@opts</dt> 
<dd>List of extra options for the &quot;ssh&quot; command. <p>This feature should be used with care, as the given options are not checked in any way by the module, and they could interfere with it.</p> </dd> 
<dt>tunnel =&gt; $bool</dt> 
<dd>Instead of executing a command in the remote host, this option instruct Net::OpenSSH to create a TCP tunnel. The arguments become the target IP and port or the remote path for an Unix socket. <p>Example:</p>  <pre>  my ($in, $out, undef, $pid) = $ssh-&gt;open_ex({tunnel =&gt; 1}, $IP, $port);
  my ($in, $out, undef, $pid) = $ssh-&gt;open_ex({tunnel =&gt; 1}, $socket_path);
    </pre> <p>See also &quot;Tunnels&quot;.</p> </dd> 
<dt>subsystem =&gt; $bool</dt> 
<dd>Request a connection to a SSH subsystem. The name of the subsystem must be passed as an argument, as in the following example:  <pre>  my $s = $ssh-&gt;open2socket({subsystem =&gt; 1}, 'netconf');
    </pre> </dd> 
<dt>encoding =&gt; $encoding</dt> 
 
<dt>argument_encoding =&gt; $encoding</dt> 
<dd>Set encodings. See &quot;Data encoding&quot;.</dd>
</dl> <p>Usage example:</p>

<pre>  # similar to IPC::Open2 open2 function:
  my ($in_pipe, $out_pipe, undef, $pid) =
      $ssh-&gt;open_ex( { stdin_pipe =&gt; 1,
                       stdout_pipe =&gt; 1 },
                     @cmd )
      or die &quot;open_ex failed: &quot; . $ssh-&gt;error;
  # do some IO through $in/$out
  # ...
  waitpid($pid);
</pre> <dl> 
<dt>setpgrp =&gt; 1</dt> 
<dd>Calls &quot;setpgrp&quot; after forking the child process. As a result it will not die when the user presses Ctrl+C at the console. See also &quot;setpgrp&quot; in perlfunc. <p>Using this option without also setting &quot;master_setpgrp&quot; on the constructor call is mostly useless as the signal will be delivered to the master process and all the remote commands aborted.</p> <p>This feature is experimental.</p> </dd> 
<dt>$ssh-&gt;system(\%opts, @cmd)</dt> 
<dd>Runs the command @cmd on the remote machine. <p>Returns true on success, undef otherwise.</p> <p>The error status is set to &quot;OSSH_SLAVE_CMD_FAILED&quot; when the remote command exits with a non zero code (the code is available from $?, see &quot;$?&quot; in perlvar).</p> <p>Example:</p>  <pre>  $ssh-&gt;system('ls -R /')
    or die &quot;ls failed: &quot; . $ssh-&gt;error&quot;;
    </pre> <p>As for &quot;system&quot; builtin, &quot;SIGINT&quot; and &quot;SIGQUIT&quot; signals are blocked. (see &quot;system&quot; in perlfunc). Also, setting $SIG{CHLD} to &quot;IGNORE&quot; or to a custom signal handler will interfere with this method.</p> <p>Accepted options:</p> </dd>
</dl> <dl> 
<dt>stdin_data =&gt; $input</dt> 
 
<dt>stdin_data =&gt; \@input</dt> 
<dd>Sends the given data through the stdin stream to the remote process. <p>For example, the following code creates a file on the remote side:</p>  <pre>  $ssh-&gt;system({stdin_data =&gt; \@data}, &quot;cat &gt;/tmp/foo&quot;)
    or die &quot;unable to write file: &quot; . $ssh-&gt;error;
    </pre> </dd> 
<dt>timeout =&gt; $timeout</dt> 
<dd>The operation is aborted after $timeout seconds elapsed without network activity. <p>See also &quot;Timeouts&quot;.</p> </dd> 
<dt>async =&gt; 1</dt> 
<dd>Does not wait for the child process to exit. The PID of the new process is returned. <p>Note that when this option is combined with &quot;stdin_data&quot;, the given data will be transferred to the remote side before returning control to the caller.</p> <p>See also the &quot;spawn&quot; method documentation below.</p> </dd> 
<dt>stdin_fh =&gt; $fh</dt> 
 
<dt>stdin_discard =&gt; $bool</dt> 
 
<dt>stdout_fh =&gt; $fh</dt> 
 
<dt>stdout_discard =&gt; $bool</dt> 
 
<dt>stderr_fh =&gt; $fh</dt> 
 
<dt>stderr_discard =&gt; $bool</dt> 
 
<dt>stderr_to_stdout =&gt; $bool</dt> 
 
<dt>stdinout_dpipe =&gt; $cmd</dt> 
 
<dt>tty =&gt; $bool</dt> 
<dd>See the &quot;open_ex&quot; method documentation for an explanation of these options.</dd> 
<dt>stdin_keep_open =&gt; $bool</dt> 
<dd>When &quot;stdin_data&quot; is given, the module closes the stdin stream once all the data has been sent. Unfortunately, some SSH buggy servers fail to handle this event correctly and close the channel prematurely. <p>As a workaround, when this flag is set the stdin is left open until the remote process terminates.</p> </dd>
</dl> 
<dl> 
<dt>$ok = $ssh-&gt;test(\%opts, @cmd);</dt> 
<dd>Runs the given command and returns its success/failure exit status as 1 or 0 respectively. Returns undef when something goes wrong in the SSH layer. <p>Error status is not set to OSSH_SLAVE_CMD_FAILED when the remote command exits with a non-zero code.</p> <p>By default this method discards the remote command &quot;stdout&quot; and &quot;sterr&quot; streams.</p> <p>Usage example:</p>  <pre>  if ($ssh-&gt;test(ps =&gt; -C =&gt; $executable)) {
    say &quot;$executable is running on remote machine&quot;
  }
  else {
    die &quot;something got wrong: &quot;. $ssh-&gt;error if $ssh-&gt;error;
    say &quot;$executable is not running on remote machine&quot;
  }
    </pre> <p>This method support the same set of options as &quot;system&quot;, except &quot;async&quot; and &quot;tunnel&quot;.</p> </dd> 
<dt>$output = $ssh-&gt;capture(\%opts, @cmd);</dt> 
 
<dt>@output = $ssh-&gt;capture(\%opts, @cmd);</dt> 
<dd>This method is conceptually equivalent to the perl backquote operator (e.g. &quot;`ls`&quot;): it runs the command on the remote machine and captures its output. <p>In scalar context returns the output as a scalar. In list context returns the output broken into lines (it honors $/, see &quot;$/&quot; in perlvar).</p> <p>The exit status of the remote command is returned in $?.</p> <p>When an error happens while capturing (for instance, the operation times out), the partial captured output will be returned. Error conditions have to be explicitly checked using the &quot;error&quot; method. For instance:</p>  <pre>  my $output = $ssh-&gt;capture({ timeout =&gt; 10 },
                             &quot;echo hello; sleep 20; echo bye&quot;);
  $ssh-&gt;error and
      warn &quot;operation didn't complete successfully: &quot;. $ssh-&gt;error;
  print $output;
    </pre> <p>Setting $SIG{CHLD} to a custom signal handler or to &quot;IGNORE&quot; will interfere with this method.</p> <p>Accepted options:</p> </dd>
</dl> <dl> 
<dt>stdin_data =&gt; $input</dt> 
 
<dt>stdin_data =&gt; \@input</dt> 
 
<dt>stdin_keep_open =&gt; $bool</dt> 
<dd>See the &quot;system&quot; method documentation for an explanation of these options.</dd> 
<dt>timeout =&gt; $timeout</dt> 
<dd>See &quot;Timeouts&quot;.</dd> 
<dt>stdin_fh =&gt; $fh</dt> 
 
<dt>stdin_discard =&gt; $bool</dt> 
 
<dt>stderr_fh =&gt; $fh</dt> 
 
<dt>stderr_discard =&gt; $bool</dt> 
 
<dt>stderr_to_stdout =&gt; $bool</dt> 
 
<dt>tty =&gt; $bool</dt> 
<dd>See the &quot;open_ex&quot; method documentation for an explanation of these options.</dd>
</dl> 
<dl> 
<dt>($output, $errput) = $ssh-&gt;capture2(\%opts, @cmd)</dt> 
<dd>captures the output sent to both stdout and stderr by @cmd on the remote machine. <p>Setting $SIG{CHLD} to a custom signal handler or to &quot;IGNORE&quot; will also interfere with this method.</p> <p>The accepted options are:</p> </dd>
</dl> <dl> 
<dt>stdin_data =&gt; $input</dt> 
 
<dt>stdin_data =&gt; \@input</dt> 
 
<dt>stdin_keep_open =&gt; $bool</dt> 
<dd>See the &quot;system&quot; method documentation for an explanation of these options.</dd> 
<dt>timeout =&gt; $timeout</dt> 
<dd>See &quot;Timeouts&quot;.</dd> 
<dt>stdin_fh =&gt; $fh</dt> 
 
<dt>stdin_discard =&gt; $bool</dt> 
 
<dt>tty =&gt; $bool</dt> 
<dd>See the &quot;open_ex&quot; method documentation for an explanation of these options.</dd>
</dl> 
<dl> 
<dt>($in, $pid) = $ssh-&gt;pipe_in(\%opts, @cmd)</dt> 
<dd>This method is similar to the following Perl &quot;open&quot; call  <pre>  $pid = open $in, '|-', @cmd
    </pre> <p>but running @cmd on the remote machine (see &quot;open&quot; in perlfunc).</p> <p>No options are currently accepted.</p> <p>There is no need to perform a waitpid on the returned PID as it will be done automatically by perl when $in is closed.</p> <p>Example:</p>  <pre>  my ($in, $pid) = $ssh-&gt;pipe_in('cat &gt;/tmp/fpp')
      or die &quot;pipe_in failed: &quot; . $ssh-&gt;error;
  print $in $_ for @data;
  close $in or die &quot;close failed&quot;;
    </pre> </dd> 
<dt>($out, $pid) = $ssh-&gt;pipe_out(\%opts, @cmd)</dt> 
<dd>Reciprocal to previous method, it is equivalent to  <pre>  $pid = open $out, '-|', @cmd
    </pre> <p>running @cmd on the remote machine.</p> <p>No options are currently accepted.</p> </dd> 
<dt>($in, $out, $pid) = $ssh-&gt;open2(\%opts, @cmd)</dt> 
 
<dt>($pty, $pid) = $ssh-&gt;open2pty(\%opts, @cmd)</dt> 
 
<dt>($socket, $pid) = $ssh-&gt;open2socket(\%opts, @cmd)</dt> 
 
<dt>($in, $out, $err, $pid) = $ssh-&gt;open3(\%opts, @cmd)</dt> 
 
<dt>($pty, $err, $pid) = $ssh-&gt;open3pty(\%opts, @cmd)</dt> 
<dd>Shortcuts around &quot;open_ex&quot; method.</dd> 
<dt>$pid = $ssh-&gt;spawn(\%opts, @_)</dt> 
<dd>Another &quot;open_ex&quot; shortcut, it launches a new remote process in the background and returns the PID of the local slave SSH process. <p>At some later point in your script, &quot;waitpid&quot; should be called on the returned PID in order to reap the slave SSH process.</p> <p>For instance, you can run some command on several hosts in parallel with the following code:</p>  <pre>  my %conn = map { $_ =&gt; Net::OpenSSH-&gt;new($_, async =&gt; 1) } @hosts;
  my @pid;
  for my $host (@hosts) {
      open my($fh), '&gt;', &quot;/tmp/out-$host.txt&quot;
        or die &quot;unable to create file: $!&quot;;
      push @pid, $conn{$host}-&gt;spawn({stdout_fh =&gt; $fh}, $cmd);
  }
  waitpid($_, 0) for @pid;
    </pre> <p>Note that &quot;spawn&quot; should not be used to start detached remote processes that may survive the local program (see also the &quot;FAQ&quot; about running remote processes detached).</p> </dd> 
<dt>($socket, $pid) = $ssh-&gt;open_tunnel(\%opts, $dest_host, $port)</dt> 
 
<dt>($socket, $pid) = $ssh-&gt;open_tunnel(\%opts, $socket_path)</dt> 
<dd>Similar to &quot;open2socket&quot;, but instead of running a command, it opens a TCP tunnel to the given address. See also &quot;Tunnels&quot;.</dd> 
<dt>$out = $ssh-&gt;capture_tunnel(\%opts, $dest_host, $port)</dt> 
 
<dt>@out = $ssh-&gt;capture_tunnel(\%opts, $dest_host, $port)</dt> 
<dd>Similar to &quot;capture&quot;, but instead of running a command, it opens a TCP tunnel. <p>Example:</p>  <pre>  $out = $ssh-&gt;capture_tunnel({stdin_data =&gt; join(&quot;\r\n&quot;,
                                                  &quot;GET / HTTP/1.0&quot;,
                                                  &quot;Host: www.perl.org&quot;,
                                                  &quot;&quot;, &quot;&quot;) },
                              'www.perl.org', 80)
    </pre> <p>See also &quot;Tunnels&quot;.</p> </dd> 
<dt>$ssh-&gt;scp_get(\%opts, $remote1, $remote2,..., $local_dir_or_file)</dt> 
 
<dt>$ssh-&gt;scp_put(\%opts, $local, $local2,..., $remote_dir_or_file)</dt> 
<dd>These two methods are wrappers around the &quot;scp&quot; command that allow transfers of files to/from the remote host using the existing SSH master connection. <p>When transferring several files, the target argument must point to an existing directory. If only one file is to be transferred, the target argument can be a directory or a file name or can be omitted. For instance:</p>  <pre>  $ssh-&gt;scp_get({glob =&gt; 1}, '/var/tmp/foo*', '/var/tmp/bar*', '/tmp');
  $ssh-&gt;scp_put('/etc/passwd');
    </pre> <p>Both &quot;scp_get&quot; and &quot;scp_put&quot; methods return a true value when all the files are transferred correctly, otherwise they return undef.</p> <p>Accepted options:</p> </dd>
</dl> <dl> 
<dt>quiet =&gt; 0</dt> 
<dd>By default, &quot;scp&quot; is called with the quiet flag &quot;-q&quot; enabled in order to suppress progress information. This option allows one to re-enable the progress indication bar.</dd> 
<dt>verbose =&gt; 1</dt> 
<dd>Calls &quot;scp&quot; with the &quot;-v&quot; flag.</dd> 
<dt>recursive =&gt; 1</dt> 
<dd>Copies files and directories recursively.</dd> 
<dt>glob =&gt; 1</dt> 
<dd>Enables expansion of shell metacharacters in the sources list so that wildcards can be used to select files.</dd> 
<dt>glob_flags =&gt; $flags</dt> 
<dd>Second argument passed to File::Glob::bsd_glob function. Only available for &quot;scp_put&quot; method.</dd> 
<dt>copy_attrs =&gt; 1</dt> 
<dd>Copies modification and access times and modes from the original files.</dd> 
<dt>bwlimit =&gt; $Kbits</dt> 
<dd>Limits the used bandwidth, specified in Kbit/s.</dd> 
<dt>timeout =&gt; $secs</dt> 
<dd>The transfer is aborted if the connection does not finish before the given timeout elapses. See also &quot;Timeouts&quot;.</dd> 
<dt>async =&gt; 1</dt> 
<dd>Does not wait for the &quot;scp&quot; command to finish. When this option is used, the method returns the PID of the child &quot;scp&quot; process. <p>For instance, it is possible to transfer files to several hosts in parallel as follows:</p>  <pre>  use Errno;
  my (%pid, %ssh);
  for my $host (@hosts) {
    $ssh{$host} = Net::OpenSSH-&gt;new($host, async =&gt; 1);
  }
  for my $host (@hosts) {
    $pid{$host} = $ssh{$host}-&gt;scp_put({async =&gt; 1}, $local_fn, $remote_fn)
      or warn &quot;scp_put to $host failed: &quot; . $ssh{$host}-&gt;error . &quot;\n&quot;;
  }
  for my $host (@hosts) {
    if (my $pid = $pid{$host}) {
      if (waitpid($pid, 0) &gt; 0) {
        my $exit = ($? &gt;&gt; 8);
        $exit and warn &quot;transfer of file to $host failed ($exit)\n&quot;;
      }
      else {
        redo if ($! == EINTR);
        warn &quot;waitpid($pid) failed: $!\n&quot;;
      }
    }
  }
    </pre> </dd> 
<dt>stdout_fh =&gt; $fh</dt> 
 
<dt>stderr_fh =&gt; $fh</dt> 
 
<dt>stderr_to_stdout =&gt; 1</dt> 
<dd>These options are passed unchanged to method &quot;open_ex&quot;, allowing capture of the output of the &quot;scp&quot; program. <p>Note that &quot;scp&quot; will not generate progress reports unless its stdout stream is attached to a tty.</p> </dd> 
<dt>ssh_opts =&gt; \@opts</dt> 
<dd>List of extra options for the &quot;ssh&quot; command. <p>This feature should be used with care, as the given options are not checked in any way by the module, and they could interfere with it.</p> </dd>
</dl> 
<dl> 
<dt>$ssh-&gt;rsync_get(\%opts, $remote1, $remote2,..., $local_dir_or_file)</dt> 
 
<dt>$ssh-&gt;rsync_put(\%opts, $local1, $local2,..., $remote_dir_or_file)</dt> 
<dd>These methods use &quot;rsync&quot; over SSH to transfer files from/to the remote machine. <p>They accept the same set of options as the &quot;scp&quot; ones.</p> <p>Any unrecognized option will be passed as an argument to the &quot;rsync&quot; command (see <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)). Underscores can be used instead of dashes in &quot;rsync&quot; option names.</p> <p>For instance:</p>  <pre>  $ssh-&gt;rsync_get({exclude =&gt; '*~',
                   verbose =&gt; 1,
                   safe_links =&gt; 1},
                  '/remote/dir', '/local/dir');
    </pre> </dd> 
<dt>$sftp = $ssh-&gt;sftp(%sftp_opts)</dt> 
<dd>Creates a new Net::SFTP::Foreign object for SFTP interaction that runs through the ssh master connection.</dd> 
<dt>@call = $ssh-&gt;make_remote_command(\%opts, @cmd)</dt> 
 
<dt>$call = $ssh-&gt;make_remote_command(\%opts, @cmd)</dt> 
<dd>This method returns the arguments required to execute a command on the remote machine via SSH. For instance:  <pre>  my @call = $ssh-&gt;make_remote_command(ls =&gt; &quot;/var/log&quot;);
  system @call;
    </pre> <p>In scalar context, returns the arguments quoted and joined into one string:</p>  <pre>  my $remote = $ssh-&gt;make_remote_comand(&quot;cd /tmp/ &amp;&amp; tar xf -&quot;);
  system &quot;tar cf - . | $remote&quot;;
    </pre> <p>The options accepted are as follows:</p> </dd>
</dl> <dl> 
<dt>tty =&gt; $bool</dt> 
<dd>Enables/disables allocation of a tty on the remote side.</dd> 
<dt>forward_agent =&gt; $bool</dt> 
<dd>Enables/disables forwarding of authentication agent. <p>This option can only be used when agent forwarding has been previously requested on the constructor.</p> </dd> 
<dt>tunnel =&gt; 1</dt> 
<dd>Return a command to create a connection to some TCP server reachable from the remote host. In that case the arguments are the destination address and port. For instance:  <pre>  $cmd = $ssh-&gt;make_remote_command({tunnel =&gt; 1}, $host, $port);
    </pre> </dd> 
<dt>subsystem =&gt; 1</dt> 
<dd>Return a command for invoking a SSH subsystem (i.e. SFTP or netconf). In that case the only argument is the subsystem name.</dd>
</dl> 
<dl> 
<dt>$ssh-&gt;wait_for_master($async)</dt> 
<dd>When the connection has been established by calling the constructor with the &quot;async&quot; option, this call allows one to advance the process. <p>If $async is true, it will perform any work that can be done immediately without waiting (for instance, entering the password or checking for the existence of the multiplexing socket) and then return. If a false value is given, it will finalize the connection process and wait until the multiplexing socket is available.</p> <p>It returns a true value after the connection has been successfully established. False is returned if the connection process fails or if it has not yet completed (then, the &quot;error&quot; method can be used to distinguish between both cases).</p> <p>From version 0.64 upwards, undef is returned when the master is still in an unstable state (login, killing, etc.) and 0 when it is in a stable state (running, stopped or gone).</p> </dd> 
<dt>$ssh-&gt;check_master</dt> 
<dd>This method runs several checks to ensure that the master connection is still alive.</dd> 
<dt>$ssh-&gt;shell_quote(@args)</dt> 
<dd>Returns the list of arguments quoted so that they will be restored to their original form when parsed by the remote shell. <p>In scalar context returns the list of arguments quoted and joined.</p> <p>Usually this task is done automatically by the module. See &quot;Shell quoting&quot; below.</p> <p>This method can also be used as a class method.</p> <p>Example:</p>  <pre>  my $quoted_args = Net::OpenSSH-&gt;shell_quote(@args);
  system('ssh', '--', $host, $quoted_args);
    </pre> </dd> 
<dt>$ssh-&gt;shell_quote_glob(@args)</dt> 
<dd>This method is like the previous &quot;shell_quote&quot; but leaves wildcard characters unquoted. <p>It can be used as a class method also.</p> </dd> 
<dt>$ssh-&gt;set_expand_vars($bool)</dt> 
<dd>Enables/disables variable expansion feature (see &quot;Variable expansion&quot;).</dd> 
<dt>$ssh-&gt;get_expand_vars</dt> 
<dd>Returns current state of variable expansion feature.</dd> 
<dt>$ssh-&gt;set_var($name, $value)</dt> 
 
<dt>$ssh-&gt;get_var($name, $value)</dt> 
<dd>These methods allow one to change and to retrieve the value of the given name.</dd> 
<dt>$ssh-&gt;get_master_pid</dt> 
<dd>Returns the PID of the master SSH process</dd> 
<dt>$ssh-&gt;master_exited</dt> 
<dd>This methods allows one to tell the module that the master process has exited when we get its PID from some external wait or waitpid call. For instance:  <pre>  my $ssh = Net::OpenSSH-&gt;new('foo', async =&gt; 1);
  # create new processes
  # ...
  # rip them...
  my $master_pid = $ssh-&gt;master_pid;
  while ((my $pid = wait) &gt; 0) {
    if ($pid == $master_pid) {
      $ssh-&gt;master_exited;
    }
  }
    </pre> <p>If your program rips the master process and this method is not called, the OS could reassign the PID to a new unrelated process and the module would try to kill it at object destruction time.</p> </dd> 
<dt>$ssh-&gt;disconnect($async)</dt> 
<dd>Shuts down the SSH connection. <p>Usually, you don't need to call this method explicitly, but just let the Net::OpenSSH object go out of scope.</p> <p>If &quot;async&quot; is true, it doesn't wait for the SSH connection to terminate. In that case, &quot;wait_for_master&quot; must be called repeatedly until the shutdown sequence terminates (See the &quot;AnyEvent&quot; integration section below).</p> </dd> 
<dt>$ssh-&gt;restart($async)</dt> 
<dd>Restarts the SSH session closing any open connection and creating a new one. Any open channel would also be killed. <p>Note that calling this method may request again the password or passphrase from the user.</p> <p>In asynchronous mode, this method requires the connection to be terminated before it gets called. Afterwards, &quot;wait_for_master&quot; should be called repeatedly until the new connection is established. For instance:</p>  <pre>  my $async = 1;
  $ssh-&gt;disconnect($async);
  while (1) {
    defined $ssh-&gt;wait_for_master($async) # returns 0 when the
                                          # disconnect process
                                          # finishes
      and last;
    do_something_else();
  }
  $ssh-&gt;restart($async);
  while (1) {
    defined $ssh-&gt;wait_for_master($async)
      and last;
    do_something_else();
  }
    </pre> </dd> 
<dt>$pid = $ssh-&gt;sshfs_import(\%opts, $remote_fs, $local_mnt_point)</dt> 
 
<dt>$pid = $ssh-&gt;sshfs_export(\%opts, $local_fs, $remote_mnt_point)</dt> 
<dd>These methods use <b><a href="/docs/linux/man/1-sshfs/">sshfs</a></b>(1) to import or export a file system through the SSH connection. <p>They return the $pid of the &quot;sshfs&quot; process or of the slave &quot;ssh&quot; process used to proxy it. Killing that process unmounts the file system, though, it may be probably better to use <b><a href="/docs/linux/man/1-fusermount/">fusermount</a></b>(1).</p> <p>The options accepted are as follows:</p> </dd>
</dl> <dl> 
<dt>ssh_opts =&gt; \@ssh_opts</dt> 
<dd>Options passed to the slave &quot;ssh&quot; process.</dd> 
<dt>sshfs_opts =&gt; \@sshfs_opts</dt> 
<dd>Options passed to the &quot;sshfs&quot; command. For instance, to mount the file system in read-only mode:  <pre>  my $pid = $ssh-&gt;sshfs_export({sshfs_opts =&gt; [-o =&gt; 'ro']},
                               &quot;/&quot;, &quot;/mnt/foo&quot;);
    </pre> </dd>
</dl> <p>Note that this command requires a recent version of &quot;sshfs&quot; to work (at the time of writing, it requires the yet unreleased version available from the FUSE git repository!).</p>
<p>See also the <b><a href="/docs/linux/man/1-sshfs/">sshfs</a></b>(1) man page and the &quot;sshfs&quot; and FUSE web sites at &lt;https://github.com/libfuse/sshfs&gt; and &lt;https://github.com/libfuse/libfuse&gt; respectively.</p> <dl> 
<dt>$or = $ssh-&gt;object_remote(@args)</dt> 
<dd>Returns an Object::Remote::Connection instance running on top of the Net::OpenSSH connection. <p>Example:</p>  <pre>   my $or = $ssh-&gt;object_remote;
   my $hostname = Sys::Hostname-&gt;can::on($or, 'hostname');
   say $hostname-&gt;();
    </pre> <p>See also Object::Remote.</p> </dd> 
<dt>$any = $ssh-&gt;any(%opts)</dt> 
<dd>Wraps the current object inside a Net::SSH::Any one. <p>Example:</p>  <pre>  my $any = $ssh-&gt;any;
  my $content = $any-&gt;scp_get_content(&quot;my-file.txt&quot;);
    </pre> </dd> 
<dt>$pid = $ssh-&gt;disown_master</dt> 
<dd>Under normal operation Net::OpenSSH controls the life-time of the master &quot;ssh&quot; process and when the object is destroyed the master process and any connection running over it are terminated. <p>In some (rare) cases, it is desirable to let the master process and all the running connections survive. Calling this method does just that, it tells Net::OpenSSH object that the master process is not its own anymore.</p> <p>The return value is the PID of the master process.</p> <p>Note also that disowning the master process does not affect the operation of the module in any other regard.</p> <p>For instance:</p>  <pre>  # See examples/sshfs_mount.pl for a working program
  my $ssh = Net::OpenSSH-&gt;new($host);
  my $sshfs_pid = $ssh-&gt;sshfs_import(&quot;/home/foo&quot;, &quot;my-remote-home&quot;);
  $ssh-&gt;disown_master;
  $ssh-&gt;stop; # tells the master to stop accepting requests
  exit(0);
    </pre> </dd> 
<dt>$ssh-&gt;default_ssh_configuration</dt> 
<dd>Allows one to retrieve the default SSH configuration for the target host from system files (i.e. &quot;/etc/ssh/ssh_config&quot;) and user files (&quot;~/.ssh/config&quot;). <p>Under the hood, this method just calls &quot;ssh -G $host&quot; and returns the output unprocessed.</p> <p>Example:</p>  <pre>  my $ssh = Net::OpenSSH-&gt;new($host, connect =&gt; 0);
  my $txt = $ssh-&gt;default_ssh_configuration;
  my @lines = split /^/m, $txt;
  chomp @lines;
  my %def_cfg = map split(/\s+/, $_, 2), @lines;
    </pre> </dd>
</dl> <h3>Shell quoting</h3>
<p>By default, when invoking remote commands, this module tries to mimic perl &quot;system&quot; builtin in regard to argument processing. Quoting &quot;system&quot; in perlfunc:</p>

<pre>  Argument processing varies depending on the number of arguments.  If
  there is more than one argument in LIST, or if LIST is an array with
  more than one value, starts the program given by the first element
  of the list with arguments given by the rest of the list.  If there
  is only one scalar argument, the argument is checked for shell
  metacharacters, and if there are any, the entire argument is passed
  to the system's command shell for parsing (this is &quot;/bin/sh -c&quot; on
  Unix platforms, but varies on other platforms).
</pre>
<p>Take for example Net::OpenSSH &quot;system&quot; method:</p>

<pre>  $ssh-&gt;system(&quot;ls -l *&quot;);
  $ssh-&gt;system('ls', '-l', '/');
</pre>
<p>The first call passes the argument unchanged to ssh and it is executed in the remote side through the shell which interprets metacharacters.</p>
<p>The second call escapes any shell metacharacters so that, effectively, it is equivalent to calling the command directly and not through the shell.</p>
<p>Under the hood, as the Secure Shell protocol does not provide for this mode of operation and always spawns a new shell where it runs the given command, Net::OpenSSH quotes any shell metacharacters in the command list.</p>
<p>All the methods that invoke a remote command (system, open_ex, etc.) accept the option &quot;quote_args&quot; that allows one to force/disable shell quoting.</p>
<p>For instance:</p>

<pre>  $ssh-&gt;system({quote_args =&gt; 1}, &quot;/path with spaces/bin/foo&quot;);
</pre>
<p>will correctly handle the spaces in the program path.</p>
<p>The shell quoting mechanism implements some extensions (for instance, performing redirections to /dev/null on the remote side) that can be disabled with the option &quot;quote_args_extended&quot;:</p>

<pre>  $ssh-&gt;system({ stderr_discard =&gt; 1,
                 quote_args =&gt; 1, quote_args_extended =&gt; 0 },
               @cmd);
</pre>
<p>The option &quot;quote_args&quot; can also be used to disable quoting when more than one argument is passed. For instance, to get some pattern expanded by the remote shell:</p>

<pre>  $ssh-&gt;system({quote_args =&gt; 0}, 'ls', '-l', &quot;/tmp/files_*.dat&quot;);
</pre>
<p>The method &quot;shell_quote&quot; can be used to selectively quote some arguments and leave others untouched:</p>

<pre>  $ssh-&gt;system({quote_args =&gt; 0},
               $ssh-&gt;shell_quote('ls', '-l'),
               &quot;/tmp/files_*.dat&quot;);
</pre>
<p>When the glob option is set in &quot;scp&quot; and &quot;rsync&quot; file transfer methods, an alternative quoting method which knows about file wildcards and passes them unquoted is used. The set of wildcards recognized currently is the one supported by <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1).</p>
<p>Another way to selectively use quote globing or fully disable quoting for some specific arguments is to pass them as scalar references or double scalar references respectively. In practice, that means prepending them with one or two backslashes. For instance:</p>

<pre>  # quote the last argument for globing:
  $ssh-&gt;system('ls', '-l', \'/tmp/my files/filed_*dat');
  # append a redirection to the remote command
  $ssh-&gt;system('ls', '-lR', \\'&gt;/tmp/ls-lR.txt');
  # expand remote shell variables and glob in the same command:
  $ssh-&gt;system('tar', 'czf', \\'$HOME/out.tgz', \'/var/log/server.*.log');
</pre>
<p>As shell quoting is a tricky matter, I expect bugs to appear in this area. You can see how &quot;ssh&quot; is called, and the quoting used setting the following debug flag:</p>

<pre>  $Net::OpenSSH::debug |= 16;
</pre>
<p>By default, the module assumes the remote shell is some variant of a POSIX or Bourne shell (&quot;bash&quot;, &quot;dash&quot;, &quot;ksh&quot;, etc.). If this is not the case, the construction option &quot;remote_shell&quot; can be used to select an alternative quoting mechanism.</p>
<p>For instance:</p>

<pre>  $ssh = Net::OpenSSH-&gt;new($host, remote_shell =&gt; 'csh');
  $ssh-&gt;system(echo =&gt; &quot;hard\n to\n  quote\n   argument!&quot;);
</pre>
<p>Currently there are quoters available for POSIX (Bourne) compatible shells, &quot;csh&quot; and the two Windows variants &quot;MSWin&quot; (for servers using Win32::CreateProcess, see Net::OpenSSH::ShellQuoter::MSWin) and &quot;MSCmd&quot; (for servers using &quot;cmd.exe&quot;, see Net::OpenSSH::ShellQuoter::MSCmd).</p>
<p>In any case, you can always do the quoting yourself and pass the quoted remote command as a single string:</p>

<pre>  # for VMS
  $ssh-&gt;system('DIR/SIZE NFOO::USERS:[JSMITH.DOCS]*.TXT;0');
</pre>
<p>Note that the current quoting mechanism does not handle possible aliases defined by the remote shell. In that case, to force execution of the command instead of the alias, the full path to the command must be used.</p> <h3>Timeouts</h3>
<p>In order to stop remote processes when they timeout, the ideal approach would be to send them signals through the SSH connection as specified by the protocol standard.</p>
<p>Unfortunately OpenSSH does not implement that feature so Net::OpenSSH has to use other imperfect approaches:</p>
<ul> <li>close slave I/O streams <p>Closing the STDIN and STDOUT streams of the unresponsive remote process will effectively deliver a SIGPIPE when it tries to access any of them.</p> <p>Remote processes may not access STDIN or STDOUT and even then, Net::OpenSSH can only close these channels when it is capturing them, so this approach does not always work.</p> </li> <li>killing the local SSH slave process <p>This action may leave the remote process running, creating a remote orphan so Net::OpenSSH does not use it unless the construction option &quot;kill_ssh_on_timeout&quot; is set.</p> </li>
</ul>
<p>Luckily, future versions of OpenSSH will support signaling remote processes via the mux channel.</p> <h3>Variable expansion</h3>
<p>The variable expansion feature allows one to define variables that are expanded automatically inside command arguments and file paths.</p>
<p>This feature is disabled by default. It is intended to be used with Net::OpenSSH::Parallel and other similar modules.</p>
<p>Variables are delimited by a pair of percent signs (&quot;%&quot;), for instance &quot;%HOST%&quot;. Also, two consecutive percent signs are replaced by a single one.</p>
<p>The special variables &quot;HOST&quot;, &quot;USER&quot; and &quot;PORT&quot; are maintained internally by the module and take the obvious values.</p>
<p>Variable expansion is performed before shell quoting (see &quot;Shell quoting&quot;).</p>
<p>Some usage example:</p>

<pre>  my $ssh = Net::OpenSSH-&gt;new('server.foo.com', expand_vars =&gt; 1);
  $ssh-&gt;set_var(ID =&gt; 42);
  $ssh-&gt;system(&quot;ls &gt;/tmp/ls.out-%HOST%-%ID%&quot;);
</pre>
<p>will redirect the output of the &quot;ls&quot; command to &quot;/tmp/ls.out-server.foo.com-42&quot; on the remote host.</p> <h3>Tunnels</h3>
<p>Besides running commands on the remote host, Net::OpenSSH also allows one to tunnel TCP connections to remote machines reachable from the SSH server.</p>
<p>That feature is made available through the &quot;tunnel&quot; option of the &quot;open_ex&quot; method, and also through wrapper methods &quot;open_tunnel&quot; and &quot;capture_tunnel&quot; and most others where it makes sense.</p>
<p>Example:</p>

<pre>  $ssh-&gt;system({tunnel =&gt; 1,
                stdin_data =&gt; &quot;GET / HTTP/1.0\r\n\r\n&quot;,
                stdout_file =&gt; &quot;/tmp/$server.res&quot;},
               $server, 80)
      or die &quot;unable to retrieve page: &quot; . $ssh-&gt;error;
</pre>
<p>or capturing the output of several requests in parallel:</p>

<pre>  my @pids;
  for (@servers) {
    my $pid = $ssh-&gt;spawn({tunnel =&gt; 1,
                           stdin_file =&gt; &quot;/tmp/request.req&quot;,
                           stdout_file =&gt; &quot;/tmp/$_.res&quot;},
                          $_, 80);
    if ($pid) {
      push @pids, $pid;
    }
    else {
      warn &quot;unable to spawn tunnel process to $_: &quot; . $ssh-&gt;error;
    }
  }
  waitpid ($_, 0) for (@pids);
</pre>
<p>Under the hood, in order to create a tunnel, a new &quot;ssh&quot; process is spawned with the option &quot;-W${address}:${port}&quot; (available from OpenSSH 5.4 and upwards) making it redirect its stdio streams to the remote given address. Unlike when &quot;ssh&quot; &quot;-L&quot; options is used to create tunnels, no TCP port is opened on the local machine at any time so this is a perfectly secure operation.</p>
<p>The PID of the new process is returned by the named methods. It must be reaped once the pipe or socket handlers for the local side of the tunnel have been closed.</p>
<p>OpenSSH 5.4 or later is required for the tunnels functionality to work. Also, note that tunnel forwarding may be administratively forbidden at the server side (see <b><a href="/docs/linux/man/8-sshd/">sshd</a></b>(8) and <b><a href="/docs/linux/man/5-sshd_config/">sshd_config</a></b>(5) or the documentation provided by your SSH server vendor).</p>
<p><i>Tunnels targeting UNIX sockets</i></p>
<p>When connecting to hosts running a recent version of OpenSSH sshd, it is also possible to open connections targeting Unix sockets.</p>
<p>For instance:</p>

<pre>  my $response = $ssh-&gt;capture({tunnel =&gt; 1, stdin_data =&gt; $request },
                               &quot;/tmp/socket-foo&quot;);
</pre>
<p>Currently, this feature requires a patched OpenSSH ssh client. The patch is available as &quot;patches/openssh-fwd-stdio-to-streamlocal-1.patch&quot;.</p>
<p><i>Port forwarding</i></p>
<p>Net::OpenSSH does not offer direct support for handling port forwardings between server and client. But that can be done easily anyway passing custom SSH options to its methods.</p>
<p>For instance, tunnel creation options can be passed to the constructor:</p>

<pre>  my $ssh = Net::OpenSSH-&gt;new(...
                    master_opts =&gt; -Llocalhost:1234:localhost:3306');
</pre>
<p>The port forwardings can also be changed for a running SSH connection using a Control command:</p>

<pre>    # setting up a tunnel:
    $ssh-&gt;system({ssh_opts =&gt; ['-O','forward',
                               '-L127.0.0.1:12345:127.0.0.1:3306']});
    # canceling it:
    $ssh-&gt;system({ssh_opts =&gt; ['-O', 'cancel',
                               '-L127.0.0.1:12345:127.0.0.1:3306']});
</pre> <h3>Data encoding</h3>
<p>Net::OpenSSH has some support for transparently converting the data send or received from the remote server to Perl internal unicode representation.</p>
<p>The methods supporting that feature are those that move data from/to Perl data structures (e.g. &quot;capture&quot;, &quot;capture2&quot;, &quot;capture_tunnel&quot; and methods supporting the &quot;stdin_data&quot; option). Data accessed through pipes, sockets or redirections is not affected by the encoding options.</p>
<p>It is also possible to set the encoding of the command and arguments passed to the remote server on the command line.</p>
<p>By default, if no encoding option is given on the constructor or on the method calls, Net::OpenSSH will not perform any encoding transformation, effectively processing the data as &quot;latin1&quot;.</p>
<p>When data can not be converted between the Perl internal representation and the selected encoding inside some Net::OpenSSH method, it will fail with an &quot;OSSH_ENCODING_ERROR&quot; error.</p>
<p>The supported encoding options are as follows:</p>
<dl> 
<dt>stream_encoding =&gt; $encoding</dt> 
<dd>sets the encoding of the data send and received on capture methods.</dd> 
<dt>argument_encoding =&gt; $encoding</dt> 
<dd>sets the encoding of the command line arguments</dd> 
<dt>encoding =&gt; $encoding</dt> 
<dd>sets both &quot;argument_encoding&quot; and &quot;stream_encoding&quot;.</dd>
</dl>
<p>The constructor also accepts &quot;default_encoding&quot;, &quot;default_stream_encoding&quot; and &quot;default_argument_encoding&quot; that set the defaults.</p> <h3>Diverting &quot;new&quot;</h3>
<p>When a code ref is installed at $Net::OpenSSH::FACTORY, calls to new will be diverted through it.</p>
<p>That feature can be used to transparently implement connection caching, for instance:</p>

<pre>  my $old_factory = $Net::OpenSSH::FACTORY;
  my %cache;
  sub factory {
    my ($class, %opts) = @_;
    my $signature = join(&quot;\0&quot;, $class, map { $_ =&gt; $opts{$_} }, sort keys %opts);
    my $old = $cache{signature};
    return $old if ($old and $old-&gt;error != OSSH_MASTER_FAILED);
    local $Net::OpenSSH::FACTORY = $old_factory;
    $cache{$signature} = $class-&gt;new(%opts);
  }
  $Net::OpenSSH::FACTORY = \&amp;factory;
</pre>
<p>... and I am sure it can be abused in several other ways!</p> <h2>3rd PARTY MODULE INTEGRATION</h2> <h3>Expect</h3>
<p>Sometimes you would like to use Expect to control some program running in the remote host. You can do it as follows:</p>

<pre>  my ($pty, $pid) = $ssh-&gt;open2pty(@cmd)
      or die &quot;unable to run remote command @cmd&quot;;
  my $expect = Expect-&gt;init($pty);
</pre>
<p>Then, you will be able to use the new Expect object in $expect as usual.</p> <h3>Net::Telnet</h3>
<p>This example is adapted from Net::Telnet documentation:</p>

<pre>  my ($pty, $pid) = $ssh-&gt;open2pty({stderr_to_stdout =&gt; 1})
    or die &quot;unable to start remote shell: &quot; . $ssh-&gt;error;
  my $telnet = Net::Telnet-&gt;new(-fhopen =&gt; $pty,
                                -prompt =&gt; '/.*\$ $/',
                                -telnetmode =&gt; 0,
                                -cmd_remove_mode =&gt; 1,
                                -output_record_separator =&gt; &quot;\r&quot;);
  $telnet-&gt;waitfor(-match =&gt; $telnet-&gt;prompt,
                   -errmode =&gt; &quot;return&quot;)
    or die &quot;login failed: &quot; . $telnet-&gt;lastline;
  my @lines = $telnet-&gt;cmd(&quot;who&quot;);
  ...
  $telnet-&gt;close;
  waitpid($pid, 0);
</pre> <h3>mod_perl and mod_perl2</h3>
<p>mod_perl and mod_perl2 tie STDIN and STDOUT to objects that are not backed up by real file descriptors at the operating system level. Net::OpenSSH will fail if any of these handles is used explicitly or implicitly when calling some remote command.</p>
<p>The work-around is to redirect them to &quot;/dev/null&quot; or to some file:</p>

<pre>  open my $def_in, '&lt;', '/dev/null' or die &quot;unable to open /dev/null&quot;;
  my $ssh = Net::OpenSSH-&gt;new($host,
                              default_stdin_fh =&gt; $def_in);
  my $out = $ssh-&gt;capture($cmd1);
  $ssh-&gt;system({stdout_discard =&gt; 1}, $cmd2);
  $ssh-&gt;system({stdout_to_file =&gt; '/tmp/output'}, $cmd3);
</pre>
<p>Also, note that from a security stand point, running &quot;ssh&quot; from inside the web server process is not a great idea. An attacker exploiting some Apache bug would be able to access the SSH keys and passwords and gain unlimited access to the remote systems.</p>
<p>If you can, use a queue (as TheSchwartz) or any other mechanism to execute the ssh commands from another process running under a different user account.</p>
<p>At a minimum, ensure that &quot;~www-data/.ssh&quot; (or similar) is not accessible through the web server!</p> <h3>Net::SFTP::Foreign</h3>
<p>See method &quot;sftp&quot;.</p> <h3>Net::SSH::Any</h3>
<p>See method &quot;any&quot;.</p> <h3>Object::Remote</h3>
<p>See method &quot;object_remote&quot;.</p> <h3>AnyEvent (and similar frameworks)</h3>
<p>Net::OpenSSH provides all the functionality required to be integrated inside event oriented programming framework such as AnyEvent or IO::Async in the following way:</p>
<dl> 
<dt>1. Create a disconnected Net::OpenSSH object:</dt> 
<dd> <pre>    my $ssh = Net::OpenSSH-&gt;new($host, async =&gt; 1, ...);
    </pre> </dd> 
<dt>2. Let the object connect to the remote host:</dt> 
<dd>Use a timer to call the &quot;wait_for_master&quot; method in async mode repeatedly until it returns a true value indicating success. <p>Also, the object error state needs to be checked after every call in order to detect failed connections. For instance:</p>  <pre>  my $ssh = Net::OpenSSH-&gt;new(..., async =&gt; 1);
  my $w;
  $w = AE::timer 0.1, 0.1, sub {
    if ($ssh-&gt;wait_for_master(1)) {
      # the connection has been established!
      # remote commands can be run now
      undef $w;
      on_ssh_success(...);
    }
    elsif ($ssh-&gt;error) {
      # connection can not be established
      undef $w;
      on_ssh_failure(...);
    }
  }
    </pre> </dd> 
<dt>3. Use the event framework to launch the remote processes:</dt> 
<dd>Call Net::OpenSSH &quot;make_remote_command&quot; to construct commands which can be run using the framework regular facilities for launching external commands. <p>Error checking should also be performed at this point because the SSH connection could be broken.</p> <p>For instance:</p>  <pre>  if (defined(my $cmd = $ssh-&gt;make_remote_command(echo =&gt; 'hello!')) {
    AnyEvent::Util::run_cmd($cmd, %run_cmd_opts);
  }
  else {
    # something went wrong!
  }
    </pre> <p>Alternatively, any of the &quot;open*&quot; methods provided by Net::OpenSSH could also be used to launch remote commands.</p> </dd> 
<dt>4. When finished, disconnect asynchronously</dt> 
<dd>After initiating an asynchronous disconnect with disconnect(1), repeatedly call &quot;wait_for_master&quot; until you get a defined but false value:  <pre>  $ssh-&gt;disconnect(1);
  my $w; $w = AE::timer 0.1, 0.1, sub {
    my $res = $ssh-&gt;wait_for_master(1);
    if (defined $res &amp;&amp; !$res) {
      undef $w;
      undef $ssh;
    }
  };
    </pre> <p>Be careful not to let the $ssh object go out of scope until the disconnection has finished, otherwise its destructor will wait and block your program until the disconnection has completed.</p> </dd>
</dl> <h3>Other modules</h3>
<p>CPAN contains several modules that rely on SSH to perform their duties as for example IPC::PerlSSH or GRID::Machine.</p>
<p>Often, it is possible to instruct them to go through a Net::OpenSSH multiplexed connection employing some available constructor option. For instance:</p>

<pre>  use Net::OpenSSH;
  use IPC::PerlIPC;
  my $ssh = Net::OpenSSH-&gt;new(...);
  $ssh-&gt;error and die &quot;unable to connect to remote host: &quot; . $ssh-&gt;error;
  my @cmd = $ssh-&gt;make_remote_command('/usr/bin/perl');
  my $ipc = IPC::PerlSSH-&gt;new(Command =&gt; \@cmd);
  my @r = $ipc-&gt;eval('...');
</pre>
<p>or...</p>

<pre>  use GRID::Machine;
  ...
  my @cmd = $ssh-&gt;make_remote_command('/usr/bin/perl');
  my $grid = GRID::Machine-&gt;new(command =&gt; \@cmd);
  my $r = $grid-&gt;eval('print &quot;hello world!\n&quot;');
</pre>
<p>In other cases, some kind of plugin mechanism is provided by the 3rd party modules to allow for different transports. The method &quot;open2&quot; may be used to create a pair of pipes for transport in these cases.</p> <h2>TROUBLESHOOTING</h2>
<p>Usually, Net::OpenSSH works out of the box, but when it fails, some users have a hard time finding the cause of the problem. This mini troubleshooting guide should help you to find and solve it.</p>
<dl> 
<dt>1 - check the error message</dt> 
<dd>Add in your script, after the Net::OpenSSH constructor call, an error check:  <pre>  $ssh = Net::OpenSSH-&gt;new(...);
  $ssh-&gt;error and die &quot;SSH connection failed: &quot; . $ssh-&gt;error;
    </pre> <p>The error message will tell what has gone wrong.</p> </dd> 
<dt>2 - Check the connection parameters</dt> 
<dd>Believe it or not, passing bad parameters to Net::OpenSSH turns to be one of the top causes of failures so check that you are using the right parameters. <p>Specifically, if you are obtaining them from the outside, ensure that they don't have extra spaces or new lines attached (do you need to &quot;chomp&quot;?).</p> <p>Passwords and URIs may contain &quot;$&quot; or &quot;@&quot; characters. If you have then hardcoded in your script, check that those are quoted properly (and BTW, use &quot;strict&quot;).</p> </dd> 
<dt>3 - OpenSSH version</dt> 
<dd>Ensure that you have a version of &quot;ssh&quot; recent enough:  <pre>  $ ssh -V
  OpenSSH_5.1p1 Debian-5, OpenSSL 0.9.8g 19 Oct 2007
    </pre> <p>OpenSSH version 4.1 was the first to support the multiplexing feature and is the minimal required by the module to work. I advise you to use the latest OpenSSH (currently 7.5).</p> <p>The &quot;ssh_cmd&quot; constructor option lets you select the &quot;ssh&quot; binary to use. For instance:</p>  <pre>  $ssh = Net::OpenSSH-&gt;new($host,
                           ssh_cmd =&gt; &quot;/opt/OpenSSH/5.8/bin/ssh&quot;)
    </pre> <p>Some hardware vendors (e.g. Sun, err... Oracle) include custom versions of OpenSSH bundled with the operating system. In principle, Net::OpenSSH should work with these SSH clients as long as they are derived from some version of OpenSSH recent enough. Anyway, my advise is to use the real OpenSSH software if you can!</p> </dd> 
<dt>4 - run ssh from the command line</dt> 
<dd>Check you can connect to the remote host using the same parameters you are passing to Net::OpenSSH. In particular, ensure that you are running &quot;ssh&quot; as the same local user. <p>If you are running your script from a web server, the user would probably be &quot;www&quot;, &quot;apache&quot; or something alike.</p> <p>Common problems are:</p> </dd>
</dl> <ul> <li>Remote host public key not present in known_hosts file. <p>The SSH protocol uses public keys to identify the remote hosts so that they can not be supplanted by some malicious third parties.</p> <p>For OpenSSH, usually the server public key is stored in &quot;/etc/ssh/ssh_host_dsa_key.pub&quot; or in &quot;/etc/ssh/ssh_host_rsa_key.pub&quot; and that key should be copied into the &quot;~/.ssh/known_hosts&quot; file in the local machine (other SSH implementations may use other file locations).</p> <p>Maintaining the server keys when several hosts and clients are involved may be somewhat inconvenient, so most SSH clients, by default, when a new connection is established to a host whose key is not in the &quot;known_hosts&quot; file, show the key and ask the user if he wants the key copied there.</p> </li> <li>Wrong remote host public key in known_hosts file. <p>This is another common problem that happens when some server is replaced or reinstalled from scratch and its public key changes becoming different to that installed on the &quot;known_hosts&quot; file.</p> <p>The easiest way to solve that problem is to remove the old key from the &quot;known_hosts&quot; file by hand using any editor and then to connect to the server replying &quot;yes&quot; when asked to save the new key.</p> </li> <li>Wrong permissions for the &quot;~/.ssh&quot; directory or its contents. <p>OpenSSH client performs several checks on the access permissions of the &quot;~/.ssh&quot; directory and its contents and refuses to use them when misconfigured. See the FILES section from the <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1) man page.</p> </li> <li>Incorrect settings for password or public key authentication. <p>Check that you are using the right password or that the user public key is correctly installed on the server.</p> </li>
</ul> 
<dl> 
<dt>5 - security checks on the multiplexing socket</dt> 
<dd>Net::OpenSSH performs some security checks on the directory where the multiplexing socket is going to be placed to ensure that it can not be accessed by other users. <p>The default location for the multiplexing socket is under &quot;~/.libnet-openssh-perl&quot;. It can be changed using the &quot;ctl_dir&quot; and &quot;ctl_path&quot; constructor arguments.</p> <p>The requirements for that directory and all its parents are:</p> </dd>
</dl> <ul> <li>They have to be owned by the user executing the script or by root</li> <li>Their permission masks must be 0755 or more restrictive, so nobody else has permissions to perform write operations on them.</li>
</ul> <p>The constructor option &quot;strict_mode&quot; disables these security checks, but you should not use it unless you understand its implications.</p> <dl> 
<dt>6 - file system must support sockets</dt> 
<dd>Some file systems (as for instance FAT or AFS) do not support placing sockets inside them. <p>Ensure that the &quot;ctl_dir&quot; path does not lay into one of those file systems.</p> </dd>
</dl> <h2>DEBUGGING</h2>
<p>Debugging of Net::OpenSSH internals is controlled through the variable $Net::OpenSSH::debug. Every bit of this variable activates debugging of some subsystem as follows:</p>
<dl> 
<dt>bit 1 - errors</dt> 
<dd>Dumps changes on the internal object attribute where errors are stored.</dd> 
<dt>bit 2 - ctl_path</dt> 
<dd>Dumps information about ctl_path calculation and the tests performed on that directory in order to decide if it is secure to place the multiplexing socket inside.</dd> 
<dt>bit 4 - connecting</dt> 
<dd>Dumps information about the establishment of new master connections.</dd> 
<dt>bit 8 - commands and arguments</dt> 
<dd>Dumps the command and arguments for every system/exec call.</dd> 
<dt>bit 16 - command execution</dt> 
<dd>Dumps information about the progress of command execution.</dd> 
<dt>bit 32 - destruction</dt> 
<dd>Dumps information about the destruction of Net::OpenSSH objects and the termination of the SSH master processes.</dd> 
<dt>bit 64 - IO loop</dt> 
<dd>Dumps information about the progress of the IO loop on capture operations.</dd> 
<dt>bit 128 - IO hexdumps</dt> 
<dd>Generates hexdumps of the information that travels through the SSH streams inside capture operations.</dd> 
<dt>bit 512 - OS tracing of the master process</dt> 
<dd>Use the module Net::OpenSSH::OSTracer to trace the SSH master process at the OS level.</dd>
</dl>
<p>For instance, in order to activate all the debugging flags, you can use:</p>

<pre>  $Net::OpenSSH::debug = ~0;
</pre>
<p>Note that the meaning of the flags and the information generated is only intended for debugging of the module and may change without notice between releases.</p>
<p>If you are using password authentication, enabling debugging for IO::Tty may also show interesting information:</p>

<pre>    $IO::Tty::DEBUG = 1;
</pre>
<p>Finally, by default debugging output is sent to &quot;STDERR&quot;. You can override it pointing $Net::OpenSSH::debug_fh to a different file handle. For instance:</p>

<pre>  BEGIN {
    open my $out, '&gt;', '/tmp/debug.txt' or warn $!;
    $Net::OpenSSH::debug_fh = $out;
    $Net::OpenSSH::debug = -1;
  }
</pre> <h2>SECURITY</h2>
<p><b>Q</b>: Is this module secure?</p>
<p><b>A</b>: Well, it tries to be!</p>
<p>From a security standpoint the aim of this module is to be as secure as OpenSSH, your operating system, your shell and in general your environment allow it to be.</p>
<p>It does not take any shortcut just to make your life easier if that means lowering the security level (for instance, disabling &quot;StrictHostKeyChecking&quot; by default).</p>
<p>In code supporting features that are not just proxied to OpenSSH, the module tries to keep the same standards of security as OpenSSH (for instance, checking directory and file permissions when placing the multiplexing socket).</p>
<p>On the other hand, and keeping with OpenSSH philosophy, the module lets you disable most (all?) of those security measures. But just because it lets you do it it doesn't mean it is a good idea to do so!!!</p>
<p>If you are a novice programmer or SSH user, and googling you have just found some flag that you don't understand but that seems to magically solve your connection problems... well, believe me, it is probably a bad idea to use it. Ask somebody how really knows first!</p>
<p>Just to make thinks clear, if your code contains any of the keywords from the (non-exclusive) list below and you don't know why, you are probably wrecking the security of the SSH protocol:</p>

<pre>  strict_mode
  StrictHostKeyChecking
  UserKnownHostsFile
</pre>
<p>Other considerations related to security you may like to know are as follows:</p>
<dl> 
<dt>Taint mode</dt> 
<dd>The module supports working in taint mode. <p>If you are in an exposed environment, you should probably enable it for your script in order to catch any unchecked command for being executed in the remote side.</p> </dd> 
<dt>Web environments</dt> 
<dd>It is a bad idea to establish SSH connections from your webserver because if it becomes compromised in any way, the attacker would be able to use the credentials from your script to connect to the remote host and do anything he wishes there.</dd> 
<dt>Command quoting</dt> 
<dd>The module can quote commands and arguments for you in a flexible and powerful way. <p>This is a feature you should use as it reduces the possibility of some attacker being able to inject and run arbitrary commands on the remote machine (and even for scripts that are not exposed it is always advisable to enable argument quoting).</p> <p>Having said that, take into consideration that argument-quoting is just a hack to emulate the invoke-without-a-shell feature of Perl builtins such as &quot;system&quot; and alike. There may be bugs(*) on the quoting code, your particular shell may have different quoting rules with unhandled corner cases or whatever. If your script is exposed to the outside, you should check your inputs and restrict what you accept as valid.</p> <p>[* even if this is one of the parts of the module more intensively tested!]</p> </dd> 
<dt>Shellshock</dt> 
<dd>(see Shellshock &lt;http://en.wikipedia.org/wiki/Shellshock_%28software_bug%29&gt;) <p>When executing local commands, the module always avoids calling the shell so in this way it is not affected by Shellshock.</p> <p>Unfortunately, some commands (&quot;scp&quot;, &quot;rsync&quot; and &quot;ssh&quot; when the &quot;ProxyCommand&quot; option is used) invoke other commands under the hood using the user shell. That opens the door to local Shellshock exploitation.</p> <p>On the remote side invocation of the shell is unavoidable due to the protocol design.</p> <p>By default, SSH does not forward environment variables but some Linux distributions explicitly change the default OpenSSH configuration to enable forwarding and acceptance of some specific ones (for instance &quot;LANG&quot; and &quot;LC_*&quot; on Debian and derivatives, Fedora does alike) and this also opens the door to Shellshock exploitation.</p> <p>Note that the shell used to invoke commands is not &quot;/bin/sh&quot; but the user shell as configured in &quot;/etc/passwd&quot;, PAM or whatever authentication subsystem is used by the local or remote operating system. Debian users, don't think you are not affected because your &quot;/bin/sh&quot; points to &quot;dash&quot;!</p> </dd>
</dl> <h2>FAQ</h2>
<p>Frequent questions about the module:</p>
<dl> 
<dt>Connecting to switches, routers, etc.</dt> 
<dd><b>Q</b>: I can not get the method &quot;system&quot;, &quot;capture&quot;, etc., to work when connecting to some router, switch, etc. What I am doing wrong? <p><b>A</b>: Roughly, the SSH protocol allows for two modes of operation: command mode and interactive mode.</p> <p>Command mode is designed to run single commands on the remote host. It opens a SSH channel between both hosts, asks the remote computer to run some given command and when it finishes, the channel is closed. It is what you get, for instance, when you run something as...</p>  <pre>  $ ssh my.unix.box cat foo.txt
    </pre> <p>... and it is also the way Net::OpenSSH runs commands on the remote host.</p> <p>Interactive mode launches a shell on the remote hosts with its stdio streams redirected to the local ones so that the user can transparently interact with it.</p> <p>Some devices (as probably the one you are using) do not run an standard, general purpose shell (e.g. &quot;bash&quot;, &quot;csh&quot; or &quot;ksh&quot;) but some custom program specially targeted and limited to the task of configuring the device.</p> <p>Usually, the SSH server running on these devices does not support command mode. It unconditionally attaches the restricted shell to any incoming SSH connection and waits for the user to enter commands through the redirected stdin stream.</p> <p>The only way to work-around this limitation is to make your script talk to the restricted shell (1-open a new SSH session, 2-wait for the shell prompt, 3-send a command, 4-read the output until you get to the shell prompt again, repeat from 3). The best tool for this task is probably Expect, used alone or combined with Net::OpenSSH (see &quot;Expect&quot;).</p> <p>There are some devices that support command mode but that only accept one command per connection. In that cases, using Expect is also probably the best option.</p> <p>Nowadays, there is a new player, Net::CLI::Interact that may be more suitable than Expect, and Net::Appliance::Session for working specifically with network devices.</p> </dd> 
<dt>Connection fails</dt> 
<dd><b>Q</b>: I am unable to make the module connect to the remote host... <p><b>A</b>: Have you read the troubleshooting section? (see &quot;TROUBLESHOOTING&quot;).</p> </dd> 
<dt>Disable StrictHostKeyChecking</dt> 
<dd><b>Q</b>: Why is &quot;ssh&quot; not run with &quot;StrictHostKeyChecking=no&quot;? <p><b>A</b>: Using &quot;StrictHostKeyChecking=no&quot; relaxes the default security level of SSH and it will be relatively easy to end with a misconfigured SSH (for instance, when &quot;known_hosts&quot; is unwritable) that could be forged to connect to a bad host in order to perform man-in-the-middle attacks, etc.</p> <p>I advice you to do not use that option unless you fully understand its implications from a security point of view.</p> <p>If you want to use it anyway, past it to the constructor:</p>  <pre>  $ssh = Net::OpenSSH-&gt;new($host,
           master_opts =&gt; [-o =&gt; &quot;StrictHostKeyChecking=no&quot;],
           ...);
    </pre> </dd> 
<dt>child process STDIN/STDOUT/STDERR is not a real system file handle</dt> 
<dd><b>Q</b>: Calls to &quot;system&quot;, &quot;capture&quot;, etc. fail with the previous error, what's happening? <p><b>A</b>: The reported stdio stream is closed or is not attached to a real file handle (e.g. it is a tied handle). Redirect it to &quot;/dev/null&quot; or to a real file:</p>  <pre>  my $out = $ssh-&gt;capture({stdin_discard =&gt; 1, stderr_to_stdout =&gt; 1},
                          $cmd);
    </pre> <p>See also the mod_perl entry above.</p> </dd> 
<dt>Solaris (and AIX and probably others)</dt> 
<dd><b>Q</b>: I was trying Net::OpenSSH on Solaris and seem to be running into an issue... <p><b>A</b>: The SSH client bundled with Solaris is an early fork of OpenSSH that does not provide the multiplexing functionality required by Net::OpenSSH. You will have to install the OpenSSH client.</p> <p>Precompiled packages are available from Sun Freeware (&lt;http://www.sunfreeware.com&gt;). There, select your OS version an CPU architecture, download the OpenSSH package and its dependencies and install them. Note that you do <b>not</b> need to configure Solaris to use the OpenSSH server &quot;sshd&quot;.</p> <p>Ensure that OpenSSH client is in your path before the system &quot;ssh&quot; or alternatively, you can hardcode the full path into your scripts as follows:</p>  <pre>  $ssh = Net::OpenSSH-&gt;new($host,
                           ssh_cmd =&gt; '/usr/local/bin/ssh');
    </pre> <p>AIX and probably some other unixen, also bundle SSH clients lacking the multiplexing functionality and require installation of the real OpenSSH.</p> </dd> 
<dt>Can not change working directory</dt> 
<dd><b>Q</b>: I want to run some command inside a given remote directory but I am unable to change the working directory. For instance:  <pre>  $ssh-&gt;system('cd /home/foo/bin');
  $ssh-&gt;systen('ls');
    </pre> <p>does not list the contents of &quot;/home/foo/bin&quot;.</p> <p>What am I doing wrong?</p> <p><b>A</b>: Net::OpenSSH (and, for that matter, all the SSH modules available from CPAN but Net::SSH::Expect) run every command in a new session so most shell builtins that are run for its side effects become useless (e.g. &quot;cd&quot;, &quot;export&quot;, &quot;ulimit&quot;, &quot;umask&quot;, etc., usually, you can list them running &quot;help&quot; from the shell).</p> <p>A work around is to combine several commands in one, for instance:</p>  <pre>  $ssh-&gt;system('cd /home/foo/bin &amp;&amp; ls');
    </pre> <p>Note the use of the shell &quot;&amp;&amp;&quot; operator instead of &quot;;&quot; in order to abort the command as soon as any of the subcommands fail.</p> <p>Also, several commands can be combined into one while still using the multi-argument quoting feature as follows:</p>  <pre>  $ssh-&gt;system(@cmd1, \\'&amp;&amp;', @cmd2, \\'&amp;&amp;', @cmd3, ...);
    </pre> </dd> 
<dt>Running detached remote processes</dt> 
<dd><b>Q</b>: I need to be able to ssh into several machines from my script, launch a process to run in the background there, and then return immediately while the remote programs keep running... <p><b>A</b>: If the remote systems run some Unix/Linux variant, the right approach is to use <b><a href="/docs/linux/man/1-nohup/">nohup</a></b>(1) that will disconnect the remote process from the stdio streams and to ask the shell to run the command on the background. For instance:</p>  <pre>  $ssh-&gt;system(&quot;nohup $long_running_command &amp;&quot;);
    </pre> <p>Also, it may be possible to demonize the remote program. If it is written in Perl you can use App::Daemon for that (actually, there are several CPAN modules that provided that kind of functionality).</p> <p>In any case, note that you should not use &quot;spawn&quot; for that.</p> </dd> 
<dt>MaxSessions server limit reached</dt> 
<dd><b>Q</b>: I created an $ssh object and then fork a lot children processes which use this object. When the children number is bigger than &quot;MaxSessions&quot; as defined in sshd configuration (defaults to 10), trying to fork new remote commands will prompt the user for the password. <p><b>A</b>: When the slave SSH client gets a response from the remote servers saying that the maximum number of sessions for the current connection has been reached, it fall backs to open a new direct connection without going through the multiplexing socket.</p> <p>To stop that for happening, the following hack can be used:</p>  <pre>  $ssh = Net::OpenSSH-&gt;new(host,
      default_ssh_opts =&gt; ['-oConnectionAttempts=0'],
      ...);
    </pre> </dd> 
<dt>Running remote commands with sudo</dt> 
<dd><b>Q</b>: How can I run remote commands using &quot;sudo&quot; to become root first? <p><b>A</b>: The simplest way is to tell &quot;sudo&quot; to read the password from stdin with the &quot;-S&quot; flag and to do not use cached credentials with the &quot;-k&quot; flag. You may also like to use the &quot;-p&quot; flag to tell &quot;sudo&quot; to print an empty prompt. For instance:</p>  <pre>  my @out = $ssh-&gt;capture({ stdin_data =&gt; &quot;$sudo_passwd\n&quot; },
                          'sudo', '-Sk',
                          '-p', '',
                          '--',
                          @cmd);
    </pre> <p>If the version of sudo installed on the remote host does not support the &quot;-S&quot; flag (it tells sudo to read the password from its STDIN stream), you can do it as follows:</p>  <pre>  my @out = $ssh-&gt;capture({ tty =&gt; 1,
                            stdin_data =&gt; &quot;$sudo_passwd\n&quot; },
                          'sudo', '-k',
                          '-p', '',
                          '--',
                          @cmd);
    </pre> <p>This may generate an spurious and harmless warning from the SSH master connection (because we are requesting allocation of a tty on the remote side and locally we are attaching it to a regular pair of pipes).</p> <p>If for whatever reason the methods described above fail, you can always revert to using Expect to talk to the remote &quot;sudo&quot;. See the &quot;examples/expect.pl&quot; script from this module distribution.</p> </dd> 
<dt>Interactive sessions</dt> 
<dd><b>Q</b>: How can I start an interactive remote session? <p><b>A</b>: Just call the &quot;system&quot; method with an empty argument list:</p>  <pre>   my $ssh = Net::OpenSSH-&gt;new(...);
   $ssh-&gt;system;
    </pre> <p><b>Q</b>: How about running an interactive &quot;sftp&quot; session?</p> <p><b>A</b>: Programs that use an underlying ssh connection usually provide some way (for instance, command line option &quot;-o&quot;) to pass additional options for the &quot;ssh&quot; command used to run that connection. We just need to use such mechanism to pass the path to the control socket.</p> <p>For instance, for the particular case of &quot;sftp&quot;:</p>  <pre>  $cp = $ssh-&gt;get_ctl_path;
  system &quot;sftp&quot;, &quot;-oControlPath=$cp&quot;, $host;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>OpenSSH client documentation <b><a href="/docs/linux/man/1-ssh/">ssh</a></b>(1), <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5), the project web &lt;http://www.openssh.org&gt; and its FAQ &lt;http://www.openbsd.org/openssh/faq.html&gt;. <b><a href="/docs/linux/man/1-scp/">scp</a></b>(1) and <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1). The OpenSSH Wikibook &lt;http://en.wikibooks.org/wiki/OpenSSH&gt;.</p>
<p>Net::OpenSSH::Gateway for detailed instruction about how to get this module to connect to hosts through proxies and other SSH gateway servers.</p>
<p>Core perl documentation perlipc, &quot;open&quot; in perlfunc, &quot;waitpid&quot; in perlfunc.</p>
<p>IO::Pty to known how to use the pseudo tty objects returned by several methods on this package.</p>
<p>Net::SFTP::Foreign provides a compatible SFTP implementation.</p>
<p>Expect can be used to interact with commands run through this module on the remote machine (see also the &quot;expect.pl&quot; and &lt;autosudo.pl&gt; scripts in the examples directory).</p>
<p>SSH::OpenSSH::Parallel is an advanced scheduler that allows one to run commands in remote hosts in parallel. It is obviously based on Net::OpenSSH.</p>
<p>SSH::Batch allows one to run remote commands in parallel in a cluster. It is build on top on &quot;Net::OpenSSH&quot; also.</p>
<p>Other Perl SSH clients: Net::SSH::Perl, Net::SSH2, Net::SSH, Net::SSH::Expect, Net::SCP, Net::SSH::Mechanize.</p>
<p>Net::OpenSSH::Compat is a package offering a set of compatibility layers for other SSH modules on top of Net::OpenSSH.</p>
<p>IPC::PerlSSH, GRID::Machine allow execution of Perl code in remote machines through SSH.</p>
<p>SSH::RPC implements an RPC mechanism on top of SSH using Net::OpenSSH to handle the connections.</p>
<p>Net::CLI::Interact allows one to interact with remote shells and other services. It is specially suited for interaction with network equipment. The phrasebook approach it uses is very clever. You may also like to check the other modules &lt;https://metacpan.org/author/OLIVER&gt; from its author, Oliver Gorwits.</p> <h2>BUGS AND SUPPORT</h2> <h3>Experimental features</h3>
<p>Support for the &quot;restart&quot; feature is experimental.</p>
<p>Object::Remote integration is highly experimental.</p>
<p>Support for tunnels targeting Unix sockets is highly experimental.</p>
<p>Support for the &quot;setpgrp&quot; feature is highly experimental.</p>
<p>Support for the gateway feature is highly experimental and mostly stalled.</p>
<p>Support for taint mode is experimental.</p> <h3>Known issues</h3>
<p>Net::OpenSSH does not work on Windows. OpenSSH multiplexing feature requires passing file handles through sockets, something that is not supported by any version of Windows.</p>
<p>It does not work on VMS either... well, probably, it does not work on anything not resembling a modern Linux/Unix OS.</p>
<p>Old versions of OpenSSH &quot;ssh&quot; may leave stdio streams in non-blocking mode. That can result on failures when writing to &quot;STDOUT&quot; or &quot;STDERR&quot; after using the module. In order to work-around this issue, Perl &quot;fcntl&quot; in perlfunc can be used to unset the non-blocking flag:</p>

<pre>  use Fcntl qw(F_GETFL F_SETFL O_NONBLOCK);
  my $flags = fcntl(STDOUT, F_GETFL, 0);
  fcntl(STDOUT, F_SETFL, $flags &amp; ~O_NONBLOCK);
</pre> <h3>Reporting bugs and asking for help</h3>
<p>To report bugs send an email to the address that appear below or use the CPAN bug tracking system at &lt;http://rt.cpan.org&gt;.</p>
<p><b>Post questions related to how to use the module in PerlMonks</b> &lt;http://perlmonks.org/&gt;, you will probably get faster responses than if you address me directly and I visit PerlMonks quite often, so I will see your question anyway.</p> <h3>Commercial support</h3>
<p>Commercial support, professional services and custom software development around this module are available through my current company. Drop me an email with a rough description of your requirements and we will get back to you ASAP.</p> <h3>My wishlist</h3>
<p>If you like this module and you are feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;.</p>
<p>Also consider contributing to the OpenSSH project this module builds upon: &lt;http://www.openssh.org/donations.html&gt;.</p> <h2>TODO</h2>
<p>- Tests for &quot;scp_*&quot;, &quot;rsync_*&quot; and &quot;sftp&quot; methods</p>
<p>- Make &quot;pipe_in&quot; and &quot;pipe_out&quot; methods &quot;open_ex&quot; based</p>
<p>- &quot;auto_discard_streams&quot; feature for mod_perl2 and similar environments</p>
<p>- Refactor open_ex support for multiple commands, maybe just keeping <br/> tunnel, ssh and raw</p>
<p>Send your feature requests, ideas or any feedback, please!</p> <h2>CONTRIBUTING CODE</h2>
<p>The source code of this module is hosted at GitHub: &lt;http://github.com/salva/p5-Net-OpenSSH&gt;.</p>
<p>Code contributions to the module are welcome but you should obey the following rules:</p>
<dl> 
<dt>Only Perl 5.8.4 required</dt> 
<dd>Yes, that's pretty old, but Net::OpenSSH is intended to be also used by system administrators that sometimes have to struggle with old systems. The reason to pick 5.8.4 is that it has been the default perl on Solaris for a long time.</dd> 
<dt>Avoid the &quot;All the world's a Linux PC&quot; syndrome</dt> 
<dd>The module should work on any (barely) sane Unix or Linux operating system. Specially, it should not be assumed that the over-featured GNU utilities and toolchain are available.</dd> 
<dt>Dependencies are optional</dt> 
<dd>In order to make the module very easy to install, no mandatory dependencies on other CPAN modules are allowed. <p>Optional modules, that are loaded only on demand, are acceptable when they are used for adding new functionality (as it is done, for instance, with IO::Pty).</p> <p>Glue code for integration with 3rd party modules is also allowed (as it is done with Expect).</p> <p>Usage of language extension modules and alike is not acceptable.</p> </dd> 
<dt>Tests should be lax</dt> 
<dd>We don't want false negatives when testing. In case of doubt tests should succeed. <p>Also, in case of tests invoking some external program, it should be checked that the external program is available and that it works as expected or otherwise skip those tests.</p> </dd> 
<dt>Backward compatibility</dt> 
<dd>Nowadays Net::OpenSSH is quite stable and there are lots of scripts out there using it that we don't want to break, so, keeping the API backward compatible is a top priority. <p>Probably only security issues could now justify a backward incompatible change.</p> </dd> 
<dt>Follow my coding style</dt> 
<dd>Look at the rest of the code. <p>I let Emacs do the formatting for me using cperl-mode PerlStyle.</p> </dd> 
<dt>Talk to me</dt> 
<dd>Before making a large change or implementing a new feature get in touch with me. <p>I may have my own ideas about how things should be done. It is better if you know them before hand, otherwise, you risk getting your patch rejected.</p> </dd>
</dl>
<p>Well, actually you should know that I am quite good at rejecting patches but it is not my fault!</p>
<p>Most of the patches I get are broken in some way: they don't follow the main module principles, sometimes the author didn't get the full picture and solved the issue in a short-sighted way, etc.</p>
<p>In any case, you should not be discouraged to contribute. Even if your patch is not applied directly, seeing how it solves your requirements or, in the case of bugs, the underlying problem analysis may be very useful and help me to do it... my way.</p>
<p>I always welcome documentation corrections and improvements.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2022 by Salvador Fandiño (sfandino@yahoo.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
