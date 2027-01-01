---
title: "HTML::FormHandler::Field::Duration(3)"
name: "html-formhandler-field-duration"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-field-duration/"
description: "HTML::FormHandler::Field::Duration – DateTime::Duration from HTML form values"
---

<p>HTML::FormHandler::Field::Duration – DateTime::Duration from HTML form values</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SubFields</h2>
<p>Subfield names:</p>

<pre>  years, months, weeks, days, hours, minutes, seconds, nanoseconds
</pre>
<p>For example:</p>

<pre>   has_field 'duration'         =&gt; ( type =&gt; 'Duration' );
   has_field 'duration.hours'   =&gt; ( type =&gt; 'Hour' );
   has_field 'duration.minutes' =&gt; ( type =&gt; 'Minute' );
</pre>
<p>Customize error message 'duration_invalid' (default 'Invalid value for [_1]: [_2]')</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
