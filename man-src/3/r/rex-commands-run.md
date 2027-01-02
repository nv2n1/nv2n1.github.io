---
title: "Rex::Commands::Run(3)"
name: "rex-commands-run"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-run/"
description: "Rex::Commands::Run – Execute a remote command"
---

<p>Rex::Commands::Run – Execute a remote command</p> <h2>DESCRIPTION</h2>
<p>With this module you can run a command.</p> <h2>SYNOPSIS</h2>
<pre><code> my $output = run 'ls -l';
 sudo 'id';</code></pre><h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Please note that Rex may set the &quot;PATH&quot; environment variable when executing commands on the user's behalf to a different value compared to executing the same commands manually. The following are available to control the related behavior:</p>
<dl> 
<dt>path command</dt> 
 
<dt>set_path configuration option</dt> 
 
<dt>no_path_cleanup feature flag</dt> 
 
<dt>source_profile feature flag</dt> 
 
<dt>source_global_profile feature flag</dt> 

</dl> <h2>EXPORTED FUNCTIONS</h2> <h3>run($command [, $callback], %options)</h3>
<p>This function will execute the given $command and returns the output. In scalar context it returns the raw output as is, and in list context it returns the list of output lines. The exit value of the command is stored in the $? variable.</p>

<pre> run 'uptime';
 my $output       = run 'uptime';
 my @output_lines = run 'uptime';
</pre>
<p>Please note when the &quot;tty&quot; feature flag is enabled the combined output containing both &quot;STDOUT&quot; and &quot;STDERR&quot; is returned via &quot;STDOUT&quot;. When using the &quot;no_tty&quot; feature flag, or the 1.0 feature bundle (or newer), then run() returns only the &quot;STDOUT&quot; output of the command.</p>
<p>To access separate &quot;STDOUT&quot; and &quot;STDERR&quot; output, use a callback subroutine, for example:</p>

<pre> run 'uptime', sub {
   my ( $stdout, $stderr ) = @_;
   my $server = Rex::get_current_connection()-&gt;{server};
   say &quot;[$server] $stdout\n&quot;;
 };
</pre>
<p>It also takes further options in a form of a hash. Supported options are:</p>
<dl> 
<dt>cwd =&gt; $path</dt> 
<dd>Sets the working directory of the executed command to $path.</dd> 
<dt>only_if =&gt; $condition_command</dt> 
<dd>Executes the command only if $condition_command returns success.</dd> 
<dt>unless =&gt; $condition_command</dt> 
<dd>Executes the command if $condition_command returns failure.</dd> 
<dt>only_notified =&gt; TRUE</dt> 
<dd>Queues the command to be executed later upon notification.</dd> 
<dt>env =&gt; { var1 =&gt; $value1, ..., varN =&gt; $valueN }</dt> 
<dd>Sets environment variables for the given command.</dd> 
<dt>timeout =&gt; value</dt> 
<dd>Sets the timeout for the command to be run.</dd> 
<dt>auto_die =&gt; TRUE</dt> 
<dd>Die if the command returns with an exit code indicating failure. It can be set globally via the exec_autodie feature flag.</dd> 
<dt>command =&gt; $command_to_run</dt> 
<dd>If present, Rex will execute $command_to_run, and treat the first argument as an identifier for the given run() block (e.g. to be triggered with notify).</dd> 
<dt>creates =&gt; $file_to_create</dt> 
<dd>Tries to create $file_to_create upon execution, and skips execution if the file already exists.</dd> 
<dt>continuous_read =&gt; $callback</dt> 
<dd>Calls $callback subroutine reference for each line of the command's output, passing the line as an argument.</dd> 
<dt>end_if_matched =&gt; qr{$pattern}</dt> 
<dd>End execution early as soon as $pattern is detected in the command's output.</dd>
</dl>
<p>Examples:</p>
<p>If you only want to run a command if another command succeeds or fails, use the &quot;only_if&quot; or &quot;unless&quot; options.</p>

<pre> run 'some-command',
   only_if =&gt; 'pgrep httpd'; # only run if httpd is running
 run 'some-other-command',
   unless =&gt; 'pgrep httpd'; # only run if httpd is _not_ running
</pre>
<p>If you want to set custom environment variables you can do it like this:</p>

<pre> run 'my_command',
   env =&gt; {
     env_var_1 =&gt; 'the value for 1',
     env_var_2 =&gt; 'the value for 2',
   };
</pre>
<p>If you want to end the command upon receiving a certain output:</p>

<pre> run 'my_command',
   end_if_matched =&gt; qr{$pattern};
</pre> <h3>run($command, $arguments, %options)</h3>
<p>This form will execute $command with the given $arguments pass as an array reference. All arguments will be quoted by Rex with &quot;Net::OpenSSH::ShellQuoter-&gt;quoter()&quot; according to the managed host's shell.</p>

<pre> run 'ls', [ '-l', '-t', '-r', '-a' ];
 run 'ls', [ '/tmp', '-l' ], auto_die =&gt; TRUE;
</pre> <h3>run($command_description, command =&gt; $command, %options)</h3>
<p>If you only want to run a command in certain cases, you can queue the command and notify it to trigger its execution.</p>

<pre> run 'extract-something',
   command       =&gt; 'tar -C /foo -xzf /tmp/foo.tgz',
   only_notified =&gt; TRUE;
 # some code ...
 notify 'run', 'extract-something'; # now the command gets executed
</pre> <h3>can_run($command)</h3>
<p>This function checks if a command is available in the path. It accepts a list of commands, and returns the full path to the first command found.</p>

<pre> task 'uptime', sub {
   if ( my $cmd = can_run( 'uptime', 'downtime' ) ) {
     say run $cmd;
   }
 };
</pre> <h3>sudo</h3>
<p>Run a single command, a code block, or all commands with &quot;sudo&quot;. You need perl to be available on the remote systems to use &quot;sudo&quot;.</p>
<p>Depending on your remote sudo configuration, you may need to define a sudo password with <i>sudo_password</i> first:</p>

<pre> sudo_password 'my_sudo_password'; # hardcoding
</pre>
<p>Or alternatively, since Rexfile is plain perl, you can read the password from terminal at the start:</p>

<pre> use Term::ReadKey;
 print 'I need sudo password: ';
 ReadMode('noecho');
 sudo_password ReadLine(0);
 ReadMode('restore');
</pre>
<p>Similarly, it is also possible to read it from a secret file, database, etc.</p>
<p>You can turn sudo on globally with:</p>

<pre> sudo TRUE; # run _everything_ with sudo
</pre>
<p>To run only a specific command with sudo, use :</p>

<pre> say sudo 'id';                # passing a remote command directly
 say sudo { command =&gt; 'id' }; # passing anonymous hashref
 say sudo { command =&gt; 'id', user =&gt; 'different' }; # run a single command with sudo as different user
</pre>
<p>To run multiple commands with &quot;sudo&quot;, either use an anonymous code reference directly:</p>

<pre> sudo sub {
     service 'nginx' =&gt; 'restart';
     say run 'id';
 };
</pre>
<p>or pass it via &quot;command&quot; (optionally along a different user):</p>

<pre> sudo {
     command =&gt; sub {
         say run 'id';
         say run 'pwd', cwd =&gt; '/home/different';
     },
     user =&gt; 'different',
 };
</pre>
<p><b>Note</b> that some users receive the error &quot;sudo: sorry, you must have a tty to run sudo&quot;. In this case you have to disable &quot;requiretty&quot; for this user. You can do this in your sudoers file with the following code:</p>

<pre>   Defaults:$username !requiretty
</pre>
