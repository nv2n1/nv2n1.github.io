---
title: "App::Cmd::Subdispatch::DashedStyle(3)"
name: "app-cmd-subdispatch-dashedstyle"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cmd-subdispatch-dashedstyle/"
description: "App::Cmd::Subdispatch::DashedStyle – \"app cmd --subcmd\" style subdispatching"
---

<p>App::Cmd::Subdispatch::DashedStyle – &quot;app cmd --subcmd&quot; style subdispatching</p> <h2>VERSION</h2>
<p>version 0.340</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>get_command</h3>
<pre>  my ($subcommand, $opt, $args) = $subdispatch-&gt;get_command(@args)
</pre>
<p>A version of get_command that chooses commands as options in the following style:</p>

<pre>  mytool mycommand --mysubcommand
</pre> <h3>opt_spec</h3>
<p>A version of &quot;opt_spec&quot; that calculates the getopt specification from the subcommands.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
