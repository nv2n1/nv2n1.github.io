---
title: "Path::Dispatcher::Rule::Tokens(3)"
name: "path-dispatcher-rule-tokens"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-tokens/"
description: "Path::Dispatcher::Rule::Tokens – predicate is a list of tokens"
---

<p>Path::Dispatcher::Rule::Tokens – predicate is a list of tokens</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rule = Path::Dispatcher::Rule::Tokens-&gt;new(
        tokens    =&gt; [ "comment", "show", qr/^\d+$/ ],
        delimiter =&gt; '/',
        block     =&gt; sub { display_comment(shift-&gt;pos(3)) },
    );
    $rule-&gt;match("/comment/show/25");</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class use a list of tokens to match the path.</p> <h2>ATTRIBUTES</h2> <h3>tokens</h3>
<p>Each token can be a literal string, a regular expression, or a list of either (which are taken to mean alternations). For example, the tokens:</p>

<pre>    [ 'ticket', [ 'show', 'display' ], [ qr/^\d+$/, qr/^#\w{3}/ ] ]
</pre>
<p>first matches &quot;ticket&quot;. Then, the next token must be &quot;show&quot; or &quot;display&quot;. The final token must be a number or a pound sign followed by three word characters.</p>
<p>The results are the tokens in the original string, as they were matched. If you have three tokens, then &quot;match-&gt;pos(1)&quot; will be the string's first token (&quot;ticket&quot;), &quot;match-&gt;pos(2)&quot; its second (&quot;display&quot;), and &quot;match-&gt;pos(3)&quot; its third (&quot;#AAA&quot;).</p>
<p>Capture groups inside a regex token are completely ignored.</p> <h3>delimiter</h3>
<p>A string that is used to tokenize the path. The delimiter must be a string because prefix matches use &quot;join&quot; on unmatched tokens to return the leftover path. In the future this may be extended to support having a regex delimiter.</p>
<p>The default is a space, but if you're matching URLs you probably want to change this to a slash.</p> <h3>case_sensitive</h3>
<p>Decide whether the rule matching is case sensitive. Default is 1, case sensitive matching.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
