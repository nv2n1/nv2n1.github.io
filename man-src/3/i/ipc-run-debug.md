---
title: "IPC::Run::Debug(3)"
name: "ipc-run-debug"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run-debug/"
description: "IPC::Run::Debug – debugging routines for IPC::Run"
---

<p>IPC::Run::Debug – debugging routines for IPC::Run</p> <h2>SYNOPSIS</h2>
<pre><code>   ##
   ## Environment variable usage
   ##
   ## To force debugging off and shave a bit of CPU and memory
   ## by compile-time optimizing away all debugging code in IPC::Run
   ## (debug =&gt; ...) options to IPC::Run will be ignored.
   export IPCRUNDEBUG=none
   ## To force debugging on (levels are from 0..10)
   export IPCRUNDEBUG=basic
   ## Leave unset or set to "" to compile in debugging support and
   ## allow runtime control of it using the debug option.</code></pre><h2>DESCRIPTION</h2>
<p>Controls IPC::Run debugging. Debugging levels are now set by using words, but the numbers shown are still supported for backwards compatibility:</p>

<pre>   0  none         disabled (special, see below)
   1  basic        what's running
   2  data         what's being sent/received
   3  details      what's going on in more detail
   4  gory         way too much detail for most uses
   10 all          use this when submitting bug reports
      noopts       optimizations forbidden due to inherited STDIN
</pre>
<p>The &quot;none&quot; level is special when the environment variable IPCRUNDEBUG is set to this the first time IPC::Run::Debug is loaded: it prevents the debugging code from being compiled in to the remaining IPC::Run modules, saving a bit of cpu.</p>
<p>To do this in a script, here's a way that allows it to be overridden:</p>

<pre>   BEGIN {
      unless ( defined $ENV{IPCRUNDEBUG} ) {
         eval 'local $ENV{IPCRUNDEBUG} = &quot;none&quot;; require IPC::Run::Debug'
            or die $@;
      }
   }
</pre>
<p>This should force IPC::Run to not be debuggable unless somebody sets the IPCRUNDEBUG flag; modify this formula to grep @ARGV if need be:</p>

<pre>   BEGIN {
      unless ( grep /^--debug/, @ARGV ) {
         eval 'local $ENV{IPCRUNDEBUG} = &quot;none&quot;; require IPC::Run::Debug'
            or die $@;
      }
   }
</pre>
<p>Both of those are untested.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;, with numerous suggestions by p5p.</p>
