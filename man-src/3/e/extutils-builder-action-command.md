---
title: "ExtUtils::Builder::Action::Command(3)"
name: "extutils-builder-action-command"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-builder-action-command/"
description: "ExtUtils::Builder::Action::Command – An action object for external commands"
---

<p>ExtUtils::Builder::Action::Command – An action object for external commands</p> <h2>VERSION</h2>
<p>version 0.020</p> <h2>SYNOPSIS</h2>
<pre><code> my @cmd = qw/echo Hello World!/;
 my $action = ExtUtils::Builder::Action::Command-&gt;new(command =&gt; \@cmd);
 $action-&gt;execute;
 say "Executed: ", join ' ', @{$_} for $action-&gt;to_command;</code></pre><h2>DESCRIPTION</h2>
<p>This is a primitive action object wrapping an external command. The easiest way to use it is to serialize it to command, though it doesn't mind being executed right away. For more information on actions, see ExtUtils::Builder::Action.</p> <h2>ATTRIBUTES</h2> <h3>command</h3>
<p>This is the command that should be run, represented as an array ref.</p> <h2>AUTHOR</h2>
<p>Leon Timmermans &lt;fawaka@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Leon Timmermans.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
