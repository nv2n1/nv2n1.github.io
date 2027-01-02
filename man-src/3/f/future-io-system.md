---
title: "Future::IO::System(3)"
name: "future-io-system"
section: "3"
letter: "f"
url: "/docs/linux/man/3-future-io-system/"
description: "\"Future::IO::System\" – \"system()\"-like methods for Future::IO"
---

<p>&quot;Future::IO::System&quot; – &quot;system()&quot;-like methods for Future::IO</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::IO;
   use Future::IO::System;
   my $f = Future::IO::System-&gt;system( "cmd", "args go", "here" );
   # $f will become done when the command completes
   my $f = Future::IO::System-&gt;system_out( "cmd", "-v" );
   my ( $status, $out ) = $f-&gt;get;
   # $status will contain the exit code and $out will contain what it wrote
   # to STDOUT</code></pre><h2>DESCRIPTION</h2>
<p>This package contains a selection of methods that behave like the core system() and related functions, running asynchronously via Future::IO.</p>
<p>In particular, the &quot;system&quot; behaves somewhat like CORE::system() and &quot;system_out&quot; behaves somewhat like <b>qx()</b>.</p> <h3>Portability</h3>
<p>In order for this module to work at all, the underlying &quot;Future::IO&quot; implementation must support the &quot;waitpid&quot; in Future::IO method. The default minimal implementation included with the module does not, but most of the additional implementations from CPAN will.</p>
<p>In addition, the operation of this module uses techniques that only really work on full POSIX systems (such as Linux, Mac OS X, the various BSDs, etc). It is unlikely to work in places like MSWin32.</p> <h2>METHODS</h2> <h3>run</h3>
<pre>   ( $exitcode, ... ) = await Future::IO::System-&gt;run(
      argv =&gt; [ $path, @args ],
      ...
   );
</pre>
<p><i>Since version 0.12.</i></p>
<p>Runs the given $path with the given @args as a sub-process, optionally with some additional filehandles set up as determined by the other arguments. The returned Future will yield the waitpid() exit code from the process when it terminates, and optionally the bytes read from the other filehandles that were set up.</p>
<p>Takes the following named arguments</p>
<dl> 
<dt>argv =&gt; ARRAY</dt> 
<dd>An array reference containing the path and arguments to pass to exec() in the child process.</dd> 
<dt>in =&gt; STRING</dt> 
<dd>If defined, create a pipe and assign the reading end to the child process's STDIN filehandle. The given string will then be written to the pipe, after which the pipe will be closed.</dd> 
<dt>want_out =&gt; BOOL</dt> 
<dd>If true, create a pipe and assign the writing end to the child process's STDOUT filehandle. The returned future will additionally contain all the bytes read from it until EOF.</dd> 
<dt>want_err =&gt; BOOL</dt> 
<dd>If true, create a pipe and assign the writing end to the child process's STDERR filehandle. The returned future will additionally contain all the bytes read from it until EOF.</dd>
</dl>
<p>The remaining methods in this class are simplified wrappers of this one.</p> <h3>system</h3>
<pre>   $exitcode = await Future::IO::System-&gt;system( $path, @args );
</pre>
<p><i>Since version 0.12.</i></p>
<p>Runs the given $path with the given @args as a sub-process with no extra filehandles.</p> <h3>system_out</h3>
<pre>   ( $exitcode, $out ) = await Future::IO::System-&gt;system_out( $path, @args );
</pre>
<p><i>Since version 0.12.</i></p>
<p>Runs the given $path with the given @args as a sub-process with a new pipe as its STDOUT filehandle. The returned Future will additionally yield the bytes read from the STDOUT pipe.</p> <h2>TODO</h2>
<ul> <li>Add some OS portability guard warnings when loading the module on platforms not known to support it.</li> <li>Consider what other features of modules like IPC::Run or IO::Async::Process to support here. Try not to go overboard.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
