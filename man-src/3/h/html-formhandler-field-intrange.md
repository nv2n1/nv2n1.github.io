---
title: "HTML::FormHandler::Field::IntRange(3)"
name: "html-formhandler-field-intrange"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-intrange/"
description: "HTML::FormHandler::Field::IntRange – integer range in select list"
---

<p>HTML::FormHandler::Field::IntRange – integer range in select list</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This field generates a select list of numbers from 1 to 10. Override the range_start and range_end for a select list with a different range.</p>

<pre>   has_field 'age' =&gt; ( type =&gt; 'IntRange',
               range_start =&gt; 0, range_end =&gt; 100 );
</pre>
<p>Widget type is 'select'.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
