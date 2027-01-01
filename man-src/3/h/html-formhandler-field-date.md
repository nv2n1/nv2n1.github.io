---
title: "HTML::FormHandler::Field::Date(3)"
name: "html-formhandler-field-date"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-date/"
description: "HTML::FormHandler::Field::Date – a date field with formats"
---

<p>HTML::FormHandler::Field::Date – a date field with formats</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SUMMARY</h2>
<p>This field may be used with the jQuery Datepicker plugin.</p>
<p>You can specify the format for the date using jQuery formatDate strings or DateTime strftime formats. (Default format is format =&gt; '%Y-%m-%d'.)</p>

<pre>   d  - &quot;%e&quot; - day of month (no leading zero)
   dd - &quot;%d&quot; - day of month (two digit)
   o  - &quot;%{day_of_year}&quot; - day of the year (no leading zeros)
   oo - &quot;%j&quot; - day of the year (three digit)
   D  - &quot;%a&quot; - day name short
   DD - &quot;%A&quot; - day name long
   m  - &quot;%{day_of_month}&quot; - month of year (no leading zero)
   mm - &quot;%m&quot; - month of year (two digit) &quot;%m&quot;
   M  - &quot;%b&quot; - month name short
   MM - &quot;%B&quot; - month name long
   y  - &quot;%y&quot; - year (two digit)
   yy - &quot;%Y&quot; - year (four digit)
   @  - &quot;%s&quot; - Unix timestamp (ms since 01/01/1970)
</pre>
<p>For example:</p>

<pre>   has_field 'start_date' =&gt; ( type =&gt; 'Date', format =&gt; &quot;dd/mm/y&quot; );
</pre>
<p>or</p>

<pre>   has_field 'start_date' =&gt; ( type =&gt; 'Date', format =&gt; &quot;%d/%m/%y&quot; );
</pre>
<p>You can also set 'date_end' and 'date_start' attributes for validation of the date range. Use iso_8601 formats for these dates (&quot;yyyy-mm-dd&quot;); The dates can be specified either as a string, or as a subref; the subref is evaluated at validation time.</p>

<pre>   has_field 'start_date' =&gt; ( type =&gt; 'Date', date_start =&gt; &quot;2009-12-25&quot;, date_end =&gt; sub { DateTime-&gt;now-&gt;ymd } );
</pre>
<p>Customize error messages 'date_early' and 'date_late':</p>

<pre>   has_field 'start_date' =&gt; ( type =&gt; 'Date,
       messages =&gt; { date_early =&gt; 'Pick a later date',
                     date_late  =&gt; 'Pick an earlier date', } );
</pre> <h3>Using with HTML5</h3>
<p>If the field's form has its 'is_html5' flag active, then the field's rendering behavior changes in two ways:</p>
<ul> <li>It will render as &lt;input type=&quot;date&quot; ... /&gt; instead of type=&quot;text&quot;.</li> <li>If the field's format is set to anything other than ISO date format (%Y-%m-%d), then attempting to render the field will result in a warning. <p>(Note that the default value for the field's format attribute is, in fact, the ISO date format.)</p> </li>
</ul> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
