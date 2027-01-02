---
title: "MooseX::Runnable::Util::ArgParser(3)"
name: "moosex-runnable-util-argparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-runnable-util-argparser/"
description: "MooseX::Runnable::Util::ArgParser – parse @ARGV for \"mx-run\""
---

<p>MooseX::Runnable::Util::ArgParser – parse @ARGV for &quot;mx-run&quot;</p> <h2>VERSION</h2>
<p>version 0.10</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parser = MooseX::Runnable::Util::ArgParser-&gt;new(
        argv =&gt; \@ARGV,
    );
    $parser-&gt;class_name;
    $parser-&gt;modules;
    $parser-&gt;include_paths;
    $parser-&gt;plugins;
    $parser-&gt;is_help;
    $parser-&gt;app_args;</code></pre><h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Runnable&gt; (or bug-MooseX-Runnable@rt.cpan.org &lt;mailto:bug-MooseX-Runnable@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Jonathan Rockway.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
