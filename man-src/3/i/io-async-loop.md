---
title: "IO::Async::Loop(3)"
name: "io-async-loop"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-loop/"
description: "\"IO::Async::Loop\" – core loop of the \"IO::Async\" framework"
---

<p>&quot;IO::Async::Loop&quot; – core loop of the &quot;IO::Async&quot; framework</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Stream;
   use IO::Async::Timer::Countdown;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   $loop-&gt;add( IO::Async::Timer::Countdown-&gt;new(
      delay =&gt; 10,
      on_expire =&gt; sub { print "10 seconds have passed\n" },
   )-&gt;start );
   $loop-&gt;add( IO::Async::Stream-&gt;new_for_stdin(
      on_read =&gt; sub {
         my ( $self, $buffref, $eof ) = @_;
         while( $$buffref =~ s/^(.*)\n// ) {
            print "You typed a line $1\n";
         }
         return 0;
      },
   ) );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an abstract class which implements the core loop of the IO::Async framework. Its primary purpose is to store a set of IO::Async::Notifier objects or subclasses of them. It handles all of the lower-level set manipulation actions, and leaves the actual IO readiness testing/notification to the concrete class that implements it. It also provides other functionality such as signal handling, child process managing, and timers.</p>
<p>See also the two bundled Loop subclasses:</p>
<dl> 
<dt>IO::Async::Loop::Select</dt> 
 
<dt>IO::Async::Loop::Poll</dt> 

</dl>
<p>Or other subclasses that may appear on CPAN which are not part of the core IO::Async distribution.</p> <h3>Ignoring SIGPIPE</h3>
<p>Since version <i>0.66</i> loading this module automatically ignores &quot;SIGPIPE&quot;, as it is highly unlikely that the default-terminate action is the best course of action for an IO::Async-based program to take. If at load time the handler disposition is still set as &quot;DEFAULT&quot;, it is set to ignore. If already another handler has been placed there by the program code, it will be left undisturbed.</p> <h2>MAGIC CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $loop = IO::Async::Loop-&gt;new;
</pre>
<p>This function attempts to find a good subclass to use, then calls its constructor. It works by making a list of likely candidate classes, then trying each one in turn, &quot;require&quot;ing the module then calling its &quot;new&quot; method. If either of these operations fails, the next subclass is tried. If no class was successful, then an exception is thrown.</p>
<p>The constructed object is cached, and will be returned again by a subsequent call. The cache will also be set by a constructor on a specific subclass. This behaviour makes it possible to simply use the normal constructor in a module that wishes to interact with the main program's Loop, such as an integration module for another event system.</p>
<p>For example, the following two $loop variables will refer to the same object:</p>

<pre>   use IO::Async::Loop;
   use IO::Async::Loop::Poll;
   my $loop_poll = IO::Async::Loop::Poll-&gt;new;
   my $loop = IO::Async::Loop-&gt;new;
</pre>
<p>While it is not advised to do so under normal circumstances, if the program really wishes to construct more than one Loop object, it can call the constructor &quot;really_new&quot;, or invoke one of the subclass-specific constructors directly.</p>
<p>The list of candidates is formed from the following choices, in this order:</p>
<ul> <li>$ENV{IO_ASYNC_LOOP} <p>If this environment variable is set, it should contain a comma-separated list of subclass names. These names may or may not be fully-qualified; if a name does not contain &quot;::&quot; then it will have &quot;IO::Async::Loop::&quot; prepended to it. This allows the end-user to specify a particular choice to fit the needs of his use of a program using IO::Async.</p> </li> <li>$IO::Async::Loop::LOOP <p>If this scalar is set, it should contain a comma-separated list of subclass names. These may or may not be fully-qualified, as with the above case. This allows a program author to suggest a loop module to use.</p> <p>In cases where the module subclass is a hard requirement, such as GTK programs using &quot;Glib&quot;, it would be better to use the module specifically and invoke its constructor directly.</p> </li> <li>IO::Async::OS-&gt;LOOP_PREFER_CLASSES <p>The IO::Async::OS hints module for the given OS is then consulted to see if it suggests any other module classes specific to the given operating system.</p> </li> <li>$^O <p>The module called &quot;IO::Async::Loop::$^O&quot; is tried next. This allows specific OSes, such as the ever-tricky &quot;MSWin32&quot;, to provide an implementation that might be more efficient than the generic ones, or even work at all.</p> <p>This option is now discouraged in favour of the IO::Async::OS hint instead. At some future point it may be removed entirely, given as currently only &quot;linux&quot; uses it.</p> </li> <li>Poll and Select <p>Finally, if no other choice has been made by now, the built-in &quot;Poll&quot; module is chosen. This should always work, but in case it doesn't, the &quot;Select&quot; module will be chosen afterwards as a last-case attempt. If this also fails, then the magic constructor itself will throw an exception.</p> </li>
</ul>
<p>If any of the explicitly-requested loop types ($ENV{IO_ASYNC_LOOP} or $IO::Async::Loop::LOOP) fails to load then a warning is printed detailing the error.</p>
<p>Implementors of new &quot;IO::Async::Loop&quot; subclasses should see the notes about &quot;API_VERSION&quot; below.</p> <h2>NOTIFIER MANAGEMENT</h2>
<p>The following methods manage the collection of IO::Async::Notifier objects.</p> <h3>add</h3>
<pre>   $loop-&gt;add( $notifier );
</pre>
<p>This method adds another notifier object to the stored collection. The object may be a IO::Async::Notifier, or any subclass of it.</p>
<p>When a notifier is added, any children it has are also added, recursively. In this way, entire sections of a program may be written within a tree of notifier objects, and added or removed on one piece.</p> <h3>remove</h3>
<pre>   $loop-&gt;remove( $notifier );
</pre>
<p>This method removes a notifier object from the stored collection, and recursively and children notifiers it contains.</p> <h3>notifiers</h3>
<pre>   @notifiers = $loop-&gt;notifiers;
</pre>
<p>Returns a list of all the notifier objects currently stored in the Loop.</p> <h2>LOOPING CONTROL</h2>
<p>The following methods control the actual run cycle of the loop, and hence the program.</p> <h3>loop_once</h3>
<pre>   $count = $loop-&gt;loop_once( $timeout );
</pre>
<p>This method performs a single wait loop using the specific subclass's underlying mechanism. If $timeout is undef, then no timeout is applied, and it will wait until an event occurs. The intention of the return value is to indicate the number of callbacks that this loop executed, though different subclasses vary in how accurately they can report this. See the documentation for this method in the specific subclass for more information.</p> <h3>run</h3>
<pre>   @result = $loop-&gt;run;
   $result = $loop-&gt;run;
</pre>
<p>Runs the actual IO event loop. This method blocks until the &quot;stop&quot; method is called, and returns the result that was passed to &quot;stop&quot;. In scalar context only the first result is returned; the others will be discarded if more than one value was provided. This method may be called recursively.</p>
<p>This method is a recent addition and may not be supported by all the &quot;IO::Async::Loop&quot; subclasses currently available on CPAN.</p> <h3>stop</h3>
<pre>   $loop-&gt;stop( @result );
</pre>
<p>Stops the inner-most &quot;run&quot; method currently in progress, causing it to return the given @result.</p>
<p>This method is a recent addition and may not be supported by all the &quot;IO::Async::Loop&quot; subclasses currently available on CPAN.</p> <h3>loop_forever</h3>
<pre>   $loop-&gt;loop_forever;
</pre>
<p>A synonym for &quot;run&quot;, though this method does not return a result.</p> <h3>loop_stop</h3>
<pre>   $loop-&gt;loop_stop;
</pre>
<p>A synonym for &quot;stop&quot;, though this method does not pass any results.</p> <h3>post_fork</h3>
<pre>   $loop-&gt;post_fork;
</pre>
<p>The base implementation of this method does nothing. It is provided in case some Loop subclasses should take special measures after a fork() system call if the main body of the program should survive in both running processes.</p>
<p>This may be required, for example, in a long-running server daemon that forks multiple copies on startup after opening initial listening sockets. A loop implementation that uses some in-kernel resource that becomes shared after forking (for example, a Linux &quot;epoll&quot; or a BSD &quot;kqueue&quot; filehandle) would need recreating in the new child process before the program can continue.</p> <h2>FUTURE SUPPORT</h2>
<p>The following methods relate to IO::Async::Future objects.</p> <h3>new_future</h3>
<pre>   $future = $loop-&gt;new_future;
</pre>
<p>Returns a new IO::Async::Future instance with a reference to the Loop.</p> <h3>await</h3>
<pre>   await $loop-&gt;await( $future );
</pre>
<p>Blocks until the given future is ready, as indicated by its &quot;is_ready&quot; method. As a convenience it returns the future, to simplify code:</p>

<pre>   my @result = await $loop-&gt;await( $future );
</pre> <h3>await_all</h3>
<pre>   $loop-&gt;await_all( @futures );
</pre>
<p>Blocks until all the given futures are ready, as indicated by the &quot;is_ready&quot; method. Equivalent to calling &quot;await&quot; on a &quot;Future-&gt;wait_all&quot; except that it doesn't create the surrounding future object.</p> <h3>delay_future</h3>
<pre>   await $loop-&gt;delay_future( %args );
</pre>
<p>Returns a new IO::Async::Future instance which will become done at a given point in time. The %args should contain an &quot;at&quot; or &quot;after&quot; key as per the &quot;watch_time&quot; method. The returned future may be cancelled to cancel the timer. At the alloted time the future will succeed with an empty result list.</p> <h3>timeout_future</h3>
<pre>   await $loop-&gt;timeout_future( %args );
</pre>
<p>Returns a new IO::Async::Future instance which will fail at a given point in time. The %args should contain an &quot;at&quot; or &quot;after&quot; key as per the &quot;watch_time&quot; method. The returned future may be cancelled to cancel the timer. At the alloted time, the future will fail with the string &quot;Timeout&quot;.</p> <h2>FEATURES</h2>
<p>Most of the following methods are higher-level wrappers around base functionality provided by the low-level API documented below. They may be used by IO::Async::Notifier subclasses or called directly by the program.</p>
<p>The following methods documented in &quot;await&quot; expressions return Future instances.</p> <h3>attach_signal</h3>
<pre>   $id = $loop-&gt;attach_signal( $signal, $code );
</pre>
<p>This method adds a new signal handler to watch the given signal. The same signal can be attached to multiple times; its callback functions will all be invoked, in no particular order.</p>
<p>The returned $id value can be used to identify the signal handler in case it needs to be removed by the &quot;detach_signal&quot; method. Note that this value may be an object reference, so if it is stored, it should be released after it is cancelled, so the object itself can be freed.</p>
<dl> 
<dt>$signal</dt> 
<dd>The name of the signal to attach to. This should be a bare name like &quot;TERM&quot;.</dd> 
<dt>$code</dt> 
<dd>A CODE reference to the handling callback.</dd>
</dl>
<p>Attaching to &quot;SIGCHLD&quot; is not recommended because of the way all child processes use it to report their termination. Instead, the &quot;watch_process&quot; method should be used to watch for termination of a given child process. A warning will be printed if &quot;SIGCHLD&quot; is passed here, but in future versions of IO::Async this behaviour may be disallowed altogether.</p>
<p>See also POSIX for the &quot;SIG<i>name</i>&quot; constants.</p>
<p>For a more flexible way to use signals from within Notifiers, see instead the IO::Async::Signal object.</p> <h3>detach_signal</h3>
<pre>   $loop-&gt;detach_signal( $signal, $id );
</pre>
<p>Removes a previously-attached signal handler.</p>
<dl> 
<dt>$signal</dt> 
<dd>The name of the signal to remove from. This should be a bare name like &quot;TERM&quot;.</dd> 
<dt>$id</dt> 
<dd>The value returned by the &quot;attach_signal&quot; method.</dd>
</dl> <h3>later</h3>
<pre>   $loop-&gt;later( $code );
   $f = $loop-&gt;later;
</pre>
<p>Schedules a code reference to be invoked as soon as the current round of IO operations is complete.</p>
<p>The code reference is never invoked immediately, though the loop will not perform any blocking operations between when it is installed and when it is invoked. It may call &quot;select&quot;, &quot;poll&quot; or equivalent with a zero-second timeout, and process any currently-pending IO conditions before the code is invoked, but it will not block for a non-zero amount of time.</p>
<p>This method is implemented using the &quot;watch_idle&quot; method, with the &quot;when&quot; parameter set to &quot;later&quot;. It will return an ID value that can be passed to &quot;unwatch_idle&quot; if required.</p>
<p><i>Since version 0.78</i>: If no $code value is passed, a Future will be returned instead. This allows for constructs such as:</p>

<pre>   await $loop-&gt;later;
</pre> <h3>spawn_child</h3>
<pre>   $loop-&gt;spawn_child( %params );
</pre>
<p>This method creates a new child process to run a given code block or command. The %params hash takes the following keys:</p>
<dl> 
<dt>command =&gt; ARRAY or STRING</dt> 
<dd>Either a reference to an array containing the command and its arguments, or a plain string containing the command. This value is passed into perl's &quot;exec&quot; function.</dd> 
<dt>code =&gt; CODE</dt> 
<dd>A block of code to execute in the child process. It will be called in scalar context inside an &quot;eval&quot; block.</dd> 
<dt>setup =&gt; ARRAY</dt> 
<dd>A reference to an array which gives file descriptors to set up in the child process before running the code or command. See below.</dd> 
<dt>on_exit =&gt; CODE</dt> 
<dd>A continuation to be called when the child processes exits. It will be invoked in the following way:  <pre>   $on_exit-&gt;( $pid, $exitcode, $dollarbang, $dollarat )
    </pre> <p>The second argument is passed the plain perl $? value.</p> </dd>
</dl>
<p>Exactly one of the &quot;command&quot; or &quot;code&quot; keys must be specified.</p>
<p>If the &quot;command&quot; key is used, the given array or string is executed using the &quot;exec&quot; function.</p>
<p>If the &quot;code&quot; key is used, the return value will be used as the <a href="/docs/linux/man/2-exit/">exit</a>(2) code from the child if it returns (or 255 if it returned &quot;undef&quot; or thows an exception).</p>

<pre> Case          | ($exitcode &gt;&gt; 8)       | $dollarbang | $dollarat
 --------------+------------------------+-------------+----------
 exec succeeds | exit code from program |     0       |    &quot;&quot;
 exec fails    |         255            |     $!      |    &quot;&quot;
 $code returns |     return value       |     $!      |    &quot;&quot;
 $code dies    |         255            |     $!      |    $@
</pre>
<p>It is usually more convenient to use the &quot;open_process&quot; method in simple cases where an external program is being started in order to interact with it via file IO, or even &quot;run_child&quot; when only the final result is required, rather than interaction while it is running.</p>
<p><i>&quot;setup&quot;</i><i> array</i></p>
<p>This array gives a list of file descriptor operations to perform in the child process after it has been <a href="/docs/linux/man/2-fork/">fork</a>(2)ed from the parent, before running the code or command. It consists of name/value pairs which are ordered; the operations are performed in the order given.</p>
<dl> 
<dt>fd<i>n</i> =&gt; ARRAY</dt> 
<dd>Gives an operation on file descriptor <i>n</i>. The first element of the array defines the operation to be performed:</dd>
</dl> <dl> 
<dt>[ 'close' ]</dt> 
<dd>The file descriptor will be closed.</dd> 
<dt>[ 'dup', $io ]</dt> 
<dd>The file descriptor will be <a href="/docs/linux/man/2-dup2/">dup2</a>(2)ed from the given IO handle.</dd> 
<dt>[ 'open', $mode, $file ]</dt> 
<dd>The file descriptor will be opened from the named file in the given mode. The $mode string should be in the form usually given to the &quot;open&quot; function; such as '&lt;' or '&gt;&gt;'.</dd> 
<dt>[ 'keep' ]</dt> 
<dd>The file descriptor will not be closed; it will be left as-is.</dd>
</dl> <p>A non-reference value may be passed as a shortcut, where it would contain the name of the operation with no arguments (i.e. for the &quot;close&quot; and &quot;keep&quot; operations).</p> <dl> 
<dt>IO =&gt; ARRAY</dt> 
<dd>Shortcut for passing &quot;fd<i>n</i>&quot;, where <i>n</i> is the fileno of the IO reference. In this case, the key must be a reference that implements the &quot;fileno&quot; method. This is mostly useful for  <pre>   $handle =&gt; 'keep'
    </pre> </dd> 
<dt>fd<i>n</i> =&gt; IO</dt> 
<dd>A shortcut for the &quot;dup&quot; case given above.</dd> 
<dt>stdin =&gt; ...</dt> 
 
<dt>stdout =&gt; ...</dt> 
 
<dt>stderr =&gt; ...</dt> 
<dd>Shortcuts for &quot;fd0&quot;, &quot;fd1&quot; and &quot;fd2&quot; respectively.</dd> 
<dt>env =&gt; HASH</dt> 
<dd>A reference to a hash to set as the child process's environment. <p>Note that this will entirely set a new environment, completely replacing the existing one. If you want to simply add new keys or change the values of some keys without removing the other existing ones, you can simply copy %ENV into the hash before setting new keys:</p>  <pre>   env =&gt; {
      %ENV,
      ANOTHER =&gt; &quot;key here&quot;,
   }
    </pre> </dd> 
<dt>nice =&gt; INT</dt> 
<dd>Change the child process's scheduling priority using &quot;POSIX::nice&quot;.</dd> 
<dt>chdir =&gt; STRING</dt> 
<dd>Change the child process's working directory using &quot;chdir&quot;.</dd> 
<dt>setuid =&gt; INT</dt> 
 
<dt>setgid =&gt; INT</dt> 
<dd>Change the child process's effective UID or GID.</dd> 
<dt>setgroups =&gt; ARRAY</dt> 
<dd>Change the child process's groups list, to those groups whose numbers are given in the ARRAY reference. <p>On most systems, only the privileged superuser change user or group IDs. IO::Async will <b>NOT</b> check before detaching the child process whether this is the case.</p> <p>If setting both the primary GID and the supplementary groups list, it is suggested to set the primary GID first. Moreover, some operating systems may require that the supplementary groups list contains the primary GID.</p> </dd>
</dl>
<p>If no directions for what to do with &quot;stdin&quot;, &quot;stdout&quot; and &quot;stderr&quot; are given, a default of &quot;keep&quot; is implied. All other file descriptors will be closed, unless a &quot;keep&quot; operation is given for them.</p>
<p>If &quot;setuid&quot; is used, be sure to place it after any other operations that might require superuser privileges, such as &quot;setgid&quot; or opening special files.</p>

<pre>   my ( $pipeRd, $pipeWr ) = IO::Async::OS-&gt;pipepair;
   $loop-&gt;spawn_child(
      command =&gt; &quot;/usr/bin/my-command&quot;,
      setup =&gt; [
         stdin  =&gt; [ &quot;open&quot;, &quot;&lt;&quot;, &quot;/dev/null&quot; ],
         stdout =&gt; $pipeWr,
         stderr =&gt; [ &quot;open&quot;, &quot;&gt;&gt;&quot;, &quot;/var/log/mycmd.log&quot; ],
         chdir  =&gt; &quot;/&quot;,
      ]
      on_exit =&gt; sub {
         my ( $pid, $exitcode ) = @_;
         my $status = ( $exitcode &gt;&gt; 8 );
         print &quot;Command exited with status $status\n&quot;;
      },
   );
   $loop-&gt;spawn_child(
      code =&gt; sub {
         do_something; # executes in a child process
         return 1;
      },
      on_exit =&gt; sub {
         my ( $pid, $exitcode, $dollarbang, $dollarat ) = @_;
         my $status = ( $exitcode &gt;&gt; 8 );
         print &quot;Child process exited with status $status\n&quot;;
         print &quot; OS error was $dollarbang, exception was $dollarat\n&quot;;
      },
   );
</pre> <h3>open_process</h3>
<pre>   $process = $loop-&gt;open_process( %params );
</pre>
<p><i>Since version 0.72.</i></p>
<p>This creates a new child process to run the given code block or command, and attaches filehandles to it that the parent will watch. This method is a light wrapper around constructing a new IO::Async::Process object, adding it to the loop, and returning it.</p>
<p>The %params hash is passed directly to the IO::Async::Process constructor.</p> <h3>open_child</h3>
<pre>   $pid = $loop-&gt;open_child( %params );
</pre>
<p>A back-compatibility wrapper to calling &quot;open_process&quot; and returning the PID of the newly-constructed IO::Async::Process instance. The &quot;on_finish&quot; continuation likewise will be invoked with the PID rather than the process instance.</p>

<pre>   $on_finish-&gt;( $pid, $exitcode );
</pre>
<p>Similarly, a &quot;on_error&quot; continuation is accepted, though note its arguments come in a different order to those of the Process's &quot;on_exception&quot;:</p>

<pre>   $on_error-&gt;( $pid, $exitcode, $errno, $exception );
</pre>
<p>This method should not be used in new code; instead use &quot;open_process&quot; directly.</p> <h3>run_process</h3>
<pre>   @results = await $loop-&gt;run_process( %params );
   ( $exitcode, $stdout ) = await $loop-&gt;run_process( ... );  # by default
</pre>
<p><i>Since version 0.73.</i></p>
<p>Creates a new child process to run the given code block or command, optionally capturing its STDOUT and STDERR streams. By default the returned future will yield the exit code and content of the STDOUT stream, but the &quot;capture&quot; argument can be used to alter what is requested and returned.</p>
<dl> 
<dt>command =&gt; ARRAY or STRING</dt> 
 
<dt>code =&gt; CODE</dt> 
<dd>The command or code to run in the child process (as per the &quot;spawn_child&quot; method)</dd> 
<dt>stdin =&gt; STRING</dt> 
<dd>Optional. String to pass in to the child process's STDIN stream.</dd> 
<dt>setup =&gt; ARRAY</dt> 
<dd>Optional reference to an array to pass to the underlying &quot;spawn&quot; method.</dd> 
<dt>capture =&gt; ARRAY</dt> 
<dd>Optional reference to an array giving a list of names of values which should be returned by resolving future. Values will be returned in the same order as in the list. Valid choices are: &quot;exitcode&quot;, &quot;stdout&quot;, &quot;stderr&quot;.</dd> 
<dt>cancel_signal =&gt; STRING</dt> 
<dd>Optional. Name (or number) of the signal to send to the process if the returned future is cancelled. Defaults to &quot;TERM&quot;. Use empty string or zero disable sending a signal on cancellation.</dd> 
<dt>fail_on_nonzero =&gt; BOOL</dt> 
<dd>Optional. If true, the returned future will fail if the process exits with a nonzero status. The failure will contain a message, the &quot;process&quot; category name, and the capture values that were requested.  <pre>   Future-&gt;fail( $message, process =&gt; @captures );
    </pre> </dd>
</dl>
<p>This method is intended mainly as an IO::Async-compatible replacement for the perl &quot;readpipe&quot; function (`backticks`), allowing it to replace</p>

<pre>   my $output = `command here`;
</pre>
<p>with</p>

<pre>   my ( $exitcode, $output ) = await $loop-&gt;run_process(
      command =&gt; &quot;command here&quot;, 
   );
</pre>

<pre>   my ( $exitcode, $stdout ) = await $loop-&gt;run_process(
      command =&gt; &quot;/bin/ps&quot;,
   );
   my $status = ( $exitcode &gt;&gt; 8 );
   print &quot;ps exited with status $status\n&quot;;
</pre> <h3>run_child</h3>
<pre>   $pid = $loop-&gt;run_child( %params );
</pre>
<p>A back-compatibility wrapper for &quot;run_process&quot;, returning the PID and taking an &quot;on_finish&quot; continuation instead of returning a Future.</p>
<p>This creates a new child process to run the given code block or command, capturing its STDOUT and STDERR streams. When the process exits, a continuation is invoked being passed the exitcode, and content of the streams.</p>
<p>Takes the following named arguments in addition to those taken by &quot;run_process&quot;:</p>
<dl> 
<dt>on_finish =&gt; CODE</dt> 
<dd>A continuation to be called when the child process exits and closed its STDOUT and STDERR streams. It will be invoked in the following way:  <pre>   $on_finish-&gt;( $pid, $exitcode, $stdout, $stderr );
    </pre> <p>The second argument is passed the plain perl $? value.</p> </dd>
</dl>
<p>This method should not be used in new code; instead use &quot;run_process&quot; directly.</p> <h3>resolver</h3>
<pre>   $resolver = $loop-&gt;resolver;
</pre>
<p>Returns the internally-stored IO::Async::Resolver object, used for name resolution operations by the &quot;resolve&quot;, &quot;connect&quot; and &quot;listen&quot; methods.</p> <h3>set_resolver</h3>
<pre>   $loop-&gt;set_resolver( $resolver );
</pre>
<p>Sets the internally-stored IO::Async::Resolver object. In most cases this method should not be required, but it may be used to provide an alternative resolver for special use-cases.</p> <h3>resolve</h3>
<pre>   @result = await $loop-&gt;resolve( %params );
</pre>
<p>This method performs a single name resolution operation. It uses an internally-stored IO::Async::Resolver object. For more detail, see the &quot;resolve&quot; method on the IO::Async::Resolver class.</p> <h3>connect</h3>
<pre>   $handle|$socket = await $loop-&gt;connect( %params );
</pre>
<p>This method performs a non-blocking connection to a given address or set of addresses, returning a IO::Async::Future which represents the operation. On completion, the future will yield the connected socket handle, or the given IO::Async::Handle object.</p>
<p>There are two modes of operation. Firstly, a list of addresses can be provided which will be tried in turn. Alternatively as a convenience, if a host and service name are provided instead of a list of addresses, these will be resolved using the underlying loop's &quot;resolve&quot; method into the list of addresses.</p>
<p>When attempting to connect to any among a list of addresses, there may be failures among the first attempts, before a valid connection is made. For example, the resolver may have returned some IPv6 addresses, but only IPv4 routes are valid on the system. In this case, the first <a href="/docs/linux/man/2-connect/">connect</a>(2) syscall will fail. This isn't yet a fatal error, if there are more addresses to try, perhaps some IPv4 ones.</p>
<p>For this reason, it is possible that the operation eventually succeeds even though some system calls initially fail. To be aware of individual failures, the optional &quot;on_fail&quot; callback can be used. This will be invoked on each individual <a href="/docs/linux/man/2-socket/">socket</a>(2) or <a href="/docs/linux/man/2-connect/">connect</a>(2) failure, which may be useful for debugging or logging.</p>
<p>Because this module simply uses the &quot;getaddrinfo&quot; resolver, it will be fully IPv6-aware if the underlying platform's resolver is. This allows programs to be fully IPv6-capable.</p>
<p>In plain address mode, the %params hash takes the following keys:</p>
<dl> 
<dt>addrs =&gt; ARRAY</dt> 
<dd>Reference to an array of (possibly-multiple) address structures to attempt to connect to. Each should be in the layout described for &quot;addr&quot;. Such a layout is returned by the &quot;getaddrinfo&quot; named resolver.</dd> 
<dt>addr =&gt; HASH or ARRAY</dt> 
<dd>Shortcut for passing a single address to connect to; it may be passed directly with this key, instead of in another array on its own. This should be in a format recognised by IO::Async::OS's &quot;extract_addrinfo&quot; method. <p>This example shows how to use the &quot;Socket&quot; functions to construct one for TCP port 8001 on address 10.0.0.1:</p>  <pre>   $loop-&gt;connect(
      addr =&gt; {
         family   =&gt; &quot;inet&quot;,
         socktype =&gt; &quot;stream&quot;,
         port     =&gt; 8001,
         ip       =&gt; &quot;10.0.0.1&quot;,
      },
      ...
   );
    </pre> <p>This example shows another way to connect to a UNIX socket at <i>echo.sock</i>.</p>  <pre>   $loop-&gt;connect(
      addr =&gt; {
         family   =&gt; &quot;unix&quot;,
         socktype =&gt; &quot;stream&quot;,
         path     =&gt; &quot;echo.sock&quot;,
      },
      ...
   );
    </pre> </dd> 
<dt>peer =&gt; IO</dt> 
<dd>Shortcut for constructing an address to connect to the given IO handle, which must be a IO::Socket or subclass, and is presumed to be a local listening socket (perhaps on &quot;PF_UNIX&quot; or &quot;PF_INET&quot;). This is convenient for connecting to a local filehandle, for example during a unit test or similar.</dd> 
<dt>local_addrs =&gt; ARRAY</dt> 
 
<dt>local_addr =&gt; HASH or ARRAY</dt> 
<dd>Optional. Similar to the &quot;addrs&quot; or &quot;addr&quot; parameters, these specify a local address or set of addresses to <a href="/docs/linux/man/2-bind/">bind</a>(2) the socket to before <a href="/docs/linux/man/2-connect/">connect</a>(2)ing it.</dd>
</dl>
<p>When performing the resolution step too, the &quot;addrs&quot; or &quot;addr&quot; keys are ignored, and instead the following keys are taken:</p>
<dl> 
<dt>host =&gt; STRING</dt> 
 
<dt>service =&gt; STRING</dt> 
<dd>The hostname and service name to connect to.</dd> 
<dt>local_host =&gt; STRING</dt> 
 
<dt>local_service =&gt; STRING</dt> 
<dd>Optional. The hostname and/or service name to <a href="/docs/linux/man/2-bind/">bind</a>(2) the socket to locally before connecting to the peer.</dd> 
<dt>family =&gt; INT</dt> 
 
<dt>socktype =&gt; INT</dt> 
 
<dt>protocol =&gt; INT</dt> 
 
<dt>flags =&gt; INT</dt> 
<dd>Optional. Other arguments to pass along with &quot;host&quot; and &quot;service&quot; to the &quot;getaddrinfo&quot; call.</dd> 
<dt>socktype =&gt; STRING</dt> 
<dd>Optionally may instead be one of the values 'stream', 'dgram' or 'raw' to stand for &quot;SOCK_STREAM&quot;, &quot;SOCK_DGRAM&quot; or &quot;SOCK_RAW&quot;. This utility is provided to allow the caller to avoid a separate &quot;use Socket&quot; only for importing these constants.</dd>
</dl>
<p>It is necessary to pass the &quot;socktype&quot; hint to the resolver when resolving the host/service names into an address, as some OS's &quot;getaddrinfo&quot; functions require this hint. A warning is emitted if neither &quot;socktype&quot; nor &quot;protocol&quot; hint is defined when performing a &quot;getaddrinfo&quot; lookup. To avoid this warning while still specifying no particular &quot;socktype&quot; hint (perhaps to invoke some OS-specific behaviour), pass 0 as the &quot;socktype&quot; value.</p>
<p>In either case, it also accepts the following arguments:</p>
<dl> 
<dt>handle =&gt; IO::Async::Handle</dt> 
<dd>Optional. If given a IO::Async::Handle object or a subclass (such as IO::Async::Stream or IO::Async::Socket its handle will be set to the newly-connected socket on success, and that handle used as the result of the future instead.</dd> 
<dt>on_fail =&gt; CODE</dt> 
<dd>Optional. After an individual <a href="/docs/linux/man/2-socket/">socket</a>(2) or <a href="/docs/linux/man/2-connect/">connect</a>(2) syscall has failed, this callback is invoked to inform of the error. It is passed the name of the syscall that failed, the arguments that were passed to it, and the error it generated. I.e.  <pre>   $on_fail-&gt;( &quot;socket&quot;, $family, $socktype, $protocol, $! );
   $on_fail-&gt;( &quot;bind&quot;, $sock, $address, $! );
   $on_fail-&gt;( &quot;connect&quot;, $sock, $address, $! );
    </pre> <p>Because of the &quot;try all&quot; nature when given a list of multiple addresses, this callback may be invoked multiple times, even before an eventual success.</p> </dd>
</dl>
<p>This method accepts an &quot;extensions&quot; parameter; see the &quot;EXTENSIONS&quot; section below.</p> <h3>connect (void)</h3>
<pre>   $loop-&gt;connect( %params );
</pre>
<p>When not returning a future, additional parameters can be given containing the continuations to invoke on success or failure.</p>
<dl> 
<dt>on_connected =&gt; CODE</dt> 
<dd>A continuation that is invoked on a successful <a href="/docs/linux/man/2-connect/">connect</a>(2) call to a valid socket. It will be passed the connected socket handle, as an &quot;IO::Socket&quot; object.  <pre>   $on_connected-&gt;( $handle );
    </pre> </dd> 
<dt>on_stream =&gt; CODE</dt> 
<dd>An alternative to &quot;on_connected&quot;, a continuation that is passed an instance of IO::Async::Stream when the socket is connected. This is provided as a convenience for the common case that a Stream object is required as the transport for a Protocol object.  <pre>   $on_stream-&gt;( $stream )
    </pre> </dd> 
<dt>on_socket =&gt; CODE</dt> 
<dd>Similar to &quot;on_stream&quot;, but constructs an instance of IO::Async::Socket. This is most useful for &quot;SOCK_DGRAM&quot; or &quot;SOCK_RAW&quot; sockets.  <pre>   $on_socket-&gt;( $socket );
    </pre> </dd> 
<dt>on_connect_error =&gt; CODE</dt> 
<dd>A continuation that is invoked after all of the addresses have been tried, and none of them succeeded. It will be passed the most significant error that occurred, and the name of the operation it occurred in. Errors from the <a href="/docs/linux/man/2-connect/">connect</a>(2) syscall are considered most significant, then <a href="/docs/linux/man/2-bind/">bind</a>(2), then finally <a href="/docs/linux/man/2-socket/">socket</a>(2).  <pre>   $on_connect_error-&gt;( $syscall, $! );
    </pre> </dd> 
<dt>on_resolve_error =&gt; CODE</dt> 
<dd>A continuation that is invoked when the name resolution attempt fails. This is invoked in the same way as the &quot;on_error&quot; continuation for the &quot;resolve&quot; method.</dd>
</dl> <h3>listen</h3>
<pre>   $listener = await $loop-&gt;listen( %params );
</pre>
<p>This method sets up a listening socket and arranges for an acceptor callback to be invoked each time a new connection is accepted on the socket. Internally it creates an instance of IO::Async::Listener and adds it to the Loop if not given one in the arguments.</p>
<p>Addresses may be given directly, or they may be looked up using the system's name resolver, or a socket handle may be given directly.</p>
<p>If multiple addresses are given, or resolved from the service and hostname, then each will be attempted in turn until one succeeds.</p>
<p>In named resolver mode, the %params hash takes the following keys:</p>
<dl> 
<dt>service =&gt; STRING</dt> 
<dd>The service name to listen on.</dd> 
<dt>host =&gt; STRING</dt> 
<dd>The hostname to listen on. Optional. Will listen on all addresses if not supplied.</dd> 
<dt>family =&gt; INT</dt> 
 
<dt>socktype =&gt; INT</dt> 
 
<dt>protocol =&gt; INT</dt> 
 
<dt>flags =&gt; INT</dt> 
<dd>Optional. Other arguments to pass along with &quot;host&quot; and &quot;service&quot; to the &quot;getaddrinfo&quot; call.</dd> 
<dt>socktype =&gt; STRING</dt> 
<dd>Optionally may instead be one of the values 'stream', 'dgram' or 'raw' to stand for &quot;SOCK_STREAM&quot;, &quot;SOCK_DGRAM&quot; or &quot;SOCK_RAW&quot;. This utility is provided to allow the caller to avoid a separate &quot;use Socket&quot; only for importing these constants.</dd>
</dl>
<p>It is necessary to pass the &quot;socktype&quot; hint to the resolver when resolving the host/service names into an address, as some OS's &quot;getaddrinfo&quot; functions require this hint. A warning is emitted if neither &quot;socktype&quot; nor &quot;protocol&quot; hint is defined when performing a &quot;getaddrinfo&quot; lookup. To avoid this warning while still specifying no particular &quot;socktype&quot; hint (perhaps to invoke some OS-specific behaviour), pass 0 as the &quot;socktype&quot; value.</p>
<p>In plain address mode, the %params hash takes the following keys:</p>
<dl> 
<dt>addrs =&gt; ARRAY</dt> 
<dd>Reference to an array of (possibly-multiple) address structures to attempt to listen on. Each should be in the layout described for &quot;addr&quot;. Such a layout is returned by the &quot;getaddrinfo&quot; named resolver.</dd> 
<dt>addr =&gt; ARRAY</dt> 
<dd>Shortcut for passing a single address to listen on; it may be passed directly with this key, instead of in another array of its own. This should be in a format recognised by IO::Async::OS's &quot;extract_addrinfo&quot; method. See also the &quot;EXAMPLES&quot; section.</dd>
</dl>
<p>In direct socket handle mode, the following keys are taken:</p>
<dl> 
<dt>handle =&gt; IO</dt> 
<dd>The listening socket handle.</dd>
</dl>
<p>In either case, the following keys are also taken:</p>
<dl> 
<dt>on_fail =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked if a syscall fails while attempting to create a listening sockets. It is passed the name of the syscall that failed, the arguments that were passed to it, and the error generated. I.e.  <pre>   $on_fail-&gt;( &quot;socket&quot;, $family, $socktype, $protocol, $! );
   $on_fail-&gt;( &quot;sockopt&quot;, $sock, $optname, $optval, $! );
   $on_fail-&gt;( &quot;bind&quot;, $sock, $address, $! );
   $on_fail-&gt;( &quot;listen&quot;, $sock, $queuesize, $! );
    </pre> </dd> 
<dt>queuesize =&gt; INT</dt> 
<dd>Optional. The queue size to pass to the <a href="/docs/linux/man/2-listen/">listen</a>(2) calls. If not supplied, then 3 will be given instead.</dd> 
<dt>reuseaddr =&gt; BOOL</dt> 
<dd>Optional. If true or not supplied then the &quot;SO_REUSEADDR&quot; socket option will be set. To prevent this, pass a false value such as 0.</dd> 
<dt>v6only =&gt; BOOL</dt> 
<dd>Optional. If defined, sets or clears the &quot;IPV6_V6ONLY&quot; socket option on &quot;PF_INET6&quot; sockets. This option disables the ability of &quot;PF_INET6&quot; socket to accept connections from &quot;AF_INET&quot; addresses. Not all operating systems allow this option to be disabled.</dd>
</dl>
<p>An alternative which gives more control over the listener, is to create the IO::Async::Listener object directly and add it explicitly to the Loop.</p>
<p>This method accepts an &quot;extensions&quot; parameter; see the &quot;EXTENSIONS&quot; section below.</p> <h3>listen (void)</h3>
<pre>   $loop-&gt;listen( %params );
</pre>
<p>When not returning a future, additional parameters can be given containing the continuations to invoke on success or failure.</p>
<dl> 
<dt>on_notifier =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked when the Listener object is ready to receive connections. The callback is passed the Listener object itself.  <pre>   $on_notifier-&gt;( $listener );
    </pre> <p>If this callback is required, it may instead be better to construct the Listener object directly.</p> </dd> 
<dt>on_listen =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked when the listening socket is ready. Typically this would be used in the name resolver case, in order to inspect the socket's sockname address, or otherwise inspect the filehandle.  <pre>   $on_listen-&gt;( $socket )
    </pre> </dd> 
<dt>on_listen_error =&gt; CODE</dt> 
<dd>A continuation this is invoked after all of the addresses have been tried, and none of them succeeded. It will be passed the most significant error that occurred, and the name of the operation it occurred in. Errors from the <a href="/docs/linux/man/2-listen/">listen</a>(2) syscall are considered most significant, then <a href="/docs/linux/man/2-bind/">bind</a>(2), then sockopt(2), then finally <a href="/docs/linux/man/2-socket/">socket</a>(2).</dd> 
<dt>on_resolve_error =&gt; CODE</dt> 
<dd>A continuation that is invoked when the name resolution attempt fails. This is invoked in the same way as the &quot;on_error&quot; continuation for the &quot;resolve&quot; method.</dd>
</dl> <h2>OS ABSTRACTIONS</h2>
<p>Because the Magic Constructor searches for OS-specific subclasses of the Loop, several abstractions of OS services are provided, in case specific OSes need to give different implementations on that OS.</p> <h3>signame2num</h3>
<pre>   $signum = $loop-&gt;signame2num( $signame );
</pre>
<p>Legacy wrappers around IO::Async::OS functions.</p> <h3>time</h3>
<pre>   $time = $loop-&gt;time;
</pre>
<p>Returns the current UNIX time in fractional seconds. This is currently equivalent to &quot;Time::HiRes::time&quot; but provided here as a utility for programs to obtain the time current used by IO::Async for its own timing purposes.</p> <h3>fork</h3>
<pre>   $pid = $loop-&gt;fork( %params );
</pre>
<p>This method creates a new child process to run a given code block, returning its process ID.</p>
<dl> 
<dt>code =&gt; CODE</dt> 
<dd>A block of code to execute in the child process. It will be called in scalar context inside an &quot;eval&quot; block. The return value will be used as the <a href="/docs/linux/man/2-exit/">exit</a>(2) code from the child if it returns (or 255 if it returned &quot;undef&quot; or thows an exception).</dd> 
<dt>on_exit =&gt; CODE</dt> 
<dd>A optional continuation to be called when the child processes exits. It will be invoked in the following way:  <pre>   $on_exit-&gt;( $pid, $exitcode );
    </pre> <p>The second argument is passed the plain perl $? value.</p> <p>This key is optional; if not supplied, the calling code should install a handler using the &quot;watch_process&quot; method.</p> </dd> 
<dt>keep_signals =&gt; BOOL</dt> 
<dd>Optional boolean. If missing or false, any CODE references in the %SIG hash will be removed and restored back to &quot;DEFAULT&quot; in the child process. If true, no adjustment of the %SIG hash will be performed.</dd>
</dl> <h3>create_thread</h3>
<pre>   $tid = $loop-&gt;create_thread( %params );
</pre>
<p>This method creates a new (non-detached) thread to run the given code block, returning its thread ID.</p>
<dl> 
<dt>code =&gt; CODE</dt> 
<dd>A block of code to execute in the thread. It is called in the context given by the &quot;context&quot; argument, and its return value will be available to the &quot;on_joined&quot; callback. It is called inside an &quot;eval&quot; block; if it fails the exception will be caught.</dd> 
<dt>context =&gt; &quot;scalar&quot; | &quot;list&quot; | &quot;void&quot;</dt> 
<dd>Optional. Gives the calling context that &quot;code&quot; is invoked in. Defaults to &quot;scalar&quot; if not supplied.</dd> 
<dt>on_joined =&gt; CODE</dt> 
<dd>Callback to invoke when the thread function returns or throws an exception. If it returned, this callback will be invoked with its result  <pre>   $on_joined-&gt;( return =&gt; @result );
    </pre> <p>If it threw an exception the callback is invoked with the value of $@</p>  <pre>   $on_joined-&gt;( died =&gt; $! );
    </pre> </dd>
</dl> <h2>LOW-LEVEL METHODS</h2>
<p>As &quot;IO::Async::Loop&quot; is an abstract base class, specific subclasses of it are required to implement certain methods that form the base level of functionality. They are not recommended for applications to use; see instead the various event objects or higher level methods listed above.</p>
<p>These methods should be considered as part of the interface contract required to implement a &quot;IO::Async::Loop&quot; subclass.</p> <h3>API_VERSION</h3>
<pre>   IO::Async::Loop-&gt;API_VERSION;
</pre>
<p>This method will be called by the magic constructor on the class before it is constructed, to ensure that the specific implementation will support the required API. This method should return the API version that the loop implementation supports. The magic constructor will use that class, provided it declares a version at least as new as the version documented here.</p>
<p>The current API version is 0.49.</p>
<p>This method may be implemented using &quot;constant&quot;; e.g</p>

<pre>   use constant API_VERSION =&gt; '0.49';
</pre> <h3>watch_io</h3>
<pre>   $loop-&gt;watch_io( %params );
</pre>
<p>This method installs callback functions which will be invoked when the given IO handle becomes read- or write-ready.</p>
<p>The %params hash takes the following keys:</p>
<dl> 
<dt>handle =&gt; IO</dt> 
<dd>The IO handle to watch.</dd> 
<dt>on_read_ready =&gt; CODE</dt> 
<dd>Optional. A CODE reference to call when the handle becomes read-ready.</dd> 
<dt>on_write_ready =&gt; CODE</dt> 
<dd>Optional. A CODE reference to call when the handle becomes write-ready.</dd>
</dl>
<p>There can only be one filehandle of any given fileno registered at any one time. For any one filehandle, there can only be one read-readiness and/or one write-readiness callback at any one time. Registering a new one will remove an existing one of that type. It is not required that both are provided.</p>
<p>Applications should use a IO::Async::Handle or IO::Async::Stream instead of using this method.</p>
<p>If the filehandle does not yet have the &quot;O_NONBLOCK&quot; flag set, it will be enabled by this method. This will ensure that any subsequent &quot;sysread&quot;, &quot;syswrite&quot;, or similar will not block on the filehandle.</p>
<p><i>Since version 0.805</i> it is permitted to watch for read-readiness and write-readiness of the same filehandle via two separate calls to this method. Prior versions may have implemented it, but it was not specifically documented as being permitted, nor subject to integration testing.</p> <h3>unwatch_io</h3>
<pre>   $loop-&gt;unwatch_io( %params );
</pre>
<p>This method removes a watch on an IO handle which was previously installed by &quot;watch_io&quot;.</p>
<p>The %params hash takes the following keys:</p>
<dl> 
<dt>handle =&gt; IO</dt> 
<dd>The IO handle to remove the watch for.</dd> 
<dt>on_read_ready =&gt; BOOL</dt> 
<dd>If true, remove the watch for read-readiness.</dd> 
<dt>on_write_ready =&gt; BOOL</dt> 
<dd>If true, remove the watch for write-readiness.</dd>
</dl>
<p>Either or both callbacks may be removed at once. It is not an error to attempt to remove a callback that is not present. If both callbacks were provided to the &quot;watch_io&quot; method and only one is removed by this method, the other shall remain.</p> <h3>watch_signal</h3>
<pre>   $loop-&gt;watch_signal( $signal, $code );
</pre>
<p>This method adds a new signal handler to watch the given signal.</p>
<dl> 
<dt>$signal</dt> 
<dd>The name of the signal to watch to. This should be a bare name like &quot;TERM&quot;.</dd> 
<dt>$code</dt> 
<dd>A CODE reference to the handling callback.</dd>
</dl>
<p>There can only be one callback per signal name. Registering a new one will remove an existing one.</p>
<p>Applications should use a IO::Async::Signal object, or call &quot;attach_signal&quot; instead of using this method.</p>
<p>This and &quot;unwatch_signal&quot; are optional; a subclass may implement neither, or both. If it implements neither then signal handling will be performed by the base class using a self-connected pipe to interrupt the main IO blocking.</p> <h3>unwatch_signal</h3>
<pre>   $loop-&gt;unwatch_signal( $signal );
</pre>
<p>This method removes the signal callback for the given signal.</p>
<dl> 
<dt>$signal</dt> 
<dd>The name of the signal to watch to. This should be a bare name like &quot;TERM&quot;.</dd>
</dl> <h3>watch_time</h3>
<pre>   $id = $loop-&gt;watch_time( %args );
</pre>
<p>This method installs a callback which will be called at the specified time. The time may either be specified as an absolute value (the &quot;at&quot; key), or as a delay from the time it is installed (the &quot;after&quot; key).</p>
<p>The returned $id value can be used to identify the timer in case it needs to be cancelled by the &quot;unwatch_time&quot; method. Note that this value may be an object reference, so if it is stored, it should be released after it has been fired or cancelled, so the object itself can be freed.</p>
<p>The %params hash takes the following keys:</p>
<dl> 
<dt>at =&gt; NUM</dt> 
<dd>The absolute system timestamp to run the event.</dd> 
<dt>after =&gt; NUM</dt> 
<dd>The delay after now at which to run the event, if &quot;at&quot; is not supplied. A zero or negative delayed timer should be executed as soon as possible; the next time the &quot;loop_once&quot; method is invoked.</dd> 
<dt>now =&gt; NUM</dt> 
<dd>The time to consider as now if calculating an absolute time based on &quot;after&quot;; defaults to time() if not specified.</dd> 
<dt>code =&gt; CODE</dt> 
<dd>CODE reference to the continuation to run at the allotted time.</dd>
</dl>
<p>Either one of &quot;at&quot; or &quot;after&quot; is required.</p>
<p>For more powerful timer functionality as a IO::Async::Notifier (so it can be used as a child within another Notifier), see instead the IO::Async::Timer object and its subclasses.</p>
<p>These *_time methods are optional; a subclass may implement neither or both of them. If it implements neither, then the base class will manage a queue of timer events. This queue should be handled by the &quot;loop_once&quot; method implemented by the subclass, using the &quot;_adjust_timeout&quot; and &quot;_manage_queues&quot; methods.</p>
<p>This is the newer version of the API, replacing &quot;enqueue_timer&quot;. It is unspecified how this method pair interacts with the older &quot;enqueue/requeue/cancel_timer&quot; triplet.</p> <h3>unwatch_time</h3>
<pre>   $loop-&gt;unwatch_time( $id );
</pre>
<p>Removes a timer callback previously created by &quot;watch_time&quot;.</p>
<p>This is the newer version of the API, replacing &quot;cancel_timer&quot;. It is unspecified how this method pair interacts with the older &quot;enqueue/requeue/cancel_timer&quot; triplet.</p> <h3>enqueue_timer</h3>
<pre>   $id = $loop-&gt;enqueue_timer( %params );
</pre>
<p>An older version of &quot;watch_time&quot;. This method should not be used in new code but is retained for legacy purposes. For simple watch/unwatch behaviour use instead the new &quot;watch_time&quot; method; though note it has differently-named arguments. For requeueable timers, consider using an IO::Async::Timer::Countdown or IO::Async::Timer::Absolute instead.</p> <h3>cancel_timer</h3>
<pre>   $loop-&gt;cancel_timer( $id );
</pre>
<p>An older version of &quot;unwatch_time&quot;. This method should not be used in new code but is retained for legacy purposes.</p> <h3>requeue_timer</h3>
<pre>   $newid = $loop-&gt;requeue_timer( $id, %params );
</pre>
<p>Reschedule an existing timer, moving it to a new time. The old timer is removed and will not be invoked.</p>
<p>The %params hash takes the same keys as &quot;enqueue_timer&quot;, except for the &quot;code&quot; argument.</p>
<p>The requeue operation may be implemented as a cancel + enqueue, which may mean the ID changes. Be sure to store the returned $newid value if it is required.</p>
<p>This method should not be used in new code but is retained for legacy purposes. For requeueable, consider using an IO::Async::Timer::Countdown or IO::Async::Timer::Absolute instead.</p> <h3>watch_idle</h3>
<pre>   $id = $loop-&gt;watch_idle( %params );
</pre>
<p>This method installs a callback which will be called at some point in the near future.</p>
<p>The %params hash takes the following keys:</p>
<dl> 
<dt>when =&gt; STRING</dt> 
<dd>Specifies the time at which the callback will be invoked. See below.</dd> 
<dt>code =&gt; CODE</dt> 
<dd>CODE reference to the continuation to run at the allotted time.</dd>
</dl>
<p>The &quot;when&quot; parameter defines the time at which the callback will later be invoked. Must be one of the following values:</p>
<dl> 
<dt>later</dt> 
<dd>Callback is invoked after the current round of IO events have been processed by the loop's underlying &quot;loop_once&quot; method. <p>If a new idle watch is installed from within a &quot;later&quot; callback, the installed one will not be invoked during this round. It will be deferred for the next time &quot;loop_once&quot; is called, after any IO events have been handled.</p> </dd>
</dl>
<p>If there are pending idle handlers, then the &quot;loop_once&quot; method will use a zero timeout; it will return immediately, having processed any IO events and idle handlers.</p>
<p>The returned $id value can be used to identify the idle handler in case it needs to be removed, by calling the &quot;unwatch_idle&quot; method. Note this value may be a reference, so if it is stored it should be released after the callback has been invoked or cancled, so the referrant itself can be freed.</p>
<p>This and &quot;unwatch_idle&quot; are optional; a subclass may implement neither, or both. If it implements neither then idle handling will be performed by the base class, using the &quot;_adjust_timeout&quot; and &quot;_manage_queues&quot; methods.</p> <h3>unwatch_idle</h3>
<pre>   $loop-&gt;unwatch_idle( $id );
</pre>
<p>Cancels a previously-installed idle handler.</p> <h3>watch_process</h3>
<pre>   $loop-&gt;watch_process( $pid, $code );
</pre>
<p>This method adds a new handler for the termination of the given child process PID, or all child processes.</p>
<dl> 
<dt>$pid</dt> 
<dd>The PID to watch. Will report on all child processes if this is 0.</dd> 
<dt>$code</dt> 
<dd>A CODE reference to the exit handler. It will be invoked as  <pre>   $code-&gt;( $pid, $? )
    </pre> <p>The second argument is passed the plain perl $? value.</p> </dd>
</dl>
<p>After invocation, the handler for a PID-specific watch is automatically removed. The all-child watch will remain until it is removed by &quot;unwatch_process&quot;.</p>
<p>This and &quot;unwatch_process&quot; are optional; a subclass may implement neither, or both. If it implements neither then child watching will be performed by using &quot;watch_signal&quot; to install a &quot;SIGCHLD&quot; handler, which will use &quot;waitpid&quot; to look for exited child processes.</p>
<p>If both a PID-specific and an all-process watch are installed, there is no ordering guarantee as to which will be called first.</p>
<p><b>NOTE</b> that not all loop classes may be able to support the all-child watch. The basic Select and Poll-based classes provided by this distribution do, and those built on top of similar OS-specific mechanisms such as Linux's Epoll probably will, but typically those built on top of other event systems such as <i>glib</i> or <i>libuv</i> may not be able, as the underlying event system may not provide the necessary hooks to support it.</p> <h3>unwatch_process</h3>
<pre>   $loop-&gt;unwatch_process( $pid );
</pre>
<p>This method removes a watch on an existing child process PID.</p> <h2>METHODS FOR SUBCLASSES</h2>
<p>The following methods are provided to access internal features which are required by specific subclasses to implement the loop functionality. The use cases of each will be documented in the above section.</p> <h3>_adjust_timeout</h3>
<pre>   $loop-&gt;_adjust_timeout( \$timeout );
</pre>
<p>Shortens the timeout value passed in the scalar reference if it is longer in seconds than the time until the next queued event on the timer queue. If there are pending idle handlers, the timeout is reduced to zero.</p> <h3>_manage_queues</h3>
<pre>   $loop-&gt;_manage_queues;
</pre>
<p>Checks the timer queue for callbacks that should have been invoked by now, and runs them all, removing them from the queue. It also invokes all of the pending idle handlers. Any new idle handlers installed by these are not invoked yet; they will wait for the next time this method is called.</p> <h2>EXTENSIONS</h2>
<p>An Extension is a Perl module that provides extra methods in the &quot;IO::Async::Loop&quot; or other packages. They are intended to provide extra functionality that easily integrates with the rest of the code.</p>
<p>Certain base methods take an &quot;extensions&quot; parameter; an ARRAY reference containing a list of extension names. If such a list is passed to a method, it will immediately call a method whose name is that of the base method, prefixed by the first extension name in the list, separated by &quot;_&quot;. If the &quot;extensions&quot; list contains more extension names, it will be passed the remaining ones in another &quot;extensions&quot; parameter.</p>
<p>For example,</p>

<pre>   $loop-&gt;connect(
      extensions =&gt; [qw( FOO BAR )],
      %args
   );
</pre>
<p>will become</p>

<pre>   $loop-&gt;FOO_connect(
      extensions =&gt; [qw( BAR )],
      %args
   );
</pre>
<p>This is provided so that extension modules, such as IO::Async::SSL can easily be invoked indirectly, by passing extra arguments to &quot;connect&quot; methods or similar, without needing every module to be aware of the &quot;SSL&quot; extension. This functionality is generic and not limited to &quot;SSL&quot;; other extensions may also use it.</p>
<p>The following methods take an &quot;extensions&quot; parameter:</p>

<pre>   $loop-&gt;connect
   $loop-&gt;listen
</pre>
<p>If an extension &quot;listen&quot; method is invoked, it will be passed a &quot;listener&quot; parameter even if one was not provided to the original &quot;$loop-&gt;listen&quot; call, and it will not receive any of the &quot;on_*&quot; event callbacks. It should use the &quot;acceptor&quot; parameter on the &quot;listener&quot; object.</p> <h2>STALL WATCHDOG</h2>
<p>A well-behaved IO::Async program should spend almost all of its time blocked on input using the underlying &quot;IO::Async::Loop&quot; instance. The stall watchdog is an optional debugging feature to help detect CPU spinlocks and other bugs, where control is not returned to the loop every so often.</p>
<p>If the watchdog is enabled and an event handler consumes more than a given amount of real time before returning to the event loop, it will be interrupted by printing a stack trace and terminating the program. The watchdog is only in effect while the loop itself is not blocking; it won't fail simply because the loop instance is waiting for input or timers.</p>
<p>It is implemented using &quot;SIGALRM&quot;, so if enabled, this signal will no longer be available to user code. (Though in any case, most uses of alarm() and &quot;SIGALRM&quot; are better served by one of the IO::Async::Timer subclasses).</p>
<p>The following environment variables control its behaviour.</p>
<dl> 
<dt>IO_ASYNC_WATCHDOG =&gt; BOOL</dt> 
<dd>Enables the stall watchdog if set to a non-zero value.</dd> 
<dt>IO_ASYNC_WATCHDOG_INTERVAL =&gt; INT</dt> 
<dd>Watchdog interval, in seconds, to pass to the <a href="/docs/linux/man/2-alarm/">alarm</a>(2) call. Defaults to 10 seconds.</dd> 
<dt>IO_ASYNC_WATCHDOG_SIGABRT =&gt; BOOL</dt> 
<dd>If enabled, the watchdog signal handler will raise a &quot;SIGABRT&quot;, which usually has the effect of breaking out of a running program in debuggers such as <i>gdb</i>. If not set then the process is terminated by throwing an exception with &quot;die&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
