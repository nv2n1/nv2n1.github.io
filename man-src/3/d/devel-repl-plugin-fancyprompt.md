---
title: "Devel::REPL::Plugin::FancyPrompt(3)"
name: "devel-repl-plugin-fancyprompt"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-repl-plugin-fancyprompt/"
description: "Devel::REPL::Plugin::FancyPrompt – Facilitate user-defined prompts"
---

<p>Devel::REPL::Plugin::FancyPrompt – Facilitate user-defined prompts</p> <h2>VERSION</h2>
<p>version 1.003029</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::REPL;
    my $repl = Devel::REPL-&gt;new;
    $repl-&gt;load_plugin('MultiLine::PPI'); # for indent depth
    $repl-&gt;load_plugin('Packages');       # for current package
    $repl-&gt;load_plugin('FancyPrompt');
    $repl-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>FancyPrompt helps you write your own prompts. The default fancy prompt resembles &quot;irb&quot;'s default prompt. The default &quot;fancy_prompt&quot; looks like this:</p>

<pre>    re.pl(main):001:0&gt; 2 + 2
    4
</pre>
<p>&quot;re.pl&quot; is a constant. &quot;main&quot; is the current package. The first number is how many lines have been read so far. The second number (only if you have a &quot;MultiLine&quot; plugin) is how deep you are; intuitively, your indent level. This default can be implemented with:</p>

<pre>    $_REPL-&gt;fancy_prompt(sub {
      my $self = shift;
      sprintf 're.pl(%s):%03d%s&gt; ',
              $self-&gt;can('current_package') ? $self-&gt;current_package : 'main',
              $self-&gt;lines_read,
              $self-&gt;can('line_depth') ? ':' . $self-&gt;line_depth : '';
    });
</pre>
<p>&quot;current_package&quot; is provided by Devel::REPL::Plugin::Packages (which tracks the current package). &quot;line_depth&quot; is provided by a &quot;MultiLine&quot; plugin (probably &quot;MultiLine::PPI&quot;).</p>
<p>You may also set a &quot;fancy_continuation_prompt&quot;. The default is very similar to &quot;fancy_prompt&quot;'s default (except &quot;*&quot; instead of &quot;&gt;&quot;).</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Devel-REPL&gt; (or bug-Devel-REPL@rt.cpan.org &lt;mailto:bug-Devel-REPL@rt.cpan.org&gt;).</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#devel&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#devel-repl&gt;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at gmail dot com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007 by Shawn M Moore</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
