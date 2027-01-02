---
title: "Proc::Background::Unix(3)"
name: "proc-background-unix"
section: "3"
letter: "p"
url: "/docs/linux/man/3-proc-background-unix/"
description: "Proc::Background::Unix – Unix-specific implementation of process create/wait/kill"
---

<p>Proc::Background::Unix – Unix-specific implementation of process create/wait/kill</p> <h2>DESCRIPTION</h2>
<p>This module does not have a public interface. Use Proc::Background.</p> <h2>IMPLEMENTATION</h2> <h3>Command vs. Exec</h3>
<p>Unix systems start a new process by creating a mirror of the current process (&quot;fork&quot;) and then having it alter its own state to prepare for the new program, and then calling &quot;exec&quot; to replace the running code with code loaded from a new file. However, there is a second common method where the user wants to specify a command line string as they would type it in their shell. In this case, the actual program being executed is the shell, and the command line is given as one element of its argument list.</p>
<p>Perl already supports both methods, such that if you pass one string to &quot;exec&quot; containing shell characters, it calls the shell, and if you pass multiple arguments, it directly invokes &quot;exec&quot;.</p>
<p>This module mostly just lets Perl's &quot;exec&quot; do its job, but also checks for the existence of the executable first, to make errors easier to catch. This check is skipped if there is a single-string command line.</p>
<p>Unix lets you run a different executable than what is listed in the first argument. (this feature lets one Unix executable behave as multiple different programs depending on what name it sees in the first argument) You can use that feature by passing separate options of &quot;exe&quot; and &quot;command&quot; to this module's constructor instead of a simple argument list. But, you can't mix a &quot;exe&quot; option with a shell-interpreted command line string.</p> <h3>Errors during Exec</h3>
<p>If the &quot;autodie&quot; option is enabled, and the system supports &quot;FD_CLOEXEC&quot;, this module uses a trick where the forked child relays any errors through a pipe so that the parent can throw and handle the exception directly instead of creating a child process that is dead-on-arrival with the error on STDERR.</p> <h2>AUTHORS</h2>
<ul> <li>Blair Zajac &lt;blair@orcaware.com&gt;</li> <li>Michael Conrad &lt;mike@nrdvana.net&gt;</li>
</ul> <h2>VERSION</h2>
<p>version 1.32</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Michael Conrad, (C) 1998-2009 by Blair Zajac.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
