---
title: "IO::Async::Signal(3)"
name: "io-async-signal"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-signal/"
description: "\"IO::Async::Signal\" – event callback on receipt of a POSIX signal"
---

<p>&quot;IO::Async::Signal&quot; – event callback on receipt of a POSIX signal</p> <h2>SYNOPSIS</h2>
<pre><code>   use IO::Async::Signal;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $signal = IO::Async::Signal-&gt;new(
      name =&gt; "HUP",
      on_receipt =&gt; sub {
          print "I caught SIGHUP\n";
      },
   );
   $loop-&gt;add( $signal );
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Notifier invokes its callback when a particular POSIX signal is received.</p>
<p>Multiple objects can be added to a &quot;Loop&quot; that all watch for the same signal. The callback functions will all be invoked, in no particular order.</p> <h2>EVENTS</h2>
<p>The following events are invoked, either using subclass methods or CODE references in parameters:</p> <h3>on_receipt</h3>
<p>Invoked when the signal is received.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>name =&gt; STRING</h3>
<p>The name of the signal to watch. This should be a bare name like &quot;TERM&quot;. Can only be given at construction time.</p> <h3>on_receipt =&gt; CODE</h3>
<p>CODE reference for the &quot;on_receipt&quot; event.</p>
<p>Once constructed, the &quot;Signal&quot; will need to be added to the &quot;Loop&quot; before it will work.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
