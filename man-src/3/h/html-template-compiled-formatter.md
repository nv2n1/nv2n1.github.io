---
title: "HTML::Template::Compiled::Formatter(3)"
name: "html-template-compiled-formatter"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-formatter/"
description: "HTML::Template::Compiled::Formatter – HTC subclass for using a formatter"
---

<p>HTML::Template::Compiled::Formatter – HTC subclass for using a formatter</p> <h2>SYNOPSIS</h2>
<pre><code>    my $formatter = {
        'HTC::Class1' =&gt; {
            fullname =&gt; sub {
                $_[0]-&gt;first . ' ' . $_[0]-&gt;last
            },
            first =&gt; HTC::Class1-&gt;can('first'),
            last =&gt; HTC::Class1-&gt;can('last'),
        },
    };
    my $htc = HTML::Template::Compiled::Formatter-&gt;new(
        path =&gt; 't/templates',
        filename =&gt; 'formatter.htc',
        debug =&gt; 0,
    );
    my $obj = bless ({ first =&gt; 'Abi', last =&gt; 'Gail'}, 'HTC::Class1');
    $htc-&gt;param(
        test =&gt; 23,
        obj =&gt; $obj,
    );
    local $HTML::Template::Compiled::Formatter::formatter = $formatter;
    my $out = $htc-&gt;output;</code></pre>
