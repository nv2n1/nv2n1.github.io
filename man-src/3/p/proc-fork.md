---
title: "Proc::Fork(3)"
name: "proc-fork"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-fork/"
description: "Proc::Fork – simple, intuitive interface to the fork() system call"
---

<p>Proc::Fork – simple, intuitive interface to the fork() system call</p> <h2>SYNOPSIS</h2>
<pre><code> use Proc::Fork;
 run_fork {
     child {
         # child code goes here.
     }
     parent {
         my $child_pid = shift;
         # parent code goes here.
         waitpid $child_pid, 0;
     }
     retry {
         my $attempts = shift;
         # what to do if fork() fails:
         # return true to try again, false to abort
         return if $attempts &gt; 5;
         sleep 1, return 1;
     }
     error {
         # Error-handling code goes here
         # (fork() failed and the retry block returned false)
     }
 };</code></pre><h2>DESCRIPTION</h2>
<p>This module provides an intuitive, Perl-ish way to write forking programs by letting you use blocks to illustrate which code section executes in which fork. The code for the parent, child, retry handler and error handler are grouped together in a &quot;fork block&quot;. The clauses may appear in any order, but they must be consecutive (without any other statements in between).</p>
<p>All four clauses need not be specified. If the retry clause is omitted, only one fork will be attempted. If the error clause is omitted the program will die with a simple message if it can't retry. If the parent or child clause is omitted, the respective (parent or child) process will start execution after the final clause. So if one or the other only has to do some simple action, you need only specify that one. For example:</p>

<pre> # spawn off a child process to do some simple processing
 run_fork { child {
     exec '/bin/ls', '-l';
     die &quot;Couldn't exec ls: $!\n&quot;;
 } };
 # Parent will continue execution from here
 # ...
</pre>
<p>If the code in any of the clauses does not die or exit, it will continue execution after the fork block.</p> <h2>INTERFACE</h2>
<p>All of the following functions are exported by default:</p> <h3>run_fork</h3>
<pre> run_fork { ... }
</pre>
<p>Performs the fork operation configured in its block.</p> <h3>child</h3>
<pre> child { ... }
</pre>
<p>Declares the block that should run in the child process.</p> <h3>parent</h3>
<pre> parent { ... }
</pre>
<p>Declares the block that should run in the parent process. The child's PID is passed as an argument to the block.</p> <h3>retry</h3>
<pre> retry { ... }
</pre>
<p>Declares the block that should run in case of an error, ie. if &quot;fork&quot; returned &quot;undef&quot;. If the code returns true, another &quot;fork&quot; is attempted. The number of fork attempts so far is passed as an argument to the block.</p>
<p>This can be used to implement a wait-and-retry logic that may be essential for some applications like daemons.</p>
<p>If a &quot;retry&quot; clause is not used, no retries will be attempted and a fork failure will immediately lead to the &quot;error&quot; clause being called.</p> <h3>error</h3>
<pre> error { ... }
</pre>
<p>Declares the block that should run if there was an error, ie when &quot;fork&quot; returns &quot;undef&quot; and the &quot;retry&quot; clause returns false. The number of forks attempted is passed as an argument to the block.</p>
<p>If an &quot;error&quot; clause is not used, errors will raise an exception using &quot;die&quot;.</p> <h2>EXAMPLES</h2>
<p>The distribution includes the following examples as separate files in the <i>eg/</i> directory:</p> <h3>Simple example with IPC via pipe</h3>
<pre> use strict;
 use Proc::Fork;
 use IO::Pipe;
 my $p = IO::Pipe-&gt;new;
 run_fork {
     parent {
         my $child = shift;
         $p-&gt;reader;
         print while &lt;$p&gt;;
         waitpid $child,0;
     }
     child {
         $p-&gt;writer;
         print $p &quot;Line 1\n&quot;;
         print $p &quot;Line 2\n&quot;;
         exit;
     }
     retry {
         if( $_[0] &lt; 5 ) {
             sleep 1;
             return 1;
         }
         return 0;
     }
     error {
         die &quot;That's all folks\n&quot;;
     }
 };
</pre> <h3>Multi-child example</h3>
<pre> use strict;
 use Proc::Fork;
 use IO::Pipe;
 my $num_children = 5;    # How many children we'll create
 my @children;            # Store connections to them
 $SIG{CHLD} = 'IGNORE';   # Don't worry about reaping zombies
 # Spawn off some children
 for my $num ( 1 .. $num_children ) {
     # Create a pipe for parent-child communication
     my $pipe = IO::Pipe-&gt;new;
     # Child simply echoes data it receives, until EOF
     run_fork { child {
         $pipe-&gt;reader;
         my $data;
         while ( $data = &lt;$pipe&gt; ) {
             chomp $data;
             print STDERR &quot;child $num: [$data]\n&quot;;
         }
         exit;
     } };
     # Parent here
     $pipe-&gt;writer;
     push @children, $pipe;
 }
 # Send some data to the kids
 for ( 1 .. 20 ) {
     # pick a child at random
     my $num = int rand $num_children;
     my $child = $children[$num];
     print $child &quot;Hey there.\n&quot;;
 }
</pre> <h3>Daemon example</h3>
<pre> use strict;
 use Proc::Fork;
 use POSIX;
 # One-stop shopping: fork, die on error, parent process exits.
 run_fork { parent { exit } };
 # Other daemon initialization activities.
 $SIG{INT} = $SIG{TERM} = $SIG{HUP} = $SIG{PIPE} = \&amp;some_signal_handler;
 POSIX::setsid() == -1 and die &quot;Cannot start a new session: $!\n&quot;;
 close $_ for *STDIN, *STDOUT, *STDERR;
 # rest of daemon program follows
</pre> <h3>Forking socket-based network server example</h3>
<pre> use strict;
 use IO::Socket::INET;
 use Proc::Fork;
 $SIG{CHLD} = 'IGNORE';
 my $server = IO::Socket::INET-&gt;new(
     LocalPort =&gt; 7111,
     Type      =&gt; SOCK_STREAM,
     Reuse     =&gt; 1,
     Listen    =&gt; 10,
 ) or die &quot;Couln't start server: $!\n&quot;;
 my $client;
 while ($client = $server-&gt;accept) {
     run_fork { child {
         # Service the socket
         sleep(10);
         print $client &quot;Ooga! &quot;, time % 1000, &quot;\n&quot;;
         exit; # child exits. Parent loops to accept another connection.
     } }
 }
</pre> <h2>AUTHOR</h2>
<p>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</p>
<p>Documentation by Eric J. Roode.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This documentation is copyright (c) 2002 by Eric J. Roode.</p>
<p>This software is copyright (c) 2018 by Aristotle Pagaltzis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
