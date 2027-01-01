---
title: "AnyEvent::Debug(3)"
name: "anyevent-debug"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-debug/"
description: "AnyEvent::Debug – debugging utilities for AnyEvent"
---

<p>AnyEvent::Debug – debugging utilities for AnyEvent</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::Debug;
   # create an interactive shell into the program
   my $shell = AnyEvent::Debug::shell "unix/", "/home/schmorp/myshell";
   # then on the shell: "socat readline /home/schmorp/myshell"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides functionality hopefully useful for debugging.</p>
<p>At the moment, &quot;only&quot; an interactive shell is implemented. This shell allows you to interactively &quot;telnet into&quot; your program and execute Perl code, e.g. to look at global variables.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$shell = AnyEvent::Debug::shell $host, $service</dt> 
<dd>This function binds on the given host and service port and returns a shell object, which determines the lifetime of the shell. Any number of connections are accepted on the port, and they will give you a very primitive shell that simply executes every line you enter. <p>All commands will be executed &quot;blockingly&quot; with the socket &quot;select&quot;ed for output. For a less &quot;blocking&quot; interface see Coro::Debug.</p> <p>The commands will be executed in the &quot;AnyEvent::Debug::shell&quot; package, which currently has &quot;help&quot; and a few other commands, and can be freely modified by all shells. Code is evaluated under &quot;use strict 'subs'&quot;.</p> <p>Every shell has a logging context ($LOGGER) that is attached to $AnyEvent::Log::COLLECT), which is especially useful to gether debug and trace messages.</p> <p>As a general programming guide, consider the beneficial aspects of using more global (&quot;our&quot;) variables than local ones (&quot;my&quot;) in package scope: Earlier all my modules tended to hide internal variables inside &quot;my&quot; variables, so users couldn't accidentally access them. Having interactive access to your programs changed that: having internal variables still in the global scope means you can debug them easier.</p> <p>As no authentication is done, in most cases it is best not to use a TCP port, but a unix domain socket, which can be put wherever you can access it, but not others:</p>  <pre>   our $SHELL = AnyEvent::Debug::shell &quot;unix/&quot;, &quot;/home/schmorp/shell&quot;;
    </pre> <p>Then you can use a tool to connect to the shell, such as the ever versatile &quot;socat&quot;, which in addition can give you readline support:</p>  <pre>   socat readline /home/schmorp/shell
   # or:
   cd /home/schmorp; socat readline unix:shell
    </pre> <p>Socat can even give you a persistent history:</p>  <pre>   socat readline,history=.anyevent-history unix:shell
    </pre> <p>Binding on 127.0.0.1 (or &quot;::1&quot;) might be a less secure but still not totally insecure (on single-user machines) alternative to let you use other tools, such as telnet:</p>  <pre>   our $SHELL = AnyEvent::Debug::shell &quot;127.1&quot;, &quot;1357&quot;;
    </pre> <p>And then:</p>  <pre>   telnet localhost 1357
    </pre> </dd> 
<dt>AnyEvent::Debug::wrap [$level]</dt> 
<dd>Sets the instrumenting/wrapping level of all watchers that are being created after this call. If no $level has been specified, then it toggles between 0 and 1. <p>The default wrap level is 0, or whatever $ENV{PERL_ANYEVENT_DEBUG_WRAP} specifies.</p> <p>A level of 0 disables wrapping, i.e. AnyEvent works normally, and in its most efficient mode.</p> <p>A level of 1 or higher enables wrapping, which replaces all watchers by AnyEvent::Debug::Wrapped objects, stores the location where a watcher was created and wraps the callback to log all invocations at &quot;trace&quot; loglevel if tracing is enabled fore the watcher. The initial state of tracing when creating a watcher is taken from the global variable $AnyEvent:Debug::TRACE. The default value of that variable is 1, but it can make sense to set it to 0 and then do &quot;local $AnyEvent::Debug::TRACE = 1&quot; in a block where you create &quot;interesting&quot; watchers. Tracing can also be enabled and disabled later by calling the watcher's &quot;trace&quot; method.</p> <p>The wrapper will also count how many times the callback was invoked and will record up to ten runtime errors with corresponding backtraces. It will also log runtime errors at &quot;error&quot; loglevel.</p> <p>To see the trace messages, you can invoke your program with &quot;PERL_ANYEVENT_VERBOSE=9&quot;, or you can use AnyEvent::Log to divert the trace messages in any way you like (the EXAMPLES section in AnyEvent::Log has some examples).</p> <p>A level of 2 does everything that level 1 does, but also stores a full backtrace of the location the watcher was created, which slows down watcher creation considerably.</p> <p>Every wrapped watcher will be linked into %AnyEvent::Debug::Wrapped, with its address as key. The &quot;wl&quot; command in the debug shell can be used to list watchers.</p> <p>Instrumenting can increase the size of each watcher multiple times, and, especially when backtraces are involved, also slows down watcher creation a lot.</p> <p>Also, enabling and disabling instrumentation will not recover the full performance that you had before wrapping (the AE::xxx functions will stay slower, for example).</p> <p>If you are developing your program, also consider using AnyEvent::Strict to check for common mistakes.</p> </dd> 
<dt>AnyEvent::Debug::path2mod $path</dt> 
<dd>Tries to replace a path (e.g. the file name returned by caller) by a module name. Returns the path unchanged if it fails. <p>Example:</p>  <pre>   print AnyEvent::Debug::path2mod &quot;/usr/lib/perl5/AnyEvent/Debug.pm&quot;;
   # might print &quot;AnyEvent::Debug&quot;
    </pre> </dd> 
<dt>AnyEvent::Debug::cb2str $cb</dt> 
<dd>Using various gambits, tries to convert a callback (e.g. a code reference) into a more useful string. <p>Very useful if you debug a program and have some callback, but you want to know where in the program the callback is actually defined.</p> </dd> 
<dt>AnyEvent::Debug::backtrace [$skip]</dt> 
<dd>Creates a backtrace (actually an AnyEvent::Debug::Backtrace object that you can stringify), not unlike the Carp module would. Unlike the Carp module it resolves some references (such as callbacks) to more user-friendly strings, has a more succinct output format and most importantly: doesn't leak memory like hell. <p>The reason it creates an object is to save time, as formatting can be done at a later time. Still, creating a backtrace is a relatively slow operation.</p> </dd>
</dl> <h2>THE AnyEvent::Debug::Wrapped CLASS</h2>
<p>All watchers created while the wrap level is non-zero will be wrapped inside an AnyEvent::Debug::Wrapped object. The address of the wrapped watcher will become its ID - every watcher will be stored in $AnyEvent::Debug::Wrapped{$id}.</p>
<p>These wrapper objects can be stringified and have some methods defined on them.</p>
<p>For debugging, of course, it can be helpful to look into these objects, which is why this is documented here, but this might change at any time in future versions.</p>
<p>Each object is a relatively standard hash with the following members:</p>

<pre>   type   =&gt; name of the method used to create the watcher (e.g. C&lt;io&gt;, C&lt;timer&gt;).
   w      =&gt; the actual watcher
   rfile  =&gt; reference to the filename of the file the watcher was created in
   line   =&gt; line number where it was created
   sub    =&gt; function name (or a special string) which created the watcher
   cur    =&gt; if created inside another watcher callback, this is the string rep of the other watcher
   now    =&gt; the timestamp (AE::now) when the watcher was created
   arg    =&gt; the arguments used to create the watcher (sans C&lt;cb&gt;)
   cb     =&gt; the original callback used to create the watcher
   called =&gt; the number of times the callback was called
</pre>
<p>Each object supports the following mehtods (warning: these are only available on wrapped watchers, so are best for interactive use via the debug shell).</p>
<dl> 
<dt>$w-&gt;id</dt> 
<dd>Returns the numerical id of the watcher, as used in the debug shell.</dd> 
<dt>$w-&gt;verbose</dt> 
<dd>Returns a multiline textual description of the watcher, including the first ten exceptions caught while executing the callback.</dd> 
<dt>$w-&gt;trace ($on)</dt> 
<dd>Enables ($on is true) or disables ($on is false) tracing on this watcher. <p>To get tracing messages, both the global logging settings must have trace messages enabled for the context &quot;AnyEvent::Debug&quot; and tracing must be enabled for the wrapped watcher.</p> <p>To enable trace messages globally, the simplest way is to start the program with &quot;PERL_ANYEVENT_VERBOSE=9&quot; in the environment.</p> <p>Tracing for each individual watcher is enabled by default (unless $AnyEvent::Debug::TRACE has been set to false).</p> </dd>
</dl> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://anyevent.schmorp.de
</pre>
