---
title: "HTML::Template::Compiled::Parser(3)"
name: "html-template-compiled-parser"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-template-compiled-parser/"
description: "HTML::Template::Compiled::Parser – Parser module for HTML::Template::Compiled"
---

<p>HTML::Template::Compiled::Parser – Parser module for HTML::Template::Compiled</p> <h2>SYNOPSIS</h2>
<p>This module is used internally by HTML::Template::Compiled. The API is not fixed (yet), so this is just for understanding at the moment.</p><pre><code>    my $parser = HTML::Template::Compiled::Parser-&gt;new(
        tagstyle =&gt; [
            # -name deactivates style
            # +name activates style
            qw(-classic -comment +asp +php),
            # define own regexes
            # e.g. for tags like
            # {{if foo}}{{var bar}}{{/if foo}}
            [
            qr({{), start of opening tag
            qr(}}), # end of opening tag
            qr({{/), # start of closing tag
            qr(}}), # end of closing tag
            ],
        ],
    );</code></pre><h2>AUTHOR</h2>
<p>Tina Mueller</p>
