---
title: "MooseX::Runnable::Run(3)"
name: "moosex-runnable-run"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-runnable-run/"
description: "MooseX::Runnable::Run – Run a MooseX::Runnable class as an application"
---

<p>MooseX::Runnable::Run – Run a MooseX::Runnable class as an application</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<p>Write an app:</p><pre><code>   package MyApp;
   use Moose; with 'MooseX::Runnable';
   sub run { say 'Hello, world.'; return 0 } # (UNIX exit code)</code></pre><p>Write a wrapper script, "myapp.pl". With sugar:</p><pre><code>   #!/usr/bin/env perl
   use MooseX::Runnable::Run 'MyApp';</code></pre><p>Or without:</p><pre><code>   #!/usr/bin/env perl
   use MooseX::Runnable::Run;
   run_application 'MyApp', @ARGV;</code></pre><p>Then, run your app:</p><pre><code>   $ ./myapp.pl
   Hello, world.
   $ echo $?
   0</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility module that runs a MooseX::Runnable class with MooseX::Runnable::Invocation.</p> <h2>SEE ALSO</h2>
<p>mx-run, a script that will run MooseX::Runnable apps, saving you valuable seconds!</p>
<p>MooseX::Runnable</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Runnable&gt; (or bug-MooseX-Runnable@rt.cpan.org &lt;mailto:bug-MooseX-Runnable@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jonathan Rockway.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
