---
title: "HTML::FormHandler::Field::Float(3)"
name: "html-formhandler-field-float"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-float/"
description: "HTML::FormHandler::Field::Float – validate a float value"
---

<p>HTML::FormHandler::Field::Float – validate a float value</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This accepts a positive or negative float/integer. Negative numbers may be prefixed with a dash. By default a max of eight digits including 2 precision are accepted. Default decimal symbol is ','. Widget type is 'text'.</p>

<pre>    # For example 1234,12 has size of 6 and precision of 2
    # and separator symbol of ','
    has_field 'test_result' =&gt; (
        type                    =&gt; 'Float',
        size                    =&gt; 8,               # Total size of number including decimal part.
        precision               =&gt; 2,               # Size of the part after decimal symbol.
        decimal_symbol          =&gt; '.',             # Decimal symbol accepted in web page form
        decimal_symbol_for_db   =&gt; '.',             # For inflation. Decimal symbol accepted in DB, which automatically converted to.
        range_start             =&gt; 0,
        range_end               =&gt; 100
    );
</pre> <h3>messages</h3>
<pre>   float_needed
   float_size
   float_precision
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
