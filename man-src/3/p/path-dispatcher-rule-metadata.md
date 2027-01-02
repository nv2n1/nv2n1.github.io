---
title: "Path::Dispatcher::Rule::Metadata(3)"
name: "path-dispatcher-rule-metadata"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-rule-metadata/"
description: "Path::Dispatcher::Rule::Metadata – match path's metadata"
---

<p>Path::Dispatcher::Rule::Metadata – match path's metadata</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $path = Path::Dispatcher::Path-&gt;new(
        path =&gt; '/REST/Ticket'
        metadata =&gt; {
            http_method =&gt; 'POST',
        },
    );
    my $rule = Path::Dispatcher::Rule::Metadata-&gt;new(
        field   =&gt; 'http_method',
        matcher =&gt; Path::Dispatcher::Rule::Eq-&gt;new(string =&gt; 'POST'),
    );
    $rule-&gt;run($path);</code></pre><h2>DESCRIPTION</h2>
<p>Rules of this class match the metadata portion of a path.</p> <h2>ATTRIBUTES</h2> <h3>field</h3>
<p>The metadata field/key name.</p> <h3>matcher</h3>
<p>A Path::Dispatcher::Rule object for matching against the value of the field.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
