---
title: "HTML::FormHandler::Field::Integer(3)"
name: "html-formhandler-field-integer"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-integer/"
description: "HTML::FormHandler::Field::Integer – validate an integer value"
---

<p>HTML::FormHandler::Field::Integer – validate an integer value</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This accepts a positive or negative integer. Negative integers may be prefixed with a dash. By default a max of eight digits are accepted. Widget type is 'text'.</p>
<p>If form has 'is_html5' flag active it will render &lt;input type=&quot;number&quot; ... /&gt; instead of type=&quot;text&quot;</p>
<p>The 'range_start' and 'range_end' attributes may be used to limit valid numbers.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
