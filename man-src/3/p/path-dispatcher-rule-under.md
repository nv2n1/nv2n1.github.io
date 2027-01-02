---
title: "Path::Dispatcher::Rule::Under(3)"
name: "path-dispatcher-rule-under"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-under/"
description: "Path::Dispatcher::Rule::Under – rules under a predicate"
---

<p>Path::Dispatcher::Rule::Under – rules under a predicate</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $ticket = Path::Dispatcher::Rule::Tokens-&gt;new(
        tokens =&gt; [ 'ticket' ],
        prefix =&gt; 1,
    );
    my $create = Path::Dispatcher::Rule::Tokens-&gt;new(
        tokens =&gt; [ 'create' ],
        block  =&gt; sub { create_ticket() },
    );
    my $delete = Path::Dispatcher::Rule::Tokens-&gt;new(
        tokens =&gt; [ 'delete', qr/^\d+$/ ],
        block  =&gt; sub { delete_ticket(shift-&gt;pos(2)) },
    );
    my $rule = Path::Dispatcher::Rule::Under-&gt;new(
        predicate =&gt; $ticket,
        rules     =&gt; [ $create, $delete ],
    );
    $rule-&gt;match("ticket create");
    $rule-&gt;match("ticket delete 3");</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class have two-phase matching: if the predicate is matched, then the contained rules are matched. The benefit of this is less repetition of the predicate, both in terms of code and in matching it.</p> <h2>ATTRIBUTES</h2> <h3>predicate</h3>
<p>A rule (which <i>must</i> match prefixes) whose match determines whether the contained rules are considered. The leftover path of the predicate is used as the path for the contained rules.</p> <h3>rules</h3>
<p>A list of rules that will be try to be matched only if the predicate is matched.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
