---
title: "Parallel::ForkManager::Child(3)"
name: "parallel-forkmanager-child"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parallel-forkmanager-child/"
description: "Parallel::ForkManager::Child – role adopted by forked Parallel::ForkManager processes"
---

<p>Parallel::ForkManager::Child – role adopted by forked Parallel::ForkManager processes</p> <h2>VERSION</h2>
<p>version 2.04</p> <h2>SYNOPSIS</h2>
<pre><code>   use 5.10.0;
   use Parallel::ForkManager;
   my $fm = Parallel::ForkManager-&gt;new;
   say "parent does not consume the child role: ", $fm-&gt;does('Parallel::ForkManager::Child');
   $fm-&gt;start_child(sub{ 
        sleep $_;
        say "but the child does: ", $fm-&gt;does('Parallel::ForkManager::Child');
        say "child $_ says hi!"
   }) for 1..3;</code></pre><h2>DESCRIPTION</h2>
<p>When the parent Parallel::ForkManager object forks a child process, its forked incarnation consumes this role. The role doesn't do much: it changes the returning values of &quot;is_child&quot; and &quot;is_parent&quot; in the way you'd expect, change &quot;start&quot; so that it'd die if called from within the child, and change the implementation of &quot;finish&quot; to potentially send data back to the parent process.</p> <h2>AUTHORS</h2>
<ul> <li>dLux (Szabó, Balázs) &lt;dlux@dlux.hu&gt;</li> <li>Yanick Champoux &lt;yanick@cpan.org&gt;</li> <li>Gabor Szabo &lt;gabor@szabgab.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025, 2015 by Balázs Szabó.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
