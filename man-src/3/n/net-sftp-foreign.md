---
title: "Net::SFTP::Foreign(3)"
name: "net-sftp-foreign"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sftp-foreign/"
description: "Net::SFTP::Foreign – SSH File Transfer Protocol client"
---

<p>Net::SFTP::Foreign – SSH File Transfer Protocol client</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SFTP::Foreign;
    my $sftp = Net::SFTP::Foreign-&gt;new($host);
    $sftp-&gt;die_on_error("Unable to establish SFTP connection");
    $sftp-&gt;setcwd($path) or die "unable to change cwd: " . $sftp-&gt;error;
    $sftp-&gt;get("foo", "bar") or die "get failed: " . $sftp-&gt;error;
    $sftp-&gt;put("bar", "baz") or die "put failed: " . $sftp-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>SFTP stands for SSH File Transfer Protocol and is a method of transferring files between machines over a secure, encrypted connection (as opposed to regular FTP, which functions over an insecure connection). The security in SFTP comes through its integration with SSH, which provides an encrypted transport layer over which the SFTP commands are executed.</p>
<p>Net::SFTP::Foreign is a Perl client for the SFTP version 3 as defined in the SSH File Transfer Protocol IETF draft, which can be found at &lt;http://www.openssh.org/txt/draft-ietf-secsh-filexfer-02.txt&gt; (also included on this package distribution, on the &quot;rfc&quot; directory).</p>
<p>Net::SFTP::Foreign uses any compatible &quot;ssh&quot; command installed on the system (for instance, OpenSSH &quot;ssh&quot;) to establish the secure connection to the remote server.</p>
<p>A wrapper module Net::SFTP::Foreign::Compat is also provided for compatibility with Net::SFTP.</p> <h3>Net::SFTP::Foreign Vs. Net::SFTP Vs. Net::SSH2::SFTP</h3>
<p>Why should I prefer Net::SFTP::Foreign over Net::SFTP?</p>
<p>Well, both modules have their pros and cons:</p>
<p>Net::SFTP::Foreign does not require a bunch of additional modules and external libraries to work, just the OpenBSD SSH client (or any other client compatible enough).</p>
<p>I trust OpenSSH SSH client more than Net::SSH::Perl, there are lots of paranoid people ensuring that OpenSSH doesn't have security holes!!!</p>
<p>If you have an SSH infrastructure already deployed, by using the same binary SSH client, Net::SFTP::Foreign ensures a seamless integration within your environment (configuration files, keys, etc.).</p>
<p>Net::SFTP::Foreign is much faster transferring files, specially over networks with high (relative) latency.</p>
<p>Net::SFTP::Foreign provides several high level methods not available from Net::SFTP as for instance &quot;find&quot;, &quot;glob&quot;, &quot;rget&quot;, &quot;rput&quot;, &quot;rremove&quot;, &quot;mget&quot;, &quot;mput&quot;.</p>
<p>On the other hand, using the external command means an additional process being launched and running, depending on your OS this could eat more resources than the in process pure perl implementation provided by Net::SSH::Perl.</p>
<p>Net::SSH2 is a module wrapping libssh2, an SSH version 2 client library written in C. It is a very active project that aims to replace Net::SSH::Perl. Unfortunately, libssh2 SFTP functionality (available in Perl via Net::SSH2::SFTP) is rather limited and its performance very poor.</p>
<p>Later versions of Net::SFTP::Foreign can use Net::SSH2 as the transport layer via the backend module Net::SFTP::Foreign::Backend::Net_SSH2.</p> <h3>Error handling</h3>
<p>The method &quot;$sftp-&gt;error&quot; can be used to check for errors after every method call. For instance:</p>

<pre>  $sftp = Net::SFTP::Foreign-&gt;new($host);
  $sftp-&gt;error and die &quot;unable to connect to remote host: &quot; . $sftp-&gt;error;
</pre>
<p>Also, the &quot;die_on_error&quot; method provides a handy shortcut for the last line:</p>

<pre>  $sftp = Net::SFTP::Foreign-&gt;new($host);
  $sftp-&gt;die_on_error(&quot;unable to connect to remote host&quot;);
</pre>
<p>The &quot;status&quot; method can also be used to get the value for the last SFTP status response, but that is only useful when calling low level methods mapping to single SFTP primitives. In any case, it should be considered an implementation detail of the module usable only for troubleshooting and error reporting.</p> <h3>autodie mode</h3>
<p>When the &quot;autodie&quot; mode is set at construction time, non-recoverable errors are automatically promoted to exceptions. For instance:</p>

<pre>  $sftp = Net::SFTP::Foreign-&gt;new($host, autodie =&gt; 1);
  my $ls = $sftp-&gt;ls(&quot;/bar&quot;);
  # dies as: &quot;Couldn't open remote dir '/bar': No such file&quot;
</pre>
<p><i>Error handling in non-recursive methods</i></p>
<p>Most of the non-recursive methods available from this package return undef on failure and a true value or the requested data on success.</p>
<p>For instance:</p>

<pre>  $sftp-&gt;get($from, $to) or die &quot;get failed!&quot;;
</pre>
<p><i>Error handling in recursive methods</i></p>
<p>Recursive methods (i.e. &quot;find&quot;, &quot;rget&quot;, &quot;rput&quot;, &quot;rremove&quot;) do not stop on errors but just skip the affected files and directories and keep going.</p>
<p>After a call to a recursive method, the error indicator is only set when an unrecoverable error is found (i.e. a connection lost). For instance, this code doesn't work as expected:</p>

<pre>  $sftp-&gt;rremove($dir);
  $sftp-&gt;error and die &quot;rremove failed&quot;; # this is wrong!!!
</pre>
<p>This does:</p>

<pre>  my $errors;
  $sftp-&gt;rremove($dir, on_error =&gt; sub { $errors++});
  $errors and die &quot;rremove failed&quot;;
</pre>
<p>The &quot;autodie&quot; mode is disabled when an &quot;on_error&quot; handler is passed to methods accepting it:</p>

<pre>  my $sftp = Net::SFTP::Foreign-&gt;new($host, autodie =&gt; 1);
  # prints &quot;foo!&quot; and does not die:
  $sftp-&gt;find(&quot;/sdfjkalshfl&quot;, # nonexistent directory
              on_error =&gt; sub { print &quot;foo!\n&quot; });
  # dies:
  $sftp-&gt;find(&quot;/sdfjkalshfl&quot;);
</pre> <h3>API</h3>
<p>The methods available from this module are described below.</p>
<p>Don't forget to read also the FAQ and BUGS sections at the end of this document!</p>
<dl> 
<dt>Net::SFTP::Foreign-&gt;new($host, %args)</dt> 
 
<dt>Net::SFTP::Foreign-&gt;new(%args)</dt> 
<dd>Opens a new SFTP connection with a remote host $host, and returns a Net::SFTP::Foreign object representing that open connection. <p>An explicit check for errors should be included always after the constructor call:</p>  <pre>  my $sftp = Net::SFTP::Foreign-&gt;new(...);
  $sftp-&gt;die_on_error(&quot;SSH connection failed&quot;);
    </pre> <p>The optional arguments accepted are as follows:</p> </dd>
</dl> <dl> 
<dt>host =&gt; $hostname</dt> 
<dd>remote host name</dd> 
<dt>user =&gt; $username</dt> 
<dd>username to log in to the remote server. This should be your SSH login, and can be empty, in which case the username is drawn from the user executing the process.</dd> 
<dt>port =&gt; $portnumber</dt> 
<dd>port number where the remote SSH server is listening</dd> 
<dt>ssh1 =&gt; 1</dt> 
<dd>use old SSH1 approach for starting the remote SFTP server.</dd> 
<dt>more =&gt; [@more_ssh_args]</dt> 
<dd>additional args passed to &quot;ssh&quot; command. <p>For debugging purposes you can run &quot;ssh&quot; in verbose mode passing it the &quot;-v&quot; option:</p>  <pre>  my $sftp = Net::SFTP::Foreign-&gt;new($host, more =&gt; '-v');
    </pre> <p>Note that this option expects a single command argument or a reference to an array of arguments. For instance:</p>  <pre>  more =&gt; '-v'         # right
  more =&gt; ['-v']       # right
  more =&gt; &quot;-c $cipher&quot;    # wrong!!!
  more =&gt; [-c =&gt; $cipher] # right
    </pre> </dd> 
<dt>timeout =&gt; $seconds</dt> 
<dd>when this parameter is set, the connection is dropped if no data arrives on the SSH socket for the given time while waiting for some command to complete. <p>When the timeout expires, the current method is aborted and the SFTP connection becomes invalid.</p> <p>Note that the given value is used internally to time out low level operations. The high level operations available through the API may take longer to expire (sometimes up to 4 times longer).</p> <p>The &quot;Windows&quot; backend used by default when the operating system is MS Windows (though, not under Cygwin perl), does not support timeouts. To overcome this limitation you can switch to the &quot;Net_SSH2&quot; backend or use Net::SSH::Any that provides its own backend supporting timeouts.</p> </dd> 
<dt>fs_encoding =&gt; $encoding</dt> 
<dd>Version 3 of the SFTP protocol (the one supported by this module) knows nothing about the character encoding used on the remote filesystem to represent file and directory names. <p>This option allows one to select the encoding used in the remote machine. The default value is &quot;utf8&quot;.</p> <p>For instance:</p>  <pre>  $sftp = Net::SFTP::Foreign-&gt;new('user@host', fs_encoding =&gt; 'latin1');
    </pre> <p>will convert any path name passed to any method in this package to its &quot;latin1&quot; representation before sending it to the remote side.</p> <p>Note that this option will not affect file contents in any way.</p> <p>This feature is not supported in perl 5.6 due to incomplete Unicode support in the interpreter.</p> </dd> 
<dt>key_path =&gt; $filename</dt> 
 
<dt>key_path =&gt; \@filenames</dt> 
<dd>asks &quot;ssh&quot; to use the key(s) in the given file(s) for authentication.</dd> 
<dt>password =&gt; $password</dt> 
<dd>Logs into the remote host using password authentication with the given password. <p>Password authentication is only available if the module IO::Pty is installed. Note also, that on Windows this module is only available when running the Cygwin port of Perl.</p> </dd> 
<dt>asks_for_username_at_login =&gt; 0|'auto'|1</dt> 
<dd>During the interactive authentication dialog, most SSH servers only ask for the user password as the login name is passed inside the SSH protocol. But under some uncommon servers or configurations it is possible that a username is also requested. <p>When this flag is set to 1, the username will be send unconditionally at the first remote prompt and then the password at the second.</p> <p>When it is set to &quot;auto&quot; the module will use some heuristics in order to determine if it is being asked for an username.</p> <p>When set to 0, the username will never be sent during the authentication dialog. This is the default.</p> </dd> 
<dt>password_prompt =&gt; $regex_or_str</dt> 
<dd>The module expects the password prompt from the remote server to end in a colon or a question mark. This seems to cover correctly 99% of real life cases. <p>Otherwise this option can be used to handle the exceptional cases. For instance:</p>  <pre>  $sftp = Net::SFTP::Foreign-&gt;new($host, password =&gt; $password,
                                  password_prompt =&gt; qr/\bpassword&gt;\s*$/);
    </pre> <p>Note that your script will hang at the login phase if the wrong prompt is used.</p> </dd> 
<dt>passphrase =&gt; $passphrase</dt> 
<dd>Logs into the remote server using a passphrase protected private key. <p>Requires also the module IO::Pty.</p> </dd> 
<dt>expect_log_user =&gt; $bool</dt> 
<dd>This feature is obsolete as Expect is not used anymore to handle password authentication.</dd> 
<dt>ssh_cmd =&gt; $sshcmd</dt> 
 
<dt>ssh_cmd =&gt; \@sshcmd</dt> 
<dd>name of the external SSH client. By default &quot;ssh&quot; is used. <p>For instance:</p>  <pre>  $sftp = Net::SFTP::Foreign-&gt;new($host, ssh_cmd =&gt; 'plink');
    </pre> <p>When an array reference is used, its elements are inserted at the beginning of the system call. That allows one, for instance, to connect to the target host through some SSH proxy:</p>  <pre>  $sftp = Net::SFTP::Foreign-&gt;new($host,
              ssh_cmd =&gt; [qw(ssh -l user proxy.server ssh)]);
    </pre> <p>But note that the module will not handle password authentication for those proxies.</p> </dd> 
<dt>ssh_cmd_interface =&gt; 'plink' or 'ssh' or 'tectia'</dt> 
<dd>declares the command line interface that the SSH client used to connect to the remote host understands. Currently &quot;plink&quot;, &quot;ssh&quot; and &quot;tectia&quot; are supported. <p>This option would be rarely required as the module infers the interface from the SSH command name.</p> </dd> 
<dt>transport =&gt; $fh</dt> 
 
<dt>transport =&gt; [$in_fh, $out_fh]</dt> 
 
<dt>transport =&gt; [$in_fh, $out_fh, $pid]</dt> 
<dd>allows one to use an already open pipe or socket as the transport for the SFTP protocol. <p>It can be (ab)used to make this module work with password authentication or with keys requiring a passphrase.</p> <p>&quot;in_fh&quot; is the file handler used to read data from the remote server, &quot;out_fh&quot; is the file handler used to write data.</p> <p>On some systems, when using a pipe as the transport, closing it, does not cause the process at the other side to exit. The additional $pid argument can be used to instruct this module to kill that process if it doesn't exit by itself.</p> </dd> 
<dt>open2_cmd =&gt; [@cmd]</dt> 
 
<dt>open2_cmd =&gt; $cmd;</dt> 
<dd>allows one to completely redefine how &quot;ssh&quot; is called. Its arguments are passed to IPC::Open2::open2 to open a pipe to the remote server.</dd> 
<dt>stderr_fh =&gt; $fh</dt> 
<dd>redirects the output sent to stderr by the SSH subprocess to the given file handle. <p>It can be used to suppress banners:</p>  <pre>  open my $ssherr, '&gt;', '/dev/null' or die &quot;unable to open /dev/null&quot;;
  my $sftp = Net::SFTP::Foreign-&gt;new($host,
                                     stderr_fh =&gt; $ssherr);
    </pre> <p>Or to send SSH stderr to a file in order to capture errors for later analysis:</p>  <pre>  my $ssherr = File::Temp-&gt;new or die &quot;File::Temp-&gt;new failed&quot;;
  my $sftp = Net::SFTP::Foreign-&gt;new($hostname, more =&gt; ['-v'],
                                     stderr_fh =&gt; $ssherr);
  if ($sftp-&gt;error) {
    print &quot;sftp error: &quot;.$sftp-&gt;error.&quot;\n&quot;;
    seek($ssherr, 0, 0);
    while (&lt;$ssherr&gt;) {
      print &quot;captured stderr: $_&quot;;
    }
  }
    </pre> </dd> 
<dt>stderr_discard =&gt; 1</dt> 
<dd>redirects stderr to /dev/null</dd> 
<dt>block_size =&gt; $default_block_size</dt> 
 
<dt>queue_size =&gt; $default_queue_size</dt> 
<dd>default &quot;block_size&quot; and &quot;queue_size&quot; used for read and write operations (see the &quot;put&quot; or &quot;get&quot; documentation).</dd> 
<dt>autoflush =&gt; $bool</dt> 
<dd>by default, and for performance reasons, write operations are cached, and only when the write buffer becomes big enough is the data written to the remote file. Setting this flag makes the write operations immediate.</dd> 
<dt>write_delay =&gt; $bytes</dt> 
<dd>This option determines how many bytes are buffered before the real SFTP write operation is performed.</dd> 
<dt>read_ahead =&gt; $bytes</dt> 
<dd>On read operations this option determines how many bytes to read in advance so that later read operations can be fulfilled from the buffer. <p>Using a high value will increase the performance of the module for a sequential reads access pattern but degrade it for a short random reads access pattern. It can also cause synchronization problems if the file is concurrently modified by other parties (&quot;flush&quot; can be used to discard all the data inside the read buffer on demand).</p> <p>The default value is set dynamically considering some runtime parameters and given options, though it tends to favor the sequential read access pattern.</p> </dd> 
<dt>autodisconnect =&gt; $ad</dt> 
<dd>by default, the SSH connection is closed from the DESTROY method when the object goes out of scope on the process and thread where it was created. This option allows one to customize this behaviour. <p>The acceptable values for $ad are:</p> </dd>
</dl> <dl> 
<dt>'0'</dt> 
<dd>Never try to disconnect this object when exiting from any process. <p>On most operating systems, the SSH process will exit when the last process connected to it ends, but this is not guaranteed.</p> <p>You can always call the &quot;disconnect&quot; method explicitly to end the connection at the right time from the right place.</p> </dd> 
<dt>'1'</dt> 
<dd>Disconnect on exit from any thread or process.</dd> 
<dt>'2'</dt> 
<dd>Disconnect on exit from the current process/thread only. This is the default.</dd>
</dl> <p>See also the &quot;disconnect&quot; and &quot;autodisconnect&quot; methods.</p> <dl> 
<dt>late_set_perm =&gt; $bool</dt> 
<dd>See the FAQ below.</dd> 
<dt>dirty_cleanup =&gt; $bool</dt> 
<dd>Sets the &quot;dirty_cleanup&quot; flag in a per object basis (see the BUGS section).</dd> 
<dt>backend =&gt; $backend</dt> 
<dd>From version 1.57 Net::SFTP::Foreign supports plugable backends in order to allow other ways to communicate with the remote server in addition to the default <i>pipe-to-ssh-process</i>. <p>Custom backends may change the set of options supported by the &quot;new&quot; method.</p> </dd> 
<dt>autodie =&gt; $bool</dt> 
<dd>Enables the autodie mode that will cause the module to die when any error is found (a la autodie).</dd>
</dl> 
<dl> 
<dt>$sftp-&gt;error</dt> 
<dd>Returns the error code from the last executed command. The value returned is similar to $!, when used as a string it yields the corresponding error string. <p>See Net::SFTP::Foreign::Constants for a list of possible error codes and how to import them on your scripts.</p> </dd> 
<dt>$sftp-&gt;die_on_error($msg)</dt> 
<dd>Convenience method:  <pre>  $sftp-&gt;die_on_error(&quot;Something bad happened&quot;);
  # is a shortcut for...
  $sftp-&gt;error and die &quot;Something bad happened: &quot; . $sftp-&gt;error;
    </pre> </dd> 
<dt>$sftp-&gt;status</dt> 
<dd>Returns the code from the last SSH2_FXP_STATUS response. It is also a dualvar that yields the status string when used as a string. <p>Usually &quot;$sftp-&gt;error&quot; should be checked first to see if there was any error and then &quot;$sftp-&gt;status&quot; to find out its low level cause.</p> </dd> 
<dt>$sftp-&gt;cwd</dt> 
<dd>Returns the remote current working directory. <p>When a relative remote path is passed to any of the methods on this package, this directory is used to compose the absolute path.</p> </dd> 
<dt>$sftp-&gt;setcwd($dir, %opts)</dt> 
<dd>Changes the remote current working directory. The remote directory should exist, otherwise the call fails. <p>Returns the new remote current working directory or undef on failure.</p> <p>Passing &quot;undef&quot; as the $dir argument resets the cwd to the server default which is usually the user home but not always.</p> <p>The method accepts the following options:</p> </dd>
</dl> <dl> 
<dt>check =&gt; 0</dt> 
<dd>By default the given target directory is checked against the remote server to ensure that it actually exists and that it is a directory. Some servers may fail to honor those requests even for valid directories (i.e. when the directory has the hidden flag set). <p>This option allows one to disable those checks and just sets the cwd to the given value blindly.</p> </dd>
</dl> 
<dl> 
<dt>$sftp-&gt;get($remote, $local, %options)</dt> 
<dd>Copies remote file $remote to local $local. By default file attributes are also copied (permissions, atime and mtime). For instance:  <pre>  $sftp-&gt;get('/var/log/messages', '/tmp/messages')
    or die &quot;file transfer failed: &quot; . $sftp-&gt;error;
    </pre> <p>A file handle can also be used as the local target. In that case, the remote file contents are retrieved and written to the given file handle. Note also that the handle is not closed when the transmission finish.</p>  <pre>  open F, '| gzip -c &gt; /tmp/foo' or die ...;
  $sftp-&gt;get(&quot;/etc/passwd&quot;, \*F)
    or die &quot;get failed: &quot; . $sftp-&gt;error;
  close F or die ...;
    </pre> <p>Accepted options (not all combinations are possible):</p> </dd>
</dl> <dl> 
<dt>copy_time =&gt; $bool</dt> 
<dd>determines if access and modification time attributes have to be copied from remote file. Default is to copy them.</dd> 
<dt>copy_perm =&gt; $bool</dt> 
<dd>determines if permission attributes have to be copied from remote file. Default is to copy them after applying the local process umask.</dd> 
<dt>umask =&gt; $umask</dt> 
<dd>allows one to select the umask to apply when setting the permissions of the copied file. Default is to use the umask for the current process or 0 if the &quot;perm&quot; option is also used.</dd> 
<dt>perm =&gt; $perm</dt> 
<dd>sets the permission mask of the file to be $perm, remote permissions are ignored.</dd> 
<dt>resume =&gt; 1 | 'auto'</dt> 
<dd>resumes an interrupted transfer. <p>If the &quot;auto&quot; value is given, the transfer will be resumed only when the local file is newer than the remote one.</p> <p>&quot;get&quot; transfers can not be resumed when a data conversion is in place.</p> </dd> 
<dt>append =&gt; 1</dt> 
<dd>appends the contents of the remote file at the end of the local one instead of overwriting it. If the local file does not exist a new one is created.</dd> 
<dt>overwrite =&gt; 0</dt> 
<dd>setting this option to zero cancels the transfer when a local file of the same name already exists.</dd> 
<dt>numbered =&gt; 1</dt> 
<dd>modifies the local file name inserting a sequence number when required in order to avoid overwriting local files. <p>For instance:</p>  <pre>  for (1..2) {
    $sftp-&gt;get(&quot;data.txt&quot;, &quot;data.txt&quot;, numbered =&gt; 1);
  }
    </pre> <p>will copy the remote file as &quot;data.txt&quot; the first time and as &quot;data(1).txt&quot; the second one.</p> <p>If a scalar reference is passed as the numbered value, the final target will be stored in the value pointed by the reference. For instance:</p>  <pre>  my $target;
  $sftp-&gt;get(&quot;data.txt&quot;, &quot;data.txt&quot;, numbered =&gt; \$target);
  say &quot;file was saved as $target&quot; unless $sftp-&gt;error
    </pre> </dd> 
<dt>atomic =&gt; 1</dt> 
<dd>The remote file contents are transferred into a temporal file that once the copy completes is renamed to the target destination. <p>If not-overwrite of remote files is also requested, an empty file may appear at the target destination before the rename operation is performed. This is due to limitations of some operating/file systems.</p> </dd> 
<dt>mkpath =&gt; 0</dt> 
<dd>By default the method creates any non-existent parent directory for the given target path. That feature can be disabled setting this flag to 0.</dd> 
<dt>cleanup =&gt; 1</dt> 
<dd>If the transfer fails, remove the incomplete file. <p>This option is set to by default when there is not possible to resume the transfer afterwards (i.e., when using `atomic` or `numbered` options).</p> </dd> 
<dt>best_effort =&gt; 1</dt> 
<dd>Ignore minor errors as setting time or permissions.</dd> 
<dt>conversion =&gt; $conversion</dt> 
<dd>on the fly data conversion of the file contents can be performed with this option. See &quot;On the fly data conversion&quot; below.</dd> 
<dt>callback =&gt; $callback</dt> 
<dd>$callback is a reference to a subroutine that will be called after every iteration of the download process. <p>The callback function will receive as arguments: the current Net::SFTP::Foreign object; the data read from the remote file; the offset from the beginning of the file in bytes; and the total size of the file in bytes.</p> <p>This mechanism can be used to provide status messages, download progress meters, etc.:</p>  <pre>    sub callback {
        my($sftp, $data, $offset, $size) = @_;
        print &quot;Read $offset / $size bytes\r&quot;;
    }
    </pre> <p>The &quot;abort&quot; method can be called from inside the callback to abort the transfer:</p>  <pre>    sub callback {
        my($sftp, $data, $offset, $size) = @_;
        if (want_to_abort_transfer()) {
            $sftp-&gt;abort(&quot;You wanted to abort the transfer&quot;);
        }
    }
    </pre> <p>The callback will be called one last time with an empty data argument to indicate the end of the file transfer.</p> <p>The size argument can change between different calls as data is transferred (for instance, when on-the-fly data conversion is being performed or when the size of the file can not be retrieved with the &quot;stat&quot; SFTP command before the data transfer starts).</p> </dd> 
<dt>block_size =&gt; $bytes</dt> 
<dd>size of the blocks the file is being split on for transfer. Incrementing this value can improve performance but most servers limit the maximum size.</dd> 
<dt>queue_size =&gt; $size</dt> 
<dd>read and write requests are pipelined in order to maximize transfer throughput. This option allows one to set the maximum number of requests that can be concurrently waiting for a server response.</dd>
</dl> 
<dl> 
<dt>$sftp-&gt;get_content($remote)</dt> 
<dd>Returns the content of the remote file.</dd> 
<dt>$sftp-&gt;get_symlink($remote, $local, %opts)</dt> 
<dd>copies a symlink from the remote server to the local file system <p>The accepted options are &quot;overwrite&quot; and &quot;numbered&quot;. They have the same effect as for the &quot;get&quot; method.</p> </dd> 
<dt>$sftp-&gt;put($local, $remote, %opts)</dt> 
<dd>Uploads a file $local from the local host to the remote host saving it as $remote. By default file attributes are also copied. For instance:  <pre>  $sftp-&gt;put(&quot;test.txt&quot;, &quot;test.txt&quot;)
    or die &quot;put failed: &quot; . $sftp-&gt;error;
    </pre> <p>A file handle can also be passed in the $local argument. In that case, data is read from there and stored in the remote file. UTF8 data is not supported unless a custom converter callback is used to transform it to bytes. The method will croak if it encounters any data in perl internal UTF8 format. Note also that the handle is not closed when the transmission finish.</p> <p>Example:</p>  <pre>  binmode STDIN;
  $sftp-&gt;put(\*STDIN, &quot;stdin.dat&quot;) or die &quot;put failed&quot;;
  close STDIN;
    </pre> <p>This method accepts several options:</p> </dd>
</dl> <dl> 
<dt>copy_time =&gt; $bool</dt> 
<dd>determines if access and modification time attributes have to be copied from remote file. Default is to copy them.</dd> 
<dt>copy_perm =&gt; $bool</dt> 
<dd>determines if permission attributes have to be copied from remote file. Default is to copy them after applying the local process umask.</dd> 
<dt>umask =&gt; $umask</dt> 
<dd>allows one to select the umask to apply when setting the permissions of the copied file. Default is to use the umask for the current process.</dd> 
<dt>perm =&gt; $perm</dt> 
<dd>sets the permission mask of the file to be $perm, umask and local permissions are ignored.</dd> 
<dt>overwrite =&gt; 0</dt> 
<dd>by default &quot;put&quot; will overwrite any pre-existent file with the same name at the remote side. Setting this flag to zero will make the method fail in that case.</dd> 
<dt>numbered =&gt; 1</dt> 
<dd>when set, a sequence number is added to the remote file name in order to avoid overwriting pre-existent files. Off by default.</dd> 
<dt>append =&gt; 1</dt> 
<dd>appends the local file at the end of the remote file instead of overwriting it. If the remote file does not exist a new one is created. Off by default.</dd> 
<dt>resume =&gt; 1 | 'auto'</dt> 
<dd>resumes an interrupted transfer. <p>If the &quot;auto&quot; value is given, the transfer will be resumed only when the remote file is newer than the local one.</p> </dd> 
<dt>sparse =&gt; 1</dt> 
<dd>Blocks that are all zeros are skipped possibly creating an sparse file on the remote host.</dd> 
<dt>mkpath =&gt; 0</dt> 
<dd>By default the method creates any non-existent parent directory for the given target path. That feature can be disabled setting this flag to 0.</dd> 
<dt>atomic =&gt; 1</dt> 
<dd>The local file contents are transferred into a temporal file that once the copy completes is renamed to the target destination. <p>This operation relies on the SSH server to perform an overwriting/non-overwriting atomic rename operation free of race conditions.</p> <p>OpenSSH server does it correctly on top of Linux/UNIX native file systems (i.e. ext[234]&gt;, ffs or zfs) but has problems on file systems not supporting hard links (i.e. FAT) or on operating systems with broken POSIX semantics as Windows.</p> </dd> 
<dt>cleanup =&gt; 1</dt> 
<dd>If the transfer fails, attempts to remove the incomplete file. Cleanup may fail (for example, if the SSH connection gets broken). <p>This option is set by default when the transfer is not resumable (i.e., when using `atomic` or `numbered` options).</p> </dd> 
<dt>best_effort =&gt; 1</dt> 
<dd>Ignore minor errors, as setting time and permissions on the remote file.</dd> 
<dt>conversion =&gt; $conversion</dt> 
<dd>on the fly data conversion of the file contents can be performed with this option. See &quot;On the fly data conversion&quot; below.</dd> 
<dt>callback =&gt; $callback</dt> 
<dd>$callback is a reference to a subroutine that will be called after every iteration of the upload process. <p>The callback function will receive as arguments: the current Net::SFTP::Foreign object; the data that is going to be written to the remote file; the offset from the beginning of the file in bytes; and the total size of the file in bytes.</p> <p>The callback will be called one last time with an empty data argument to indicate the end of the file transfer.</p> <p>The size argument can change between calls as data is transferred (for instance, when on the fly data conversion is being performed).</p> <p>This mechanism can be used to provide status messages, download progress meters, etc.</p> <p>The &quot;abort&quot; method can be called from inside the callback to abort the transfer.</p> </dd> 
<dt>block_size =&gt; $bytes</dt> 
<dd>size of the blocks the file is being split on for transfer. Incrementing this value can improve performance but some servers limit its size and if this limit is overpassed the command will fail.</dd> 
<dt>queue_size =&gt; $size</dt> 
<dd>read and write requests are pipelined in order to maximize transfer throughput. This option allows one to set the maximum number of requests that can be concurrently waiting for a server response.</dd> 
<dt>late_set_perm =&gt; $bool</dt> 
<dd>See the FAQ below.</dd>
</dl> 
<dl> 
<dt>$sftp-&gt;put_content($bytes, $remote, %opts)</dt> 
<dd>Creates (or overwrites) a remote file whose content is the passed data.</dd> 
<dt>$sftp-&gt;put_symlink($local, $remote, %opts)</dt> 
<dd>Copies a local symlink to the remote host. <p>The accepted options are &quot;overwrite&quot; and &quot;numbered&quot;.</p> </dd> 
<dt>$sftp-&gt;<b>abort()</b></dt> 
 
<dt>$sftp-&gt;abort($msg)</dt> 
<dd>This method, when called from inside a callback sub, causes the current transfer to be aborted <p>The error state is set to SFTP_ERR_ABORTED and the optional $msg argument is used as its textual value.</p> </dd> 
<dt>$sftp-&gt;ls($remote, %opts)</dt> 
<dd>Fetches a listing of the remote directory $remote. If $remote is not given, the current remote working directory is listed. <p>Returns a reference to a list of entries. Every entry is a reference to a hash with three keys: &quot;filename&quot;, the name of the entry; &quot;longname&quot;, an entry in a &quot;long&quot; listing like &quot;ls -l&quot;; and &quot;a&quot;, a Net::SFTP::Foreign::Attributes object containing file atime, mtime, permissions and size.</p>  <pre>    my $ls = $sftp-&gt;ls('/home/foo')
        or die &quot;unable to retrieve directory: &quot;.$sftp-&gt;error;
    print &quot;$_-&gt;{filename}\n&quot; for (@$ls);
    </pre> <p>The options accepted by this method are as follows (note that usage of some of them can degrade the method performance when reading large directories):</p> </dd>
</dl> <dl> 
<dt>wanted =&gt; qr/.../</dt> 
<dd>Only elements whose name matches the given regular expression are included on the listing.</dd> 
<dt>wanted =&gt; sub {...}</dt> 
<dd>Only elements for which the callback returns a true value are included on the listing. The callback is called with two arguments: the $sftp object and the current entry (a hash reference as described before). For instance:  <pre>  use Fcntl ':mode';
  my $files = $sftp-&gt;ls ( '/home/hommer',
                          wanted =&gt; sub {
                              my $entry = $_[1];
                              S_ISREG($entry-&gt;{a}-&gt;perm)
                          } )
        or die &quot;ls failed: &quot;.$sftp-&gt;error;
    </pre> </dd> 
<dt>no_wanted =&gt; qr/.../</dt> 
 
<dt>no_wanted =&gt; sub {...}</dt> 
<dd>those options have the opposite result to their &quot;wanted&quot; counterparts:  <pre>  my $no_hidden = $sftp-&gt;ls( '/home/homer',
                             no_wanted =&gt; qr/^\./ )
        or die &quot;ls failed&quot;;
    </pre> <p>When both &quot;no_wanted&quot; and &quot;wanted&quot; rules are used, the &quot;no_wanted&quot; rule is applied first and then the &quot;wanted&quot; one (order is important if the callbacks have side effects, experiment!).</p> </dd> 
<dt>ordered =&gt; 1</dt> 
<dd>the list of entries is ordered by filename.</dd> 
<dt>follow_links =&gt; 1</dt> 
<dd>by default, the attributes on the listing correspond to a &quot;lstat&quot; operation, setting this option causes the method to perform &quot;stat&quot; requests instead. &quot;lstat&quot; attributes will still appear for links pointing to non existent places.</dd> 
<dt>atomic_readdir =&gt; 1</dt> 
<dd>reading a directory is not an atomic SFTP operation and the protocol draft does not define what happens if &quot;readdir&quot; requests and write operations (for instance &quot;remove&quot; or &quot;open&quot;) affecting the same directory are intermixed. <p>This flag ensures that no callback call (&quot;wanted&quot;, &quot;no_wanted&quot;) is performed in the middle of reading a directory and has to be set if any of the callbacks can modify the file system.</p> </dd> 
<dt>realpath =&gt; 1</dt> 
<dd>for every file object, performs a realpath operation and populates the &quot;realpath&quot; entry.</dd> 
<dt>names_only =&gt; 1</dt> 
<dd>makes the method return a simple array containing the file names from the remote directory only. For instance, these two sentences are equivalent:  <pre>  my @ls1 = @{ $sftp-&gt;ls('.', names_only =&gt; 1) };
  my @ls2 = map { $_-&gt;{filename} } @{$sftp-&gt;ls('.')};
    </pre> </dd>
</dl> 
<dl> 
<dt>$sftp-&gt;find($path, %opts)</dt> 
 
<dt>$sftp-&gt;find(\@paths, %opts)</dt> 
<dd>Does a recursive search over the given directory $path (or directories @path) and returns a list of the entries found or the total number of them on scalar context. <p>Every entry is a reference to a hash with two keys: &quot;filename&quot;, the full path of the entry; and &quot;a&quot;, a Net::SFTP::Foreign::Attributes object containing file atime, mtime, permissions and size.</p> <p>This method tries to recover and continue under error conditions.</p> <p>The options accepted:</p> </dd>
</dl> <dl> 
<dt>on_error =&gt; sub { ... }</dt> 
<dd>the callback is called when some error is detected, two arguments are passed: the $sftp object and the entry that was being processed when the error happened. For instance:  <pre>  my @find = $sftp-&gt;find( '/',
                          on_error =&gt; sub {
                              my ($sftp, $e) = @_;
                              print STDERR &quot;error processing $e-&gt;{filename}: &quot;
                                   . $sftp-&gt;error;
                          } );
    </pre> </dd> 
<dt>realpath =&gt; 1</dt> 
<dd>calls method &quot;realpath&quot; for every entry, the result is stored under the key &quot;realpath&quot;. This option slows down the process as a new remote query is performed for every entry, specially on networks with high latency.</dd> 
<dt>follow_links =&gt; 1</dt> 
<dd>By default symbolic links are not resolved and appear as that on the final listing. This option causes then to be resolved and substituted by the target file system object. Dangling links are ignored, though they generate a call to the &quot;on_error&quot; callback when stat fails on them. <p>Following symbolic links can introduce loops on the search. Infinite loops are detected and broken but files can still appear repeated on the final listing under different names unless the option &quot;realpath&quot; is also active.</p> </dd> 
<dt>ordered =&gt; 1</dt> 
<dd>By default, the file system is searched in an implementation dependent order (actually optimized for low memory consumption). If this option is included, the file system is searched in a deep-first, sorted by filename fashion.</dd> 
<dt>wanted =&gt; qr/.../</dt> 
 
<dt>wanted =&gt; sub { ... }</dt> 
 
<dt>no_wanted =&gt; qr/.../</dt> 
 
<dt>no_wanted =&gt; sub { ... }</dt> 
<dd>These options have the same effect as on the &quot;ls&quot; method, allowing to filter out unwanted entries (note that filename keys contain <b>full</b> <b>paths</b> here). <p>The callbacks can also be used to perform some action instead of creating the full listing of entries in memory (that could use huge amounts of RAM for big file trees):</p>  <pre>  $sftp-&gt;find($src_dir,
              wanted =&gt; sub {
                  my $fn = $_[1]-&gt;{filename}
                  print &quot;$fn\n&quot; if $fn =~ /\.p[ml]$/;
                  return undef # so it is discarded
              });
    </pre> </dd> 
<dt>descend =&gt; qr/.../</dt> 
 
<dt>descend =&gt; sub { ... }</dt> 
 
<dt>no_descend =&gt; qr/.../</dt> 
 
<dt>no_descend =&gt; sub { ... }</dt> 
<dd>These options, similar to the &quot;wanted&quot; ones, allow one to prune the search, discarding full subdirectories. For instance:  <pre>    use Fcntl ':mode';
    my @files = $sftp-&gt;find( '.',
                             no_descend =&gt; qr/\.svn$/,
                             wanted =&gt; sub {
                                 S_ISREG($_[1]-&gt;{a}-&gt;perm)
                             } );
    </pre> <p>&quot;descend&quot; and &quot;wanted&quot; rules are unrelated. A directory discarded by a &quot;wanted&quot; rule will still be recursively searched unless it is also discarded on a &quot;descend&quot; rule and vice versa.</p> </dd> 
<dt>atomic_readdir =&gt; 1</dt> 
<dd>see &quot;ls&quot; method documentation.</dd> 
<dt>names_only =&gt; 1</dt> 
<dd>makes the method return a list with the names of the files only (see &quot;ls&quot; method documentation). <p>equivalent:</p>  <pre>  my $ls1 = $sftp-&gt;ls('.', names_only =&gt; 1);
    </pre> </dd>
</dl> 
<dl> 
<dt>$sftp-&gt;glob($pattern, %opts)</dt> 
<dd>performs a remote glob and returns the list of matching entries in the same format as the &quot;find&quot; method. <p>This method tries to recover and continue under error conditions.</p> <p>The given pattern can be a UNIX style pattern (see <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7)) or a Regexp object (i.e &quot;qr/foo/&quot;). In the later case, only files on the current working directory will be matched against the Regexp.</p> <p>Accepted options:</p> </dd>
</dl> <dl> 
<dt>ignore_case =&gt; 1</dt> 
<dd>by default the matching over the file system is carried out in a case sensitive fashion, this flag changes it to be case insensitive. <p>This flag is ignored when a Regexp object is used as the pattern.</p> </dd> 
<dt>strict_leading_dot =&gt; 0</dt> 
<dd>by default, a dot character at the beginning of a file or directory name is not matched by wildcards (&quot;*&quot; or &quot;?&quot;). Setting this flags to a false value changes this behaviour. <p>This flag is ignored when a Regexp object is used as the pattern.</p> </dd> 
<dt>follow_links =&gt; 1</dt> 
 
<dt>ordered =&gt; 1</dt> 
 
<dt>names_only =&gt; 1</dt> 
 
<dt>realpath =&gt; 1</dt> 
 
<dt>on_error =&gt; sub { ... }</dt> 
 
<dt>wanted =&gt; ...</dt> 
 
<dt>no_wanted =&gt; ...</dt> 
<dd>these options perform as on the &quot;ls&quot; method.</dd>
</dl> <p>Some usage samples:</p>

<pre>  my $files = $sftp-&gt;glob(&quot;*/lib&quot;);
  my $files = $sftp-&gt;glob(&quot;/var/log/dmesg.*.gz&quot;);
  $sftp-&gt;set_cwd(&quot;/var/log&quot;);
  my $files = $sftp-&gt;glob(qr/^dmesg\.[\d+]\.gz$/);
  my $files = $sftp-&gt;glob(&quot;*/*.pdf&quot;, strict_leading_dot =&gt; 0);
</pre> <dl> 
<dt>$sftp-&gt;rget($remote, $local, %opts)</dt> 
<dd>Recursively copies the contents of remote directory $remote to local directory $local. Returns the total number of elements (files, directories and symbolic links) successfully copied. <p>This method tries to recover and continue when some error happens.</p> <p>The options accepted are:</p> </dd>
</dl> <dl> 
<dt>umask =&gt; $umask</dt> 
<dd>use umask $umask to set permissions on the files and directories created.</dd> 
<dt>copy_perm =&gt; $bool;</dt> 
<dd>if set to a true value, file and directory permissions are copied to the remote server (after applying the umask). On by default.</dd> 
<dt>copy_time =&gt; $bool;</dt> 
<dd>if set to a true value, file atime and mtime are copied from the remote server. By default it is on.</dd> 
<dt>overwrite =&gt; $bool</dt> 
<dd>if set to a true value, when a local file with the same name already exists it is overwritten. On by default.</dd> 
<dt>numbered =&gt; $bool</dt> 
<dd>when required, adds a sequence number to local file names in order to avoid overwriting pre-existent remote files. Off by default.</dd> 
<dt>newer_only =&gt; $bool</dt> 
<dd>if set to a true value, when a local file with the same name already exists it is overwritten only if the remote file is newer.</dd> 
<dt>ignore_links =&gt; $bool</dt> 
<dd>if set to a true value, symbolic links are not copied.</dd> 
<dt>on_error =&gt; sub { ... }</dt> 
<dd>the passed sub is called when some error happens. It is called with two arguments, the $sftp object and the entry causing the error.</dd> 
<dt>wanted =&gt; ...</dt> 
 
<dt>no_wanted =&gt; ...</dt> 
<dd>This option allows one to select which files and directories have to be copied. See also &quot;ls&quot; method docs. <p>If a directory is discarded all of its contents are also discarded (as it is not possible to copy child files without creating the directory first!).</p> </dd> 
<dt>atomic =&gt; 1</dt> 
 
<dt>block_size =&gt; $block_size</dt> 
 
<dt>queue_size =&gt; $queue_size</dt> 
 
<dt>conversion =&gt; $conversion</dt> 
 
<dt>resume =&gt; $resume</dt> 
 
<dt>best_effort =&gt; $best_effort</dt> 
<dd>See &quot;get&quot; method docs.</dd>
</dl> 
<dl> 
<dt>$sftp-&gt;rput($local, $remote, %opts)</dt> 
<dd>Recursively copies the contents of local directory $local to remote directory $remote. <p>This method tries to recover and continue when some error happens.</p> <p>Accepted options are:</p> </dd>
</dl> <dl> 
<dt>umask =&gt; $umask</dt> 
<dd>use umask $umask to set permissions on the files and directories created.</dd> 
<dt>copy_perm =&gt; $bool;</dt> 
<dd>if set to a true value, file and directory permissions are copied to the remote server (after applying the umask). On by default.</dd> 
<dt>copy_time =&gt; $bool;</dt> 
<dd>if set to a true value, file atime and mtime are copied to the remote server. On by default.</dd> 
<dt>perm =&gt; $perm</dt> 
<dd>Sets the permission of the copied files to $perm. For directories the value &quot;$perm|0300&quot; is used. <p>Note that when this option is used, umask and local permissions are ignored.</p> </dd> 
<dt>overwrite =&gt; $bool</dt> 
<dd>if set to a true value, when a remote file with the same name already exists it is overwritten. On by default.</dd> 
<dt>newer_only =&gt; $bool</dt> 
<dd>if set to a true value, when a remote file with the same name already exists it is overwritten only if the local file is newer.</dd> 
<dt>ignore_links =&gt; $bool</dt> 
<dd>if set to a true value, symbolic links are not copied</dd> 
<dt>on_error =&gt; sub { ... }</dt> 
<dd>the passed sub is called when some error happens. It is called with two arguments, the $sftp object and the entry causing the error.</dd> 
<dt>wanted =&gt; ...</dt> 
 
<dt>no_wanted =&gt; ...</dt> 
<dd>This option allows one to select which files and directories have to be copied. See also &quot;ls&quot; method docs. <p>If a directory is discarded all of its contents are also discarded (as it is not possible to copy child files without creating the directory first!).</p> </dd> 
<dt>atomic =&gt; 1</dt> 
 
<dt>block_size =&gt; $block_size</dt> 
 
<dt>queue_size =&gt; $queue_size</dt> 
 
<dt>conversion =&gt; $conversion</dt> 
 
<dt>resume =&gt; $resume</dt> 
 
<dt>best_effort =&gt; $best_effort</dt> 
 
<dt>late_set_perm =&gt; $bool</dt> 
<dd>see &quot;put&quot; method docs.</dd>
</dl> 
<dl> 
<dt>$sftp-&gt;rremove($dir, %opts)</dt> 
 
<dt>$sftp-&gt;rremove(\@dirs, %opts)</dt> 
<dd>recursively remove directory $dir (or directories @dirs) and its contents. Returns the number of elements successfully removed. <p>This method tries to recover and continue when some error happens.</p> <p>The options accepted are:</p> </dd>
</dl> <dl> 
<dt>on_error =&gt; sub { ... }</dt> 
<dd>This callback is called when some error is occurs. The arguments passed are the $sftp object and the current entry (a hash containing the file object details, see &quot;ls&quot; docs for more information).</dd> 
<dt>wanted =&gt; ...</dt> 
 
<dt>no_wanted =&gt; ...</dt> 
<dd>Allows one to select which file system objects have to be deleted.</dd>
</dl> 
<dl> 
<dt>$sftp-&gt;mget($remote, $localdir, %opts)</dt> 
 
<dt>$sftp-&gt;mget(\@remote, $localdir, %opts)</dt> 
<dd>expands the wildcards on $remote or @remote and retrieves all the matching files. <p>For instance:</p>  <pre>  $sftp-&gt;mget(['/etc/hostname.*', '/etc/init.d/*'], '/tmp');
    </pre> <p>The method accepts all the options valid for &quot;glob&quot; and for &quot;get&quot; (except those that do not make sense :-)</p> <p>$localdir is optional and defaults to the process current working directory (&quot;cwd&quot;).</p> <p>Files are saved with the same name they have in the remote server excluding the directory parts.</p> <p>Note that name collisions are not detected. For instance:</p>  <pre> $sftp-&gt;mget([&quot;foo/file.txt&quot;, &quot;bar/file.txt&quot;], &quot;/tmp&quot;)
    </pre> <p>will transfer the first file to &quot;/tmp/file.txt&quot; and later overwrite it with the second one. The &quot;numbered&quot; option can be used to avoid this issue.</p> </dd> 
<dt>$sftp-&gt;mput($local, $remotedir, %opts)</dt> 
 
<dt>$sftp-&gt;mput(\@local, $remotedir, %opts)</dt> 
<dd>similar to &quot;mget&quot; but works in the opposite direction transferring files from the local side to the remote one.</dd> 
<dt>$sftp-&gt;join(@paths)</dt> 
<dd>returns the given path fragments joined in one path (currently the remote file system is expected to be UNIX like).</dd> 
<dt>$sftp-&gt;open($path, $flags [, $attrs ])</dt> 
<dd>Sends the &quot;SSH_FXP_OPEN&quot; command to open a remote file $path, and returns an open handle on success. On failure returns &quot;undef&quot;. <p>The returned value is a tied handle (see Tie::Handle) that can be used to access the remote file both with the methods available from this module and with perl built-ins. For instance:</p>  <pre>  # reading from the remote file
  my $fh1 = $sftp-&gt;open(&quot;/etc/passwd&quot;)
    or die $sftp-&gt;error;
  while (&lt;$fh1&gt;) { ... }
  # writing to the remote file
  use Net::SFTP::Foreign::Constants qw(:flags);
  my $fh2 = $sftp-&gt;open(&quot;/foo/bar&quot;, SSH2_FXF_WRITE|SSH2_FXF_CREAT)
    or die $sftp-&gt;error;
  print $fh2 &quot;printing on the remote file\n&quot;;
  $sftp-&gt;write($fh2, &quot;writing more&quot;);
    </pre> <p>The $flags bitmap determines how to open the remote file as defined in the SFTP protocol draft (the following constants can be imported from Net::SFTP::Foreign::Constants):</p> </dd>
</dl> <dl> 
<dt>SSH2_FXF_READ</dt> 
<dd>Open the file for reading. It is the default mode.</dd> 
<dt>SSH2_FXF_WRITE</dt> 
<dd>Open the file for writing. If both this and &quot;SSH2_FXF_READ&quot; are specified, the file is opened for both reading and writing.</dd> 
<dt>SSH2_FXF_APPEND</dt> 
<dd>Force all writes to append data at the end of the file. <p>As OpenSSH SFTP server implementation ignores this flag, the module emulates it (I will appreciate receiving feedback about the inter-operation of this module with other server implementations when this flag is used).</p> </dd> 
<dt>SSH2_FXF_CREAT</dt> 
<dd>If this flag is specified, then a new file will be created if one does not already exist.</dd> 
<dt>SSH2_FXF_TRUNC</dt> 
<dd>Forces an existing file with the same name to be truncated to zero length when creating a file. &quot;SSH2_FXF_CREAT&quot; must also be specified if this flag is used.</dd> 
<dt>SSH2_FXF_EXCL</dt> 
<dd>Causes the request to fail if the named file already exists. &quot;SSH2_FXF_CREAT&quot; must also be specified if this flag is used.</dd>
</dl> <p>When creating a new remote file, $attrs allows one to set its initial attributes. $attrs has to be an object of class Net::SFTP::Foreign::Attributes.</p> <dl> 
<dt>$sftp-&gt;close($handle)</dt> 
<dd>Closes the remote file handle $handle. <p>Files are automatically closed on the handle &quot;DESTROY&quot; method when not done explicitly.</p> <p>Returns true on success and undef on failure.</p> </dd> 
<dt>$sftp-&gt;read($handle, $length)</dt> 
<dd>reads $length bytes from an open file handle $handle. On success returns the data read from the remote file and undef on failure (including EOF).</dd> 
<dt>$sftp-&gt;write($handle, $data)</dt> 
<dd>writes $data to the remote file $handle. Returns the number of bytes written or undef on failure. <p>Note that unless the file has been open in &quot;autoflush&quot; mode, data will be cached until the buffer fills, the file is closed or &quot;flush&quot; is explicitly called. That could also mask write errors that would become unnoticed until later when the write operation is actually performed.</p> </dd> 
<dt>$sftp-&gt;readline($handle)</dt> 
 
<dt>$sftp-&gt;readline($handle, $sep)</dt> 
<dd>in scalar context reads and returns the next line from the remote file. In list context, it returns all the lines from the current position to the end of the file. <p>By default &quot;\n&quot; is used as the separator between lines, but a different one can be used passing it as the second method argument. If the empty string is used, it returns all the data from the current position to the end of the file as one line.</p> </dd> 
<dt>$sftp-&gt;getc($handle)</dt> 
<dd>returns the next character from the file.</dd> 
<dt>$sftp-&gt;seek($handle, $pos, $whence)</dt> 
<dd>sets the current position for the remote file handle $handle. If $whence is 0, the position is set relative to the beginning of the file; if $whence is 1, position is relative to current position and if $&lt;$whence&gt; is 2, position is relative to the end of the file. <p>returns a trues value on success, undef on failure.</p> </dd> 
<dt>$sftp-&gt;tell($fh)</dt> 
<dd>returns the current position for the remote file handle $handle.</dd> 
<dt>$sftp-&gt;eof($fh)</dt> 
<dd>reports whether the remote file handler points at the end of the file.</dd> 
<dt>$sftp-&gt;flush($fh)</dt> 
<dd>writes to the remote file any pending data and discards the read cache. <p>Note that this operation just sends data cached locally to the remote server. You may like to call &quot;fsync&quot; (when supported) afterwards to ensure that data is actually flushed to disc.</p> </dd> 
<dt>$sftp-&gt;fsync($fh)</dt> 
<dd>On servers supporting the &quot;fsync@openssh.com&quot; extension, this method calls <b>fysnc</b>(2) on the remote side, which usually flushes buffered changes to disk.</dd> 
<dt>$sftp-&gt;sftpread($handle, $offset, $length)</dt> 
<dd>low level method that sends a SSH2_FXP_READ request to read from an open file handle $handle, $length bytes starting at $offset. <p>Returns the data read on success and undef on failure.</p> <p>Some servers (for instance OpenSSH SFTP server) limit the size of the read requests and so the length of data returned can be smaller than requested.</p> </dd> 
<dt>$sftp-&gt;sftpwrite($handle, $offset, $data)</dt> 
<dd>low level method that sends a &quot;SSH_FXP_WRITE&quot; request to write to an open file handle $handle, starting at $offset, and where the data to be written is in $data. <p>Returns true on success and undef on failure.</p> </dd> 
<dt>$sftp-&gt;opendir($path)</dt> 
<dd>Sends a &quot;SSH_FXP_OPENDIR&quot; command to open the remote directory $path, and returns an open handle on success (unfortunately, current versions of perl does not support directory operations via tied handles, so it is not possible to use the returned handle as a native one). <p>On failure returns &quot;undef&quot;.</p> </dd> 
<dt>$sftp-&gt;closedir($handle)</dt> 
<dd>closes the remote directory handle $handle. <p>Directory handles are closed from their &quot;DESTROY&quot; method when not done explicitly.</p> <p>Return true on success, undef on failure.</p> </dd> 
<dt>$sftp-&gt;readdir($handle)</dt> 
<dd>returns the next entry from the remote directory $handle (or all the remaining entries when called in list context). <p>The return values are a hash with three keys: &quot;filename&quot;, &quot;longname&quot; and &quot;a&quot;. The &quot;a&quot; value contains a Net::SFTP::Foreign::Attributes object describing the entry.</p> <p>Returns undef on error or when no more entries exist on the directory.</p> </dd> 
<dt>$sftp-&gt;stat($path_or_fh)</dt> 
<dd>performs a &quot;stat&quot; on the remote file and returns a Net::SFTP::Foreign::Attributes object with the result values. Both paths and open remote file handles can be passed to this method. <p>Returns undef on failure.</p> </dd> 
<dt>$sftp-&gt;fstat($handle)</dt> 
<dd>this method is deprecated.</dd> 
<dt>$sftp-&gt;lstat($path)</dt> 
<dd>this method is similar to &quot;stat&quot; method but stats a symbolic link instead of the file the symbolic links points to.</dd> 
<dt>$sftp-&gt;setstat($path_or_fh, $attrs)</dt> 
<dd>sets file attributes on the remote file. Accepts both paths and open remote file handles. <p>Returns true on success and undef on failure.</p> </dd> 
<dt>$sftp-&gt;fsetstat($handle, $attrs)</dt> 
<dd>this method is deprecated.</dd> 
<dt>$sftp-&gt;truncate($path_or_fh, $size)</dt> 
 
<dt>$sftp-&gt;chown($path_or_fh, $uid, $gid)</dt> 
 
<dt>$sftp-&gt;chmod($path_or_fh, $perm)</dt> 
 
<dt>$sftp-&gt;utime($path_or_fh, $atime, $mtime)</dt> 
<dd>Shortcuts around &quot;setstat&quot; method.</dd> 
<dt>$sftp-&gt;remove($path)</dt> 
<dd>Sends a &quot;SSH_FXP_REMOVE&quot; command to remove the remote file $path. Returns a true value on success and undef on failure.</dd> 
<dt>$sftp-&gt;mkdir($path, $attrs)</dt> 
<dd>Sends a &quot;SSH_FXP_MKDIR&quot; command to create a remote directory $path whose attributes are initialized to $attrs (a Net::SFTP::Foreign::Attributes object). <p>Returns a true value on success and undef on failure.</p> <p>The $attrs argument is optional.</p> </dd> 
<dt>$sftp-&gt;mkpath($path, $attrs, $parent)</dt> 
<dd>This method is similar to &quot;mkdir&quot; but also creates any non-existent parent directories recursively. <p>When the optional argument $parent has a true value, just the parent directory of the given path (and its ancestors as required) is created.</p> <p>For instance:</p>  <pre>  $sftp-&gt;mkpath(&quot;/tmp/work&quot;, undef, 1);
  my $fh = $sftp-&gt;open(&quot;/tmp/work/data.txt&quot;,
                       SSH2_FXF_WRITE|SSH2_FXF_CREAT);
    </pre> </dd> 
<dt>$sftp-&gt;rmdir($path)</dt> 
<dd>Sends a &quot;SSH_FXP_RMDIR&quot; command to remove a remote directory $path. Returns a true value on success and undef on failure.</dd> 
<dt>$sftp-&gt;realpath($path)</dt> 
<dd>Sends a &quot;SSH_FXP_REALPATH&quot; command to canonicalise $path to an absolute path. This can be useful for turning paths containing '..' into absolute paths. <p>Returns the absolute path on success, &quot;undef&quot; on failure.</p> <p>When the given path points to an nonexistent location, what one gets back is server dependent. Some servers return a failure message and others a canonical version of the path.</p> </dd> 
<dt>$sftp-&gt;rename($old, $new, %opts)</dt> 
<dd>Sends a &quot;SSH_FXP_RENAME&quot; command to rename $old to $new. Returns a true value on success and undef on failure. <p>Accepted options are:</p> </dd>
</dl> <dl> 
<dt>overwrite =&gt; $bool</dt> 
<dd>By default, the rename operation fails when a file $new already exists. When this options is set, any previous existent file is deleted first (the &quot;atomic_rename&quot; operation will be used if available). <p>Note than under some conditions the target file could be deleted and afterwards the rename operation fail.</p> </dd>
</dl> 
<dl> 
<dt>$sftp-&gt;atomic_rename($old, $new)</dt> 
<dd>Renames a file using the &quot;posix-rename@openssh.com&quot; extension when available. <p>Unlike the &quot;rename&quot; method, it overwrites any previous $new file.</p> </dd> 
<dt>$sftp-&gt;readlink($path)</dt> 
<dd>Sends a &quot;SSH_FXP_READLINK&quot; command to read the path where the symbolic link is pointing. <p>Returns the target path on success and undef on failure.</p> </dd> 
<dt>$sftp-&gt;symlink($sl, $target)</dt> 
<dd>Sends a &quot;SSH_FXP_SYMLINK&quot; command to create a new symbolic link $sl pointing to $target. <p>$target is stored as-is, without any path expansion taken place on it. Use &quot;realpath&quot; to normalize it:</p>  <pre>  $sftp-&gt;symlink(&quot;foo.lnk&quot; =&gt; $sftp-&gt;realpath(&quot;../bar&quot;))
    </pre> </dd> 
<dt>$sftp-&gt;hardlink($hl, $target)</dt> 
<dd>Creates a hardlink on the server. <p>This command requires support for the 'hardlink@openssh.com' extension on the server (available in OpenSSH from version 5.7).</p> </dd> 
<dt>$sftp-&gt;statvfs($path)</dt> 
 
<dt>$sftp-&gt;fstatvfs($fh)</dt> 
<dd>On servers supporting &quot;statvfs@openssh.com&quot; and &quot;fstatvfs@openssh.com&quot; extensions respectively, these methods return a hash reference with information about the file system where the file named $path or the open file $fh resides. <p>The hash entries are:</p>  <pre>  bsize   =&gt; file system block size
  frsize  =&gt; fundamental fs block size
  blocks  =&gt; number of blocks (unit f_frsize)
  bfree   =&gt; free blocks in file system
  bavail  =&gt; free blocks for non-root
  files   =&gt; total file inodes
  ffree   =&gt; free file inodes
  favail  =&gt; free file inodes for to non-root
  fsid    =&gt; file system id
  flag    =&gt; bit mask of f_flag values
  namemax =&gt; maximum filename length
    </pre> <p>The values of the f_flag bit mask are as follows:</p>  <pre>  SSH2_FXE_STATVFS_ST_RDONLY =&gt; read-only
  SSH2_FXE_STATVFS_ST_NOSUID =&gt; no setuid
    </pre> </dd> 
<dt>$sftp-&gt;test_d($path)</dt> 
<dd>Checks whether the given path corresponds to a directory.</dd> 
<dt>$sftp-&gt;test_e($path)</dt> 
<dd>Checks whether a file system object (file, directory, etc.) exists at the given path.</dd> 
<dt>$sftp-&gt;disconnect</dt> 
<dd>Closes the SSH connection to the remote host. From this point the object becomes mostly useless. <p>Usually, this method should not be called explicitly, but implicitly from the DESTROY method when the object goes out of scope.</p> <p>See also the documentation for the &quot;autodiscconnect&quot; constructor argument.</p> </dd> 
<dt>$sftp-&gt;autodisconnect($ad)</dt> 
<dd>Sets the &quot;autodisconnect&quot; behaviour. <p>See also the documentation for the &quot;autodiscconnect&quot; constructor argument. The values accepted here are the same as there.</p> </dd>
</dl> <h3>On the fly data conversion</h3>
<p>Some of the methods on this module allow one to perform on the fly data conversion via the &quot;conversion&quot; option that accepts the following values:</p>
<dl> 
<dt>conversion =&gt; 'dos2unix'</dt> 
<dd>Converts CR+LF line endings (as commonly used under MS-DOS) to LF (UNIX).</dd> 
<dt>conversion =&gt; 'unix2dos'</dt> 
<dd>Converts LF line endings (UNIX) to CR+LF (DOS).</dd> 
<dt>conversion =&gt; sub { CONVERT $_[0] }</dt> 
<dd>When a callback is given, it is invoked repeatedly as chunks of data become available. It has to change $_[0] in place in order to perform the conversion. <p>Also, the subroutine is called one last time with and empty data string to indicate that the transfer has finished, so that intermediate buffers can be flushed.</p> <p>Note that when writing conversion subroutines, special care has to be taken to handle sequences crossing chunk borders.</p> </dd>
</dl>
<p>The data conversion is always performed before any other callback subroutine is called.</p>
<p>See the Wikipedia entry on line endings &lt;http://en.wikipedia.org/wiki/Newline&gt; or the article Understanding Newlines by Xavier Noria (&lt;http://www.onlamp.com/pub/a/onlamp/2006/08/17/understanding-newlines.html&gt;) for details about the different conventions.</p> <h2>FAQ</h2>
<dl> 
<dt>Closing the connection:</dt> 
<dd><b>Q</b>: How do I close the connection to the remote server? <p><b>A</b>: let the $sftp object go out of scope or just undefine it:</p>  <pre>  undef $sftp;
    </pre> </dd> 
<dt>Using Net::SFTP::Foreign from a cron script:</dt> 
<dd><b>Q</b>: I wrote a script for performing sftp file transfers that works beautifully from the command line. However when I try to run the same script from cron it fails with a broken pipe error:  <pre>  open2: exec of ssh -l user some.location.com -s sftp
    failed at Net/SFTP/Foreign.pm line 67
    </pre> <p><b>A</b>: &quot;ssh&quot; is not on your cron PATH.</p> <p>The remedy is either to add the location of the &quot;ssh&quot; application to your cron PATH or to use the &quot;ssh_cmd&quot; option of the &quot;new&quot; method to hardcode the location of &quot;ssh&quot; inside your script, for instance:</p>  <pre>  my $ssh = Net::SFTP::Foreign-&gt;new($host,
                                    ssh_cmd =&gt; '/usr/local/ssh/bin/ssh');
    </pre> </dd> 
<dt>&quot;more&quot; constructor option expects an array reference:</dt> 
<dd><b>Q</b>: I'm trying to pass in the private key file using the -i option, but it keep saying it couldn't find the key. What I'm doing wrong? <p><b>A</b>: The &quot;more&quot; argument on the constructor expects a single option or a reference to an array of options. It will not split an string containing several options.</p> <p>Arguments to SSH options have to be also passed as different entries on the array:</p>  <pre>  my $sftp = Net::SFTP::Foreign-&gt;new($host,
                                      more =&gt; [qw(-i /home/foo/.ssh/id_dsa)]);
    </pre> <p>Note also that latest versions of Net::SFTP::Foreign support the &quot;key_path&quot; argument:</p>  <pre>  my $sftp = Net::SFTP::Foreign-&gt;new($host,
                                      key_path =&gt; '/home/foo/.ssh/id_dsa');
    </pre> </dd> 
<dt>Plink and password authentication</dt> 
<dd><b>Q</b>: Why password authentication is not supported for the plink SSH client? <p><b>A</b>: A bug in plink breaks it.</p> <p>Newer versions of Net::SFTP::Foreign pass the password to &quot;plink&quot; using its &quot;-pw&quot; option. As this feature is not completely secure a warning is generated.</p> <p>It can be silenced (though, don't do it without understanding why it is there, please!) as follows:</p>  <pre>  no warnings 'Net::SFTP::Foreign';
  my $sftp = Net::SFTP::Foreign-&gt;new('foo@bar',
                                     ssh_cmd =&gt; 'plink',
                                     password =&gt; $password);
  $sftp-&gt;die_on_error;
    </pre> </dd> 
<dt>Plink</dt> 
<dd><b>Q</b>: What is &quot;plink&quot;? <p><b>A</b>: Plink is a command line tool distributed with the PuTTY &lt;http://the.earth.li/~sgtatham/putty/&gt; SSH client. Very popular between MS Windows users, it is also available for Linux and other UNIX now.</p> </dd> 
<dt>Put method fails</dt> 
<dd><b>Q</b>: put fails with the following error:  <pre>  Couldn't setstat remote file: The requested operation cannot be
  performed because there is a file transfer in progress.
    </pre> <p><b>A</b>: Try passing the &quot;late_set_perm&quot; option to the put method:</p>  <pre>  $sftp-&gt;put($local, $remote, late_set_perm =&gt; 1)
     or die &quot;unable to transfer file: &quot; . $sftp-&gt;error;
    </pre> <p>Some servers do not support the &quot;fsetstat&quot; operation on open file handles. Setting this flag allows one to delay that operation until the file has been completely transferred and the remote file handle closed.</p> <p>Also, send me a bug report containing a dump of your $sftp object so I can add code for your particular server software to activate the work-around automatically.</p> </dd> 
<dt>Put method fails even with late_set_perm set</dt> 
<dd><b>Q</b>: I added &quot;late_set_perm =&gt; 1&quot; to the put call, but we are still receiving the error &quot;Couldn't setstat remote file (setstat)&quot;. <p><b>A</b>: Some servers forbid the SFTP &quot;setstat&quot; operation used by the &quot;put&quot; method for replicating the file permissions and time-stamps on the remote side.</p> <p>As a work around you can just disable the feature:</p>  <pre>  $sftp-&gt;put($local_file, $remote_file,
             copy_perm =&gt; 0, copy_time =&gt; 0);
    </pre> </dd> 
<dt>Disable password authentication completely</dt> 
<dd><b>Q</b>: When we try to open a session and the key either doesn't exist or is invalid, the child SSH hangs waiting for a password to be entered. Is there a way to make this fail back to the Perl program to be handled? <p><b>A</b>: Disable anything but public key SSH authentication calling the new method as follows:</p>  <pre>  $sftp = Net::SFTP::Foreign-&gt;new($host,
                more =&gt; [qw(-o PreferredAuthentications=publickey)])
    </pre> <p>See <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a></b>(5) for the details.</p> </dd> 
<dt>Understanding &quot;$attr-&gt;perm&quot; bits</dt> 
<dd><b>Q</b>: How can I know if a directory entry is a (directory|link|file|...)? <p><b>A</b>: Use the &quot;S_IS*&quot; functions from Fcntl. For instance:</p>  <pre>  use Fcntl qw(S_ISDIR);
  my $ls = $sftp-&gt;ls or die $sftp-&gt;error;
  for my $entry (@$ls) {
    if (S_ISDIR($entry-&gt;{a}-&gt;perm)) {
      print &quot;$entry-&gt;{filename} is a directory\n&quot;;
    }
  }
    </pre> </dd> 
<dt>Host key checking</dt> 
<dd><b>Q</b>: Connecting to a remote server with password authentication fails with the following error:  <pre>  The authenticity of the target host can not be established,
  connect from the command line first
    </pre> <p><b>A</b>: That probably means that the public key from the remote server is not stored in the &quot;~/.ssh/known_hosts&quot; file. Run an SSH Connection from the command line as the same user as the script and answer &quot;yes&quot; when asked to confirm the key supplied.</p> <p>Example:</p>  <pre>  $ ssh pluto /bin/true
  The authenticity of host 'pluto (172.25.1.4)' can't be established.
  RSA key fingerprint is 41:b1:a7:86:d2:a9:7b:b0:7f:a1:00:b7:26:51:76:52.
  Are you sure you want to continue connecting (yes/no)? yes
    </pre> <p>Your SSH client may also support some flag to disable this check, but doing it can ruin the security of the SSH protocol so I advise against its usage.</p> <p>Example:</p>  <pre>  # Warning: don't do that unless you fully understand
  # its security implications!!!
  $sftp = Net::SFTP::Foreign-&gt;new($host,
                                  more =&gt; [-o =&gt; 'StrictHostKeyChecking no'],
                                  ...);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>These are the currently known bugs:</p>
<dl> 
<dt>- Doesn't work on VMS:</dt> 
<dd>The problem is related to IPC::Open3 not working on VMS. Patches are welcome!</dd> 
<dt>- Dirty cleanup:</dt> 
<dd>On some operating systems, closing the pipes used to communicate with the slave SSH process does not terminate it and a work around has to be applied. If you find that your scripts hung when the $sftp object gets out of scope, try setting $Net::SFTP::Foreign::dirty_cleanup to a true value and also send me a report including the value of $^O on your machine and the OpenSSH version. <p>From version 0.90_18 upwards, a dirty cleanup is performed anyway when the SSH process does not terminate by itself in 8 seconds or less.</p> </dd> 
<dt>- Reversed symlink arguments:</dt> 
<dd>This package uses the non-conforming OpenSSH argument order for the SSH_FXP_SYMLINK command that seems to be the de facto standard. When interacting with SFTP servers that follow the SFTP specification, the &quot;symlink&quot; method will interpret its arguments in reverse order.</dd> 
<dt>- IPC::Open3 bugs on Windows</dt> 
<dd>On Windows the IPC::Open3 module is used to spawn the slave SSH process. That module has several nasty bugs (related to STDIN, STDOUT and STDERR being closed or not being assigned to file descriptors 0, 1 and 2 respectively) that will cause the connection to fail. <p>Specifically this is known to happen under mod_perl/mod_perl2.</p> </dd> 
<dt>- Password authentication on HP-UX</dt> 
<dd>For some unknown reason, it seems that when using the module on HP-UX, number signs (&quot;#&quot;) in password need to be escaped (&quot;\#&quot;). For instance:  <pre>  my $password = &quot;foo#2014&quot;;
  $password =~ s/#/\\#/g if $running_in_hp_ux;
  my $ssh = Net::OpenSSH-&gt;new($host, user =&gt; $user,
                              password =&gt; $password);
    </pre> <p>I don't have access to an HP-UX machine, and so far nobody using it has been able to explain this behaviour. Patches welcome!</p> </dd> 
<dt>- Taint mode and data coming through SFTP</dt> 
<dd>When the module finds it is being used from a script started in taint mode, on every method call it checks all the arguments passed and dies if any of them is tainted. Also, any data coming through the SFTP connection is marked as tainted. <p>That generates an internal conflict for those methods that under the hood query the remote server multiple times, using data from responses to previous queries (tainted) to build new ones (die!).</p> <p>I don't think a generic solution could be applied to this issue while honoring the taint-mode spirit (and erring on the safe side), so my plan is to fix that in a case by case manner.</p> <p>So, please report any issue you find with taint mode!</p> </dd>
</dl>
<p>Also, the following features should be considered experimental:</p>
<p>- support for Tectia server</p>
<p>- numbered feature</p>
<p>- autodie mode</p>
<p>- best_effort feature</p> <h2>SUPPORT</h2>
<p>To report bugs, send me and email or use the CPAN bug tracking system at &lt;http://rt.cpan.org&gt;.</p> <h3>Commercial support</h3>
<p>Commercial support, professional services and custom software development around this module are available through my current company. Drop me an email with a rough description of your requirements and we will get back to you ASAP.</p> <h3>My wishlist</h3>
<p>If you like this module and you're feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p>
<p>Also consider contributing to the OpenSSH project this module builds upon: &lt;http://www.openssh.org/donations.html&gt;.</p> <h2>SEE ALSO</h2>
<p>Information about the constants used on this module is available from Net::SFTP::Foreign::Constants. Information about attribute objects is available from Net::SFTP::Foreign::Attributes.</p>
<p>General information about SSH and the OpenSSH implementation is available from the OpenSSH web site at &lt;http://www.openssh.org/&gt; and from the <b><a href="/docs/linux/man/1-sftp/">sftp</a></b>(1) and <b><a href="/docs/linux/man/8-sftp-server/">sftp-server</a></b>(8) manual pages.</p>
<p>Net::SFTP::Foreign integrates nicely with my other module Net::OpenSSH.</p>
<p>Net::SFTP::Foreign::Backend::Net_SSH2 allows one to run Net::SFTP::Foreign on top of Net::SSH2 (nowadays, this combination is probably the best option under Windows).</p>
<p>Modules offering similar functionality available from CPAN are Net::SFTP and Net::SSH2.</p>
<p>Test::SFTP allows one to run tests against a remote SFTP server.</p>
<p>autodie.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2021 Salvador Fandiño (sfandino@yahoo.com).</p>
<p>Copyright (c) 2001 Benjamin Trott, Copyright (c) 2003 David Rolsky.</p>
<p>_glob_to_regex method based on code (c) 2002 Richard Clamp.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
