---
title: "AE(3)"
name: "ae"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ae/"
description: "AE – simpler/faster/newer/cooler AnyEvent API"
---

<p>AE – simpler/faster/newer/cooler AnyEvent API</p> <h2>SYNOPSIS</h2>
<pre><code>  use AnyEvent; # not AE
  # file handle or descriptor readable
  my $w = AE::io $fh, 0, sub { ...  };
  # one-shot or repeating timers
  my $w = AE::timer $seconds,         0, sub { ... }; # once
  my $w = AE::timer $seconds, $interval, sub { ... }; # repeated
  print AE::now;  # prints current event loop time
  print AE::time; # think Time::HiRes::time or simply CORE::time.
  # POSIX signal
  my $w = AE::signal TERM =&gt; sub { ... };
  # child process exit
  my $w = AE::child $pid, sub {
     my ($pid, $status) = @_;
     ...
  };
  # called when event loop idle (if applicable)
  my $w = AE::idle sub { ... };
  my $cv = AE::cv; # stores whether a condition was flagged
  $cv-&gt;send; # wake up current and all future recv's
  $cv-&gt;recv; # enters "main loop" till $condvar gets -&gt;send
  # use a condvar in callback mode:
  $cv-&gt;cb (sub { $_[0]-&gt;recv });</code></pre><h2>DESCRIPTION</h2>
<p>This module documents the new simpler AnyEvent API.</p>
<p>The rationale for the new API is that experience with EV shows that this API actually &quot;works&quot;, despite its lack of extensibility, leading to a shorter, easier and faster API.</p>
<p>The main differences from AnyEvent is that function calls are used instead of method calls, and that no named arguments are used.</p>
<p>This makes calls to watcher creation functions really short, which can make a program more readable despite the lack of named parameters. Function calls also allow more static type checking than method calls, so many mistakes are caught at compile-time with this API.</p>
<p>Also, some backends (Perl and EV) are so fast that the method call overhead is very noticeable (with EV it increases the execution time five- to six-fold, with Perl the method call overhead is about a factor of two).</p>
<p>Note that the &quot;AE&quot; API is an alternative to, not the future version of, the AnyEvent API. Both APIs can be used interchangeably and there are no plans to &quot;switch&quot;, so if in doubt, feel free to use the AnyEvent API in new code.</p>
<p>As the AE API is complementary, not everything in the AnyEvent API is available, and you still need to use AnyEvent for the finer stuff. Also, you should not &quot;use AE&quot; directly, &quot;use AnyEvent&quot; will provide the AE namespace.</p>
<p>At the moment, these functions will become slower then their method-call counterparts when using AnyEvent::Strict or AnyEvent::Debug::wrap.</p> <h3>FUNCTIONS</h3>
<p>This section briefly describes the alternative watcher constructors and other functions available inside the &quot;AE&quot; namespace. Semantics are not described here; please refer to the description of the function or method with the same name in the AnyEvent manpage for the details.</p>
<dl> 
<dt>$w = AE::io $fh_or_fd, $watch_write, $cb</dt> 
<dd>Creates an I/O watcher that listens for read events ($watch_write false) or write events ($watch_write is true) on the file handle or file descriptor $fh_or_fd. <p>The callback $cb is invoked as soon and as long as I/O of the type specified by $watch_write) can be done on the file handle/descriptor.</p> <p>Example: wait until STDIN becomes readable.</p>  <pre>  $stdin_ready = AE::io *STDIN, 0, sub { scalar &lt;STDIN&gt; };
    </pre> <p>Example: wait until STDOUT becomes writable and print something.</p>  <pre>  $stdout_ready = AE::io *STDOUT, 1, sub { print STDOUT &quot;woaw\n&quot; };
    </pre> </dd> 
<dt>$w = AE::timer $after, $interval, $cb</dt> 
<dd>Creates a timer watcher that invokes the callback $cb after at least $after second have passed ($after can be negative or 0). <p>If $interval is 0, then the callback will only be invoked once, otherwise it must be a positive number of seconds that specifies the interval between successive invocations of the callback.</p> <p>Example: print &quot;too late&quot; after at least one second has passed.</p>  <pre>  $timer_once = AE::timer 1, 0, sub { print &quot;too late\n&quot; };
    </pre> <p>Example: print &quot;blubb&quot; once a second, starting as soon as possible.</p>  <pre>  $timer_repeated = AE::timer 0, 1, sub { print &quot;blubb\n&quot; };
    </pre> </dd> 
<dt>$w = AE::signal $signame, $cb</dt> 
<dd>Invoke the callback $cb each time one or more occurrences of the named signal $signame are detected.</dd> 
<dt>$w = AE::child $pid, $cb</dt> 
<dd>Invokes the callback $cb when the child with the given $pid exits (or all children, when $pid is zero). <p>The callback will get the actual pid and exit status as arguments.</p> </dd> 
<dt>$w = AE::idle $cb</dt> 
<dd>Invoke the callback $cb each time the event loop is &quot;idle&quot; (has no events outstanding), but do not prevent the event loop from polling for more events.</dd> 
<dt>$cv = AE::cv</dt> 
 
<dt>$cv = AE::cv { BLOCK }</dt> 
<dd>Create a new condition variable. The first form is identical to &quot;AnyEvent-&gt;condvar&quot;, the second form additionally sets the callback (as if the &quot;cb&quot; method is called on the condition variable).</dd> 
<dt>AE::now</dt> 
<dd>Returns the current event loop time (may be cached by the event loop).</dd> 
<dt>AE::now_update</dt> 
<dd>Ensures that the current event loop time is up to date.</dd> 
<dt>AE::time</dt> 
<dd>Return the current time (not cached, always consults a hardware clock).</dd> 
<dt>AE::postpone { BLOCK }</dt> 
<dd>Exactly the same as &quot;AnyEvent:::postpone&quot;.</dd> 
<dt>AE::log $level, $msg[, @args]</dt> 
<dd>Exactly the same as &quot;AnyEvent::log&quot; (or &quot;AnyEvent::Log::log&quot;).</dd>
</dl> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
