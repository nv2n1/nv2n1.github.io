---
title: "HTML::FormHandler::Render::Util(3)"
name: "html-formhandler-render-util"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-render-util/"
description: "HTML::FormHandler::Render::Util – rendering utility"
---

<p>HTML::FormHandler::Render::Util – rendering utility</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>The 'process_attrs' takes a hashref and creates an attribute string for constructing HTML.</p><pre><code>    my $attrs =&gt; {
        some_attr =&gt; 1,
        placeholder =&gt; 'Enter email...",
        class =&gt; ['help', 'special'],
    };
    my $string = process_attrs($attrs);</code></pre><p>...will produce:</p><pre><code>    ' some_attr="1" placeholder="Enter email..." class="help special"'
If an arrayref is empty, it will be skipped. For a hash key of 'javascript' only the value will be appended (without '$key=""');</code></pre><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
