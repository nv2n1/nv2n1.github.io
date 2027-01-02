---
title: "Path::Dispatcher::Rule(3)"
name: "path-dispatcher-rule"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule/"
description: "Path::Dispatcher::Rule – predicate and codeblock"
---

<p>Path::Dispatcher::Rule – predicate and codeblock</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $rule = Path::Dispatcher::Rule::Regex-&gt;new(
        regex =&gt; qr/^quit/,
        block =&gt; sub { die "Program terminated by user.\n" },
    );
    $rule-&gt;match("die"); # undef, because "die" !~ /^quit/
    my $match = $rule-&gt;match("quit"); # creates a Path::Dispatcher::Match
    $match-&gt;run; # exits the program</code></pre><h2>DESCRIPTION</h2>
<p>A rule has a predicate and an optional codeblock. Rules can be matched (which checks the predicate against the path) and they can be ran (which invokes the codeblock).</p>
<p>This class is not meant to be instantiated directly, because there is no predicate matching function. Instead use one of the subclasses such as Path::Dispatcher::Rule::Tokens.</p> <h2>ATTRIBUTES</h2> <h3>block</h3>
<p>An optional block of code to be run. Please use the &quot;run&quot; method instead of invoking this attribute directly.</p> <h3>prefix</h3>
<p>A boolean indicating whether this rule can match a prefix of a path. If false, then the predicate must match the entire path. One use-case is that you may want a catch-all rule that matches anything beginning with the token &quot;ticket&quot;. The unmatched, latter part of the path will be available in the match object.</p> <h2>METHODS</h2> <h3>match path -&gt; match</h3>
<p>Takes a path and returns a Path::Dispatcher::Match object if it matched the predicate, otherwise &quot;undef&quot;. The match object contains information about the match, such as the results (e.g. for regex, a list of the captured variables), the &quot;leftover&quot; path if &quot;prefix&quot; matching was used, etc.</p> <h3>run</h3>
<p>Runs the rule's codeblock. If none is present, it throws an exception.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
