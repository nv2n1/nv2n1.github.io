---
title: "HTML::FormHandler::Field::DateTime(3)"
name: "html-formhandler-field-datetime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-datetime/"
description: "HTML::FormHandler::Field::DateTime – compound DateTime field"
---

<p>HTML::FormHandler::Field::DateTime – compound DateTime field</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>DESCRIPTION</h2>
<p>This is a compound field that requires you to define the subfields for month/day/year/hour/minute. Widget type is 'compound'.</p>
<p>If you want to use drop-down select boxes for your DateTime, you can select fields like:</p>

<pre>    has_field 'my_date' =&gt; ( type =&gt; 'DateTime' );
    has_field 'my_date.month' =&gt; ( type =&gt; 'Month' );
    has_field 'my_date.day' =&gt; ( type =&gt; 'MonthDay' );
    has_field 'my_date.year' =&gt; ( type =&gt; 'Year' );
    has_field 'my_date.hour' =&gt; ( type =&gt; 'Hour' );
    has_field 'my_date.minute' =&gt; ( type =&gt; 'Minute' );
</pre>
<p>If you want simple input fields:</p>

<pre>    has_field 'my_date' =&gt; ( type =&gt; 'DateTime' );
    has_field 'my_date.month' =&gt; ( type =&gt; 'Integer', range_start =&gt; 1,
         range_end =&gt; 12 );
    has_field 'my_date.day' =&gt; ( type =&gt; 'Integer', range_start =&gt; 1,
         range_end =&gt; 31 );
</pre>
<p>Customizable error: 'datetime_invalid' (default = &quot;Not a valid DateTime&quot;)</p>
<p>See the 'Date' field for a single input date field.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
