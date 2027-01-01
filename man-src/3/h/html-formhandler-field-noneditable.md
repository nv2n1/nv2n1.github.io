---
title: "HTML::FormHandler::Field::NonEditable(3)"
name: "html-formhandler-field-noneditable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-noneditable/"
description: "HTML::FormHandler::Field::NonEditable – reset field"
---

<p>HTML::FormHandler::Field::NonEditable – reset field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Another flavor of a display field, but unlike HTML::FormHandler::Field::Display it's intended to be rendered somewhat more like a "real" field, like the 'non-editable' "fields" in Bootstrap.</p><pre><code>   has_field 'source' =&gt; ( type =&gt; 'NonEditable', value =&gt; 'Outsourced' );</code></pre><p>By default uses the 'Span' widget.</p><h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
