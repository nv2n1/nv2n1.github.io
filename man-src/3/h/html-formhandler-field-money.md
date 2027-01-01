---
title: "HTML::FormHandler::Field::Money(3)"
name: "html-formhandler-field-money"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-money/"
description: "HTML::FormHandler::Field::Money – US currency-like values"
---

<p>HTML::FormHandler::Field::Money – US currency-like values</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>Validates that a positive or negative real value is entered. Formatted with two decimal places.</p>
<p>Uses a period for the decimal point. Widget type is 'text'.</p>
<p>If form has 'is_html5' flag active it will render &lt;input type=&quot;number&quot; ... /&gt; instead of type=&quot;text&quot;</p> <h2>ATTRIBUTES</h2> <h3></h3>
<dl> 
<dt>currency_symbol</dt> 
<dd>Currency symbol to remove from start of input if found, default is dollar &quot;$&quot;.</dd> 
<dt>allow_commas</dt> 
<dd>Allow commas in input for digit grouping? Digits are grouped into groups of 3, for example &quot;1,000,000,000&quot;. Defaults to <i>false</i>.</dd>
</dl> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
