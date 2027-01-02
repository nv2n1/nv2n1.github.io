---
title: "Path::Dispatcher::Path(3)"
name: "path-dispatcher-path"
section: "3"
letter: "p"
url: "/docs/linux/man/3-path-dispatcher-path/"
description: "Path::Dispatcher::Path – path and some optional metadata"
---

<p>Path::Dispatcher::Path – path and some optional metadata</p> <h2>VERSION</h2>
<p>version 1.08</p> <h2>SYNOPSIS</h2>
<pre><code>    my $path = Path::Dispatcher::Path-&gt;new(
        path     =&gt; "/REST/Ticket/1",
        metadata =&gt; {
            http_method =&gt; "DELETE",
        },
    );
    $path-&gt;path;                        # /REST/Ticket/1
    $path-&gt;get_metadata("http_method"); # DELETE</code></pre><h2>ATTRIBUTES</h2> <h3>path</h3>
<p>A string representing the path. &quot;Path::Dispatcher::Path&quot; is basically a boxed string. :)</p> <h3>metadata</h3>
<p>A hash representing arbitrary metadata. The Path::Dispatcher::Rule::Metadata rule is designed to match against members of this hash.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Path-Dispatcher&gt; (or bug-Path-Dispatcher@rt.cpan.org &lt;mailto:bug-Path-Dispatcher@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &quot;&lt;sartak at bestpractical.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Shawn M Moore.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
