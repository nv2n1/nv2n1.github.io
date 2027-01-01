---
title: "AnyEvent::Util(3)"
name: "anyevent-util"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-util/"
description: "AnyEvent::Util – various utility functions."
---

<p>AnyEvent::Util – various utility functions.</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::Util;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements various utility functions, mostly replacing well-known functions by event-ised counterparts.</p>
<p>All functions documented without &quot;AnyEvent::Util::&quot; prefix are exported by default.</p>
<dl> 
<dt>($r, $w) = portable_pipe</dt> 
<dd>Calling &quot;pipe&quot; in Perl is portable - except it doesn't really work on sucky windows platforms (at least not with most perls - cygwin's perl notably works fine): On windows, you actually get two file handles you cannot use select on. <p>This function gives you a pipe that actually works even on the broken windows platform (by creating a pair of TCP sockets on windows, so do not expect any speed from that) and using &quot;pipe&quot; everywhere else.</p> <p>See &quot;portable_socketpair&quot;, below, for a bidirectional &quot;pipe&quot;.</p> <p>Returns the empty list on any errors.</p> </dd> 
<dt>($fh1, $fh2) = portable_socketpair</dt> 
<dd>Just like &quot;portable_pipe&quot;, above, but returns a bidirectional pipe (usually by calling &quot;socketpair&quot; to create a local loopback socket pair, except on windows, where it again returns two interconnected TCP sockets). <p>Returns the empty list on any errors.</p> </dd> 
<dt>fork_call { CODE } @args, $cb-&gt;(@res)</dt> 
<dd>Executes the given code block asynchronously, by forking. Everything the block returns will be transferred to the calling process (by serialising and deserialising via Storable). <p>If there are any errors, then the $cb will be called without any arguments. In that case, either $@ contains the exception (and $! is irrelevant), or $! contains an error number. In all other cases, $@ will be &quot;undef&quot;ined.</p> <p>The code block must not ever call an event-polling function or use event-based programming that might cause any callbacks registered in the parent to run.</p> <p>Win32 spoilers: Due to the endlessly sucky and broken native windows perls (there is no way to cleanly exit a child process on that platform that doesn't also kill the parent), you have to make sure that your main program doesn't exit as long as any &quot;fork_calls&quot; are still in progress, otherwise the program won't exit. Also, on most windows platforms some memory will leak for every invocation. We are open for improvements that don't require XS hackery.</p> <p>Note that forking can be expensive in large programs (RSS 200MB+). On windows, it is abysmally slow, do not expect more than 5..20 forks/s on that sucky platform (note this uses perl's pseudo-threads, so avoid those like the plague).</p> <p>Example: poor man's async disk I/O (better use AnyEvent::IO together with IO::AIO).</p>  <pre>   fork_call {
      open my $fh, &quot;&lt;/etc/passwd&quot;
         or die &quot;passwd: $!&quot;;
      local $/;
      &lt;$fh&gt;
   } sub {
      my ($passwd) = @_;
      ...
   };
    </pre> </dd> 
<dt>$AnyEvent::Util::MAX_FORKS [default: 10]</dt> 
<dd>The maximum number of child processes that &quot;fork_call&quot; will fork in parallel. Any additional requests will be queued until a slot becomes free again. <p>The environment variable &quot;PERL_ANYEVENT_MAX_FORKS&quot; is used to initialise this value.</p> </dd> 
<dt>fh_nonblocking $fh, $nonblocking</dt> 
<dd>Sets the blocking state of the given filehandle (true == nonblocking, false == blocking). Uses fcntl on anything sensible and ioctl FIONBIO on broken (i.e. windows) platforms. <p>Instead of using this function, you could use &quot;AnyEvent::fh_block&quot; or &quot;AnyEvent::fh_unblock&quot;.</p> </dd> 
<dt>$guard = guard { CODE }</dt> 
<dd>This function creates a special object that, when destroyed, will execute the code block. <p>This is often handy in continuation-passing style code to clean up some resource regardless of where you break out of a process.</p> <p>The Guard module will be used to implement this function, if it is available. Otherwise a pure-perl implementation is used.</p> <p>While the code is allowed to throw exceptions in unusual conditions, it is not defined whether this exception will be reported (at the moment, the Guard module and AnyEvent's pure-perl implementation both try to report the error and continue).</p> <p>You can call one method on the returned object:</p> </dd> 
<dt>$guard-&gt;cancel</dt> 
<dd>This simply causes the code block not to be invoked: it &quot;cancels&quot; the guard.</dd> 
<dt>AnyEvent::Util::close_all_fds_except @fds</dt> 
<dd>This rarely-used function simply closes all file descriptors (or tries to) of the current process except the ones given as arguments. <p>When you want to start a long-running background server, then it is often beneficial to do this, as too many C-libraries are too stupid to mark their internal fd's as close-on-exec.</p> <p>The function expects to be called shortly before an &quot;exec&quot; call.</p> <p>Example: close all fds except 0, 1, 2.</p>  <pre>   close_all_fds_except 0, 2, 1;
    </pre> </dd> 
<dt>$cv = run_cmd $cmd, key =&gt; value...</dt> 
<dd>Run a given external command, potentially redirecting file descriptors and return a condition variable that gets sent the exit status (like $?) when the program exits <i>and</i> all redirected file descriptors have been exhausted. <p>The $cmd is either a single string, which is then passed to a shell, or an arrayref, which is passed to the &quot;execvp&quot; function (the first array element is used both for the executable name and argv[0]).</p> <p>The key-value pairs can be:</p> </dd>
</dl> <dl> 
<dt>&quot;&gt;&quot; =&gt; $filename</dt> 
<dd>Redirects program standard output into the specified filename, similar to &quot;&gt;filename&quot; in the shell.</dd> 
<dt>&quot;&gt;&quot; =&gt; \$data</dt> 
<dd>Appends program standard output to the referenced scalar. The condvar will not be signalled before EOF or an error is signalled. <p>Specifying the same scalar in multiple &quot;&gt;&quot; pairs is allowed, e.g. to redirect both stdout and stderr into the same scalar:</p>  <pre>    &quot;&gt;&quot;  =&gt; \$output,
    &quot;2&gt;&quot; =&gt; \$output,
    </pre> </dd> 
<dt>&quot;&gt;&quot; =&gt; $filehandle</dt> 
<dd>Redirects program standard output to the given filehandle (or actually its underlying file descriptor).</dd> 
<dt>&quot;&gt;&quot; =&gt; $callback-&gt;($data)</dt> 
<dd>Calls the given callback each time standard output receives some data, passing it the data received. On EOF or error, the callback will be invoked once without any arguments. <p>The condvar will not be signalled before EOF or an error is signalled.</p> </dd> 
<dt>&quot;fd&gt;&quot; =&gt; $see_above</dt> 
<dd>Like &quot;&gt;&quot;, but redirects the specified fd number instead.</dd> 
<dt>&quot;&lt;&quot; =&gt; $see_above</dt> 
<dd>The same, but redirects the program's standard input instead. The same forms as for &quot;&gt;&quot; are allowed. <p>In the callback form, the callback is supposed to return data to be written, or the empty list or &quot;undef&quot; or a zero-length scalar to signal EOF.</p> <p>Similarly, either the write data must be exhausted or an error is to be signalled before the condvar is signalled, for both string-reference and callback forms.</p> </dd> 
<dt>&quot;fd&lt;&quot; =&gt; $see_above</dt> 
<dd>Like &quot;&lt;&quot;, but redirects the specified file descriptor instead.</dd> 
<dt>on_prepare =&gt; $cb</dt> 
<dd>Specify a callback that is executed just before the command is &quot;exec&quot;'ed, in the child process. Be careful not to use any event handling or other services not available in the child. <p>This can be useful to set up the environment in special ways, such as changing the priority of the command or manipulating signal handlers (e.g. setting &quot;SIGINT&quot; to &quot;IGNORE&quot;).</p> </dd> 
<dt>close_all =&gt; $boolean</dt> 
<dd>When &quot;close_all&quot; is enabled (default is disabled), then all extra file descriptors will be closed, except the ones that were redirected and 0, 1 and 2. <p>See &quot;close_all_fds_except&quot; for more details.</p> </dd> 
<dt>'$$' =&gt; \$pid</dt> 
<dd>A reference to a scalar which will receive the PID of the newly-created subprocess after &quot;run_cmd&quot; returns. <p>Note the the PID might already have been recycled and used by an unrelated process at the time &quot;run_cmd&quot; returns, so it's not useful to send signals, use as a unique key in data structures and so on.</p> </dd>
</dl> <p>Example: run &quot;rm -rf /&quot;, redirecting standard input, output and error to <i>/dev/null</i>.</p>

<pre>   my $cv = run_cmd [qw(rm -rf /)],
      &quot;&lt;&quot;, &quot;/dev/null&quot;,
      &quot;&gt;&quot;, &quot;/dev/null&quot;,
      &quot;2&gt;&quot;, &quot;/dev/null&quot;;
   $cv-&gt;recv and die &quot;d'oh! something survived!&quot;
</pre>
<p>Example: run <i>openssl</i> and create a self-signed certificate and key, storing them in $cert and $key. When finished, check the exit status in the callback and print key and certificate.</p>

<pre>   my $cv = run_cmd [qw(openssl req
                     -new -nodes -x509 -days 3650
                     -newkey rsa:2048 -keyout /dev/fd/3
                     -batch -subj /CN=AnyEvent
                    )],
      &quot;&lt;&quot;, &quot;/dev/null&quot;,
      &quot;&gt;&quot; , \my $cert,
      &quot;3&gt;&quot;, \my $key,
      &quot;2&gt;&quot;, &quot;/dev/null&quot;;
   $cv-&gt;cb (sub {
      shift-&gt;recv and die &quot;openssl failed&quot;;
      print &quot;$key\n$cert\n&quot;;
   });
</pre> <dl> 
<dt>AnyEvent::Util::punycode_encode $string</dt> 
<dd>Punycode-encodes the given $string and returns its punycode form. Note that uppercase letters are <i>not</i> casefolded - you have to do that yourself. <p>Croaks when it cannot encode the string.</p> </dd> 
<dt>AnyEvent::Util::punycode_decode $string</dt> 
<dd>Tries to punycode-decode the given $string and return its unicode form. Again, uppercase letters are not casefoled, you have to do that yourself. <p>Croaks when it cannot decode the string.</p> </dd> 
<dt>AnyEvent::Util::idn_nameprep $idn[, $display]</dt> 
<dd>Implements the IDNA nameprep normalisation algorithm. Or actually the UTS#46 algorithm. Or maybe something similar - reality is complicated between IDNA2003, UTS#46 and IDNA2008. If $display is true then the name is prepared for display, otherwise it is prepared for lookup (default). <p>If you have no clue what this means, look at &quot;idn_to_ascii&quot; instead.</p> <p>This function is designed to avoid using a lot of resources - it uses about 1MB of RAM (most of this due to Unicode::Normalize). Also, names that are already &quot;simple&quot; will only be checked for basic validity, without the overhead of full nameprep processing.</p> </dd> 
<dt>$domainname = AnyEvent::Util::idn_to_ascii $idn</dt> 
<dd>Converts the given unicode string ($idn, international domain name, e.g. 日本語。ＪＰ) to a pure-ASCII domain name (this is usually called the &quot;IDN ToAscii&quot; transform). This transformation is idempotent, which means you can call it just in case and it will do the right thing. <p>Unlike some other &quot;ToAscii&quot; implementations, this one works on full domain names and should never fail - if it cannot convert the name, then it will return it unchanged.</p> <p>This function is an amalgam of IDNA2003, UTS#46 and IDNA2008 - it tries to be reasonably compatible to other implementations, reasonably secure, as much as IDNs can be secure, and reasonably efficient when confronted with IDNs that are already valid DNS names.</p> </dd> 
<dt>$idn = AnyEvent::Util::idn_to_unicode $idn</dt> 
<dd>Converts the given unicode string ($idn, international domain name, e.g. 日本語。ＪＰ, www.deliantra.net, www.xn--l-0ga.de) to unicode form (this is usually called the &quot;IDN ToUnicode&quot; transform). This transformation is idempotent, which means you can call it just in case and it will do the right thing. <p>Unlike some other &quot;ToUnicode&quot; implementations, this one works on full domain names and should never fail - if it cannot convert the name, then it will return it unchanged.</p> <p>This function is an amalgam of IDNA2003, UTS#46 and IDNA2008 - it tries to be reasonably compatible to other implementations, reasonably secure, as much as IDNs can be secure, and reasonably efficient when confronted with IDNs that are already valid DNS names.</p> <p>At the moment, this function simply calls &quot;idn_nameprep $idn, 1&quot;, returning its argument when that function fails.</p> </dd>
</dl> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
