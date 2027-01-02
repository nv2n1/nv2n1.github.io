---
title: "IO::Async::Loop::Poll(3)"
name: "io-async-loop-poll"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-async-loop-poll/"
description: "\"IO::Async::Loop::Poll\" – use \"IO::Async\" with \"poll(2)\""
---

<p>&quot;IO::Async::Loop::Poll&quot; – use &quot;IO::Async&quot; with &quot;<a href="/docs/linux/man/2-poll/">poll</a>(2)&quot;</p> <h2>SYNOPSIS</h2>
<p>Normally an instance of this class would not be directly constructed by a program. It may however, be useful for runinng IO::Async with an existing program already using an "IO::Poll" object.</p><pre><code>   use IO::Poll;
   use IO::Async::Loop::Poll;
   my $poll = IO::Poll-&gt;new;
   my $loop = IO::Async::Loop::Poll-&gt;new( poll =&gt; $poll );
   $loop-&gt;add( ... );
   while(1) {
      my $timeout = ...
      my $ret = $poll-&gt;poll( $timeout );
      $loop-&gt;post_poll;
   }</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of IO::Async::Loop uses the <a href="/docs/linux/man/2-poll/">poll</a>(2) system call to perform read-ready and write-ready tests.</p>
<p>By default, this loop will use the underlying poll() system call directly, bypassing the usual IO::Poll object wrapper around it because of a number of bugs and design flaws in that class; namely</p>
<ul> <li>&lt;https://rt.cpan.org/Ticket/Display.html?id=93107&gt; - IO::Poll relies on stable stringification of IO handles</li> <li>&lt;https://rt.cpan.org/Ticket/Display.html?id=25049&gt; - IO::Poll-&gt;<b>poll()</b> with no handles always returns immediately</li>
</ul>
<p>However, to integrate with existing code that uses an &quot;IO::Poll&quot; object, a &quot;post_poll&quot; can be called immediately after the &quot;poll&quot; method that &quot;IO::Poll&quot; object. The appropriate mask bits are maintained on the &quot;IO::Poll&quot; object when notifiers are added or removed from the loop, or when they change their &quot;want_*&quot; status. The &quot;post_poll&quot; method inspects the result bits and invokes the &quot;on_read_ready&quot; or &quot;on_write_ready&quot; methods on the notifiers.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $loop = IO::Async::Loop::Poll-&gt;new( %args );
</pre>
<p>This function returns a new instance of a &quot;IO::Async::Loop::Poll&quot; object. It takes the following named arguments:</p>
<dl> 
<dt>&quot;poll&quot;</dt> 
<dd>The &quot;IO::Poll&quot; object to use for notification. Optional; if a value is not given, the underlying IO::Poll::_poll() function is invoked directly, outside of the object wrapping.</dd>
</dl> <h2>METHODS</h2> <h3>post_poll</h3>
<pre>   $count = $loop-&gt;post_poll;
</pre>
<p>This method checks the returned event list from a &quot;IO::Poll::poll&quot; call, and calls any of the notification methods or callbacks that are appropriate. It returns the total number of callbacks that were invoked; that is, the total number of &quot;on_read_ready&quot; and &quot;on_write_ready&quot; callbacks for &quot;watch_io&quot;, and &quot;watch_time&quot; event callbacks.</p> <h3>loop_once</h3>
<pre>   $count = $loop-&gt;loop_once( $timeout );
</pre>
<p>This method calls the &quot;poll&quot; method on the stored &quot;IO::Poll&quot; object, passing in the value of $timeout, and then runs the &quot;post_poll&quot; method on itself. It returns the total number of callbacks invoked by the &quot;post_poll&quot; method, or &quot;undef&quot; if the underlying &quot;poll&quot; method returned an error.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
