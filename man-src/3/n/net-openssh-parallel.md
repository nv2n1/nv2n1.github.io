---
title: "Net::OpenSSH::Parallel(3)"
name: "net-openssh-parallel"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-openssh-parallel/"
description: "Net::OpenSSH::Parallel – Run SSH jobs in parallel"
---

<p>Net::OpenSSH::Parallel – Run SSH jobs in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::OpenSSH::Parallel;
  my $pssh = Net::OpenSSH::Parallel-&gt;new();
  $pssh-&gt;add_host($_) for @hosts;
  $pssh-&gt;push('*', scp_put =&gt; '/local/file/path', '/remote/file/path');
  $pssh-&gt;push('*', command =&gt; 'gurummm',
              '/remote/file/path', '/tmp/output');
  $pssh-&gt;push($special_host, command =&gt; 'prumprum', '/tmp/output');
  $pssh-&gt;push('*', scp_get =&gt; '/tmp/output', 'logs/%HOST%/output');
  $pssh-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>Run this here, that there, etc.</p>
<p>&quot;Net::OpenSSH::Parallel&quot; is an scheduler that can run commands in parallel in a set of hosts through SSH. It tries to find a compromise between being simple to use, efficient and covering a good part of the problem space of parallel process execution via SSH.</p>
<p>Obviously, it is build on top of Net::OpenSSH!</p>
<p>Common usage of the module is as follows:</p>
<ul> <li>create a &quot;Net::OpenSSH::Parallel&quot; object</li> <li>register the hosts where you want to run commands with the &quot;add_host&quot; method</li> <li>queue the actions you want to run (commands, file copy operations, etc.) using the &quot;push&quot; method.</li> <li>call the &quot;run&quot; method and let the parallel scheduler take care of everything!</li>
</ul> <h3>Labeling hosts</h3>
<p>Every host is identified by an unique label that is given when the host is registered into the parallel scheduler. Usually, the host name is used also as the label, but this is not required by the module.</p>
<p>The rationale behind using labels is that a hostname does not necessarily identify unique &quot;remote processors&quot; (for instance, sometimes your logical &quot;remote processors&quot; may be user accounts distributed over a set of hosts: &quot;foo1@bar1&quot;, &quot;foo2@bar1&quot;, &quot;foo3@bar2&quot;, ...; a set of hosts that are accessible behind an unique IP, listening in different ports; etc.)</p> <h3>Selecting hosts</h3>
<p>Several of the methods of this module (well, currently, just &quot;push&quot;) accept a selector string to determine which of the registered hosts should be affected by the operation.</p>
<p>For instance, in...</p>

<pre>  $pssh-&gt;push('*', command =&gt; 'ls')
</pre>
<p>the first argument is the selector. The one used here, &quot;*&quot;, selects all the registered hosts.</p>
<p>Other possible selectors are:</p>

<pre>  'bar*'                # selects everything beginning by 'bar'
  'foo1,foo3,foo6'      # selects the hosts of the given names
  'bar*,foo1,foo3,foo6' # both
  '*doz*'               # everything containing 'doz'
</pre>
<p><i>Note: I am still considering how the selector mini-language should</i> <i>be, do not hesitate to send your suggestions!</i></p> <h3>Local resource usage</h3>
<p>When the number of hosts managed by the scheduler is too high, the local node can become overloaded.</p>
<p>Roughly, every SSH connection requires two local &quot;ssh&quot; processes (one to run the SSH connection and another one to launch the remote command) that results in around 5MB of RAM usage per host.</p>
<p>CPU usage varies greatly depending on the tasks carried out. The most expensive are short remote tasks (because of the local process creation and destruction overhead) and tasks that transfer big amounts of data through SSH (because of the encryption going on).</p>
<p>In practice, CPU usage does not matter too much (mostly because the OS would be able to manage it but also because there is not too many things we can do to reduce it) and usually it is RAM about what we should be more concerned.</p>
<p>The module accepts two parameters to limit resource usage:</p>
<ul> <li>&quot;workers&quot; <p>is the maximum number of remote commands that can be running concurrently.</p> </li> <li>&quot;connections&quot; <p>is the maximum number of SSH connections that can be active concurrently.</p> </li>
</ul>
<p>In practice, limiting the maximum number of connections indirectly limits RAM usage and limiting the the maximum number of workers indirectly limits CPU usage.</p>
<p>The module requires the maximum number of connections to be at least equal or bigger than the maximum number of workers, and it is recommended that &quot;maximum_connections &gt;= 2 * maximum_workers&quot; (otherwise the scheduler will not be able to reuse connections efficiently).</p>
<p>You will have to experiment to find out which combinations give the best results in your particular scenarios.</p>
<p>Also, for small sets of hosts you can just let these parameters unlimited.</p> <h3>Variable expansion</h3>
<p>This module activates Net::OpenSSH variable expansion by default. That way, it is possible to easily customize the actions executed on every host in base to some of its properties.</p>
<p>For instance:</p>

<pre>  $pssh-&gt;push('*', scp_get =&gt; &quot;/var/log/messages&quot;, &quot;messages.%HOST%&quot;);
</pre>
<p>copies the log files appending the name of the remote hosts to the local file names.</p>
<p>The variables &quot;HOST&quot;, &quot;USER&quot;, &quot;PORT&quot; and &quot;LABEL&quot; are predefined.</p> <h3>Error handling</h3>
<p>When something goes wrong (for instance, some host is unreachable, some connection dies, some command fails, etc.) the module can handle the error in several predefined ways as follows:</p>
<p><i>Error policies</i></p>
<p>To set the error handling police, &quot;new&quot;, &quot;add_host&quot; and &quot;push&quot; methods support and optional &quot;on_error&quot; argument that can take the following values (these constants are available from Net::OpenSSH::Parallel::Constants):</p>
<dl> 
<dt>OSSH_ON_ERROR_IGNORE</dt> 
<dd>Ignores the error and continues executing tasks in the host queue as it had never happened.</dd> 
<dt>OSSH_ON_ERROR_ABORT</dt> 
<dd>Aborts the processing on the corresponding host. The error will be propagated to other hosts joining it at any later point once the join is reached. <p>In other words, this police aborts the queued jobs for this host and any other that has a dependency on it.</p> </dd> 
<dt>OSSH_ON_ERROR_DONE</dt> 
<dd>Similar to &quot;OSSH_ON_ERROR_ABORT&quot; but will not propagate errors to other hosts via joins.</dd> 
<dt>OSSH_ON_ERROR_ABORT_ALL</dt> 
<dd>Causes all the host queues to be aborted as soon as possible (and that usually means after currently running actions end).</dd> 
<dt>OSSH_ON_ERROR_REPEAT</dt> 
<dd>The module will try to perform the current task again and again until it succeeds. This police can lead to an infinite loop and so its direct usage is discouraged (but see the following point about setting the policy dynamically).</dd>
</dl>
<p>The default policy is &quot;OSSH_ON_ERROR_ABORT&quot;.</p>
<p><i>Setting the policy dynamically</i></p>
<p>When a subroutine reference is used as the policy instead of the any of the constants previously described, the given subroutine will be called on error conditions as follows:</p>

<pre>  $on_error-&gt;($pssh, $label, $error, $task)
</pre>
<p>$pssh is a reference to the &quot;Net::OpenSSH::Parallel&quot; object, $label is the label associated to the host where the error happened. $error is the error type as defined in Net::OpenSSH::Parallel::Constants and $task is a reference to the task that was being carried out.</p>
<p>The return value of the subroutine must be one of the described constants and the corresponding policy will be applied.</p>
<p><i>Retrying connection errors</i></p>
<p>If the module fails when trying to establish a new SSH connection or when an existing connection dies unexpectedly, the option &quot;reconnections&quot; can be used to instruct the module to retry the connection until it succeeds or the given maximum is reached.</p>
<p>&quot;reconnections&quot; is accepted by both the &quot;new&quot; and &quot;add_host&quot; methods.</p>
<p>Example:</p>

<pre>  $pssh-&gt;add_host('foo', reconnections =&gt; 3);
</pre>
<p>Note that the reconnections maximum is not per host but per queued task.</p> <h3>API</h3>
<p>These are the available methods:</p>
<dl> 
<dt>$pssh = Net::OpenSSH::Parallel-&gt;new(%opts)</dt> 
<dd>creates a new object. <p>The accepted options are:</p> </dd>
</dl> <dl> 
<dt>workers =&gt; $maximum_workers</dt> 
<dd>sets the maximum number of operations that can be carried out in parallel (see &quot;Local resource usage&quot;).</dd> 
<dt>connections =&gt; $maximum_connections</dt> 
<dd>sets the maximum number of SSH connections that can be established simultaneously (see &quot;Local resource usage&quot;). <p>$maximum_connections must be equal or bigger than $maximum_workers</p> </dd> 
<dt>reconnections =&gt; $maximum_reconnections</dt> 
<dd>when connecting to some host fails, this argument tells the module the maximum number of additional connection attempts that it should perform before giving up. The default value is zero. <p>See also &quot;Retrying connection errors&quot;.</p> </dd> 
<dt>on_error =&gt; $policy</dt> 
<dd>Sets the error handling policy (see &quot;Error handling&quot;).</dd>
</dl> 
<dl> 
<dt>$pssh-&gt;add_host($label, %opts)</dt> 
 
<dt>$pssh-&gt;add_host($label, $host, %opts)</dt> 
<dd>registers a new host into the $pssh object. <p>$label is the name used to refer to the registered host afterwards.</p> <p>When the hostname argument is omitted, the label is used also as the hostname.</p> <p>The accepted options are:</p> </dd>
</dl> <dl> 
<dt>on_error =&gt; $policy</dt> 
<dd>Sets the error handling policy (see &quot;Error handling&quot;).</dd> 
<dt>reconnections =&gt; $maximum_reconnections</dt> 
<dd>See &quot;Retrying connection errors&quot;.</dd>
</dl> <p>Any additional option will be passed verbatim to the Net::OpenSSH constructor later. For instance:</p>

<pre>  $pssh-&gt;add_host($host, user =&gt; $user, password =&gt; $password);
</pre> <dl> 
<dt>$pssh-&gt;push($selector, $action, \%opts, @action_args)</dt> 
 
<dt>$pssh-&gt;push($selector, $action, @action_args)</dt> 
<dd>pushes a new action into the queues selected by $selector. <p>The supported actions are:</p> </dd>
</dl> <dl> 
<dt>command =&gt; @cmd</dt> 
<dd>queue the given shell command on the selected hosts. <p>Example:</p>  <pre>  $self-&gt;push('*', 'command'
              { stdout_fh =&gt; $find_fh, stderr_to_stdout =&gt; 1 },
              'find', '/my/dir');
    </pre> </dd> 
<dt>scp_get =&gt; @remote, $local</dt> 
 
<dt>scp_put =&gt; @local, $remote</dt> 
<dd>These methods queue a &quot;scp&quot; remote file copy operation in the selected hosts.</dd> 
<dt>rsync_get =&gt; @remote, $local</dt> 
 
<dt>rsync_put =&gt; @local, $remote</dt> 
<dd>These methods queue an rsync remote file copy operation in the selected hosts.</dd> 
<dt>sub =&gt; sub { ... }, @extra_args</dt> 
 
<dt>sub { ... }, @extra_args</dt> 
<dd>Queues a call to a perl subroutine that will be executed locally. <p>Note that subroutines are executed synchronously in the same process, so no other task will be scheduled while they are running.</p> <p>The sub is called as</p>  <pre>  $sub-&gt;($pssh, $label, @extra_args)
    </pre> <p>where $pssh is the current Net::OpenSSH::Parallel object.</p> </dd> 
<dt>parsub =&gt; sub { ... }, @extra_args</dt> 
<dd>Queues a call to a perl subroutine that will be executed locally on a forked process. <p>The sub is called as</p>  <pre>  $sub-&gt;($label, $ssh, @extra_args)
    </pre> <p>Where $ssh is an Net::OpenSSH object that can be used to interact with the remote machine.</p> <p>Note that the interface is different to that of the &quot;sub&quot; action.</p> <p>An example of usage:</p>  <pre>  sub sudo_install {
      my ($label, $ssh, @pkgs) = @_;
      my ($pty) = $ssh-&gt;open2pty('sudo', 'apt-get', 'install', @pkgs);
      my $expect = Expect-&gt;init($pty);
      $expect-&gt;raw_pty(1);
      $expect-&gt;expect($timeout, &quot;:&quot;);
      $expect-&gt;send(&quot;$passwd\n&quot;);
      $expect-&gt;expect($timeout, &quot;\n&quot;);
      $expect-&gt;raw_pty(0);
      while(&lt;$expect&gt;) { print };
      close $expect;
  }
  $pssh-&gt;push('*', parsub =&gt; \&amp;sudo_install, 'scummvm');
    </pre> <p>If the subroutine dies or calls &quot;_exit&quot; with a non zero return code, the error handling code will be triggered (see &quot;Error handling&quot;).</p> <p>The &quot;parsub&quot; action accepts the additional option &quot;no_ssh&quot; indicating that the $ssh object is not going to be used. For instance:</p>  <pre>  $pssh-&gt;push('*', parsub =&gt; { no_ssh =&gt; 1 },
              sub {
                    my $label = shift;
                    { exec &quot;gzip&quot;, &quot;/tmp/file-$label&quot; };
                    die &quot;exec failed: $!&quot;;
              });
    </pre> <p>That can make the script faster when the maximum number of simultaneous connections is limited. See &quot;Local resource usage&quot;.</p> </dd> 
<dt>join =&gt; $selector</dt> 
<dd>Joins allow to synchronize jobs between different servers. <p>For instance:</p>  <pre>  $ssh-&gt;push('server_B', scp_get =&gt; '/tmp/foo', 'foo');
  $ssh-&gt;push('server_A', join =&gt; 'server_B');
  $ssh-&gt;push('server_A', scp_put =&gt; 'foo', '/tmp/foo');
    </pre> <p>The join makes server_A to wait for the &quot;scp_get&quot; operation queued in server_B to finish before proceeding with the &quot;scp_put&quot;.</p> <p>In general the join will make the selected servers wait for any task queued on the servers matched by $selector to finish before proceeding with the next queued tasks.</p> <p>One common usage is to synchronize all servers at some point:</p>  <pre>  $ssh-&gt;push('*', join =&gt; '*');
    </pre> <p>By default, errors are propagated at joins. For instance, in the example above, if the &quot;scp_get&quot; operation queued on server_B failed, it would abort any further operation queued on server_B and any further operation queued after the join in server_A. See also &quot;Error handling&quot;.</p> </dd> 
<dt>here =&gt; $tag</dt> 
<dd>Push a tag in the stack that can be used as a target for goto operations.</dd> 
<dt>goto =&gt; $target</dt> 
<dd>Jumps forward until the given &quot;here&quot; tag is reached. <p>Joins to other hosts queues will be ignored, and joins from other queues to this one will be successfully fulfilled. For instance:</p>  <pre>  $pssh-&gt;add_host(A =&gt; ...);
  $pssh-&gt;add_host(B =&gt; ...);
  $pssh-&gt;push('*', cmd  =&gt; 'echo &quot;hello from %HOST&quot;');
  $pssh-&gt;push('A', goto =&gt; 'there');
  $pssh-&gt;push('A', join =&gt; 'B');                     # ignored by A on goto
  $pssh-&gt;push('B', join =&gt; 'A');                     # fulfilled by A on goto
  $pssh-&gt;push('*', cmd  =&gt; 'echo &quot;hello from %HOST% again&quot;');
  $pssh-&gt;push('*', here =&gt; 'there');
  $pssh-&gt;push('*', cmd  =&gt; 'echo &quot;bye bye from %HOST%&quot;);
    </pre> <p>Note that it is not possible to jump backwards.</p> <p>There is an special target &quot;END&quot; that can be used to jump to the end of the queue.</p> </dd> 
<dt>stop</dt> 
<dd>Discards any additional operations queued. Any pending joins will be successfully fulfilled. <p>It is equivalent to</p>  <pre>  $pssh-&gt;push('*', goto =&gt; 'END');
    </pre> </dd> 
<dt>connect</dt> 
<dd>Just ensures that connecting to the remote machine is possible without doing any other action.</dd>
</dl> <p>When given, %opts can contain the following options:</p>
<dl> 
<dt>on_error =&gt; $fail_mode</dt> 
 
<dt>on_error =&gt; sub { ... }</dt> 
<dd>See &quot;Error handling&quot;.</dd> 
<dt>or_goto =&gt; $tag</dt> 
<dd>Supported for &quot;command&quot;, &quot;scp_get&quot;, &quot;scp_put&quot;, &quot;rsync_get&quot; and &quot;rsync_put&quot;, when the command, &quot;scp&quot; or &quot;rsync&quot; operation fails a &quot;goto&quot; to the given target is performed. <p>For instance:</p>  <pre>  $pssh-&gt;all(command =&gt; { or_goto =&gt; 'no_file' },
                        &quot;test -f /etc/foo&quot;);
  $pssh-&gt;all(scp_get =&gt; &quot;/etc/foo&quot;, &quot;/tmp/foo-%LABEL%&quot;);
  $pssh-&gt;all(here    =&gt; &quot;no_file&quot;);
    </pre> <p>Failures related to SSH errors do not trigger the goto but the error handling code.</p> </dd> 
<dt>timeout =&gt; $seconds</dt> 
<dd>not implemented yet!</dd> 
<dt>on_done =&gt; sub { ... }</dt> 
<dd>not implemented yet!</dd>
</dl> <p>Any other option will be passed to the corresponding Net::OpenSSH method (spawn, scp_put, etc.).</p> <dl> 
<dt>$pssh-&gt;all($action =&gt; @args)</dt> 
 
<dt>$pssh-&gt;all($action =&gt; \%opts, @args)</dt> 
<dd>Shortcut for...  <pre>  $pssh-&gt;push('*', $action, \%opts, @args);
    </pre> </dd> 
<dt>$pssh-&gt;run</dt> 
<dd>Runs the queued operations. <p>It returns a true value on success and false otherwise.</p> </dd> 
<dt>$pssh-&gt;get_error($label)</dt> 
<dd>Returns the last error associated to the host of the given label.</dd> 
<dt>$pssh-&gt;get_errors</dt> 
<dd>In list context returns a list of pairs &quot;$label =&gt; $error&quot; for the failed queues. <p>In scalar context returns the number of failed queues.</p> </dd>
</dl> <h2>FAQ - Frequently Asked Questions</h2>
<dl> 
<dt>Running remote commands with sudo</dt> 
<dd><b>Q</b>: I need to run the remote commands with sudo that asks for a password. How can I do it? <p><b>A</b>: First read the answer given to a similar question on Net::OpenSSH FAQ.</p> <p>The problem is that Net::OpenSSH::Parallel methods do not support the &lt;stdin_data&gt; option, so you will have to use an external file.</p>  <pre>  $pssh-&gt;push('*', cmd =&gt; { stdin_file =&gt; $passwd_file },
                   'sudo', '-Skp', '', '--', @cmd);
    </pre> <p>One trick you can use if you only have one password is to use the &quot;DATA&quot; file handle:</p>  <pre>  $pssh-&gt;push('*', cmd =&gt; { stdin_fh =&gt; \*DATA},
              'sudo', '-Skp', '', '--', @cmd);
  ...
  # and at the end of your script
  __DATA__
  this-is-my-remote-password-for-sudo
    </pre> <p>Or you can also use the &quot;parsub&quot; action:</p>  <pre>  my %sudo_passwords = (host1 =&gt; &quot;foo&quot;, ...);
  sub sudo {
    my ($label, $ssh, @cmd) = @_;
    $ssh-&gt;system({stdin_data =&gt; &quot;$sudo_passwords{$label}\n&quot;},
                 'sudo', '-Skp', '', '--', @cmd);
  }
  $pssh-&gt;push('*', parsub =&gt; \&amp;sudo, @cmd);
    </pre> </dd>
</dl> <h2>TODO</h2>
<ul> <li>run N processes per host concurrently <p>allow running more than one process per remote server concurrently</p> </li> <li>delay before reconnect <p>when connecting fails, do not try to reconnect immediately but after some predefined period</p> </li> <li>rationalize debugging <p>currently it is a mess</p> </li> <li>add logging support <p>log the operations performed in a given file</p> </li> <li>stdio redirection <p>add support for better handling of the Net::OpenSSH stdio redirection facilities</p> </li> <li>configurable valid return codes <p>Non zero exit code is not always an error.</p> </li>
</ul> <h2>BUGS AND SUPPORT</h2>
<p>This module should be considered beta quality, everything seems to work but it may yet contain critical bugs.</p>
<p>If you find any, report it via &lt;http://rt.cpan.org&gt; or by email (to sfandino@yahoo.com), please.</p>
<p>Feedback and comments are also welcome!</p>
<p>The 'sub' and 'parsub' features should be considered experimental and its API or behavior could be changed in future versions of the module.</p> <h3>Reporting bugs</h3>
<p>In order to report a bug, write a minimal program that triggers it and place the following line at the beginning:</p>

<pre>  $Net::OpenSSH::Parallel::debug = -1;
</pre>
<p>Then, send me (via RT or email) the debugging output you get when you run it. Include also the source code of the script, a description of what is going wrong and the details of your OS and the versions of Perl, &quot;Net::OpenSSH&quot; and &quot;Net::OpenSSH::Parallel&quot; you are using.</p> <h3>Development version</h3>
<p>The source code for this module is hosted at GitHub: &lt;http://github.com/salva/p5-Net-OpenSSH-Parallel&gt;.</p> <h3>Commercial support</h3>
<p>Commercial support, professional services and custom software development around this module are available through my current company. Drop me an email with a rough description of your requirements and we will get back to you ASAP.</p> <h3>My wishlist</h3>
<p>If you like this module and you are feeling generous, take a look at my Amazon Wish List: &lt;http://amzn.com/w/1WU1P6IR5QZ42&gt;</p>
<p>Also consider contributing to the OpenSSH project this module builds upon: &lt;http://www.openssh.org/donations.html&gt;.</p> <h2>SEE ALSO</h2>
<p>Net::OpenSSH is used to manage the SSH connections to the remote hosts.</p>
<p>SSH::Batch has a similar focus as this module. In my opinion it is simpler to use but rather more limited.</p>
<p>GRID::Machine allows to run perl code distributed in a cluster via SSH.</p>
<p>If your application requires orchestrating work-flows more complex than those supported by Net::OpenSSH::Parallel, you should probably consider some POE or AnyEvent based solution (check POE::Component::OpenSSH).</p>
<p>App::MrShell is another module allowing to run the same command in several host in parallel.</p>
<p>Some people find easier to use Net::OpenSSH combined with Parallel::ForkManager, threads or Coro.</p>
<p>Net::SSH::Mechanize is another framework written on top of AnyEvent that allows to run remote commands through SSH in parallel.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2009-2012, 2015 by Salvador Fandiño (sfandino@yahoo.com).</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
