---
title: "App::Cmd::Command::commands(3)"
name: "app-cmd-command-commands"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-command-commands/"
description: "App::Cmd::Command::commands – list the application's commands"
---

<p>App::Cmd::Command::commands – list the application's commands</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>DESCRIPTION</h2>
<p>This command will list all of the application commands available and their abstracts.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>execute</h3>
<p>This is the command's primary method and raison d'etre. It prints the application's usage text (if any) followed by a sorted listing of the application's commands and their abstracts.</p>
<p>The commands are printed in sorted groups (created by &quot;sort_commands&quot;); each group is set off by blank lines.</p> <h3>&quot;sort_commands&quot;</h3>
<pre>  my @sorted = $cmd-&gt;sort_commands(@unsorted);
</pre>
<p>This method orders the list of commands into groups which it returns as a list of arrayrefs, and optional group header strings.</p>
<p>By default, the first group is for the &quot;help&quot; and &quot;commands&quot; commands, and all other commands are in the second group.</p>
<p>This method can be overridden by implementing the &quot;commands_groups&quot; method in your application base clase.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
