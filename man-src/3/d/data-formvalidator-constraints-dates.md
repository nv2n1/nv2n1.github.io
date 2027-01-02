---
title: "Data::FormValidator::Constraints::Dates(3)"
name: "data-formvalidator-constraints-dates"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-formvalidator-constraints-dates/"
description: "Data::FormValidator::Constraints::Dates – Validate Dates and Times"
---

<p>Data::FormValidator::Constraints::Dates – Validate Dates and Times</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::FormValidator::Constraints::Dates qw(date_and_time);
    # In a DFV profile...
    constraint_methods =&gt; {
        # 'pp' denotes AM|PM for 12 hour representation
        my_time_field =&gt; date_and_time('MM/DD/YYYY hh:mm:ss pp'),
    }</code></pre><h2>DESCRIPTION</h2> <h3>date_and_time</h3>
<p><b>Note:</b> This is a new module is a new addition to Data::FormValidator and is should be considered &quot;Beta&quot;.</p>
<p>This constraint creates a regular expression based on the format string passed in to validate your date against. It understands the following symbols:</p>

<pre>    Y   year  (numeric)
    M   month (numeric)
    D   day   (numeric)
    h   hour
    m   minute
    s   second
    p   AM|PM
</pre>
<p>Other parts of the string become part of the regular expression, so you can do perlish things like this to create more complex expressions:</p>

<pre>    'MM?/DD?/YYYY|YYYY-MM?-DD?'
</pre>
<p>Internally Date::Calc is used to test the functions.</p> <h2>BACKWARDS COMPATIBILITY</h2>
<p>This older, more awkward interface is supported:</p>

<pre>    # In a Data::FormValidator Profile:
    validator_packages =&gt; [qw(Data::FormValidator::Constraints::Dates)],
    constraints =&gt; {
        date_and_time_field       =&gt; {
            constraint_method =&gt; 'date_and_time',
            params=&gt;[\'MM/DD/YYYY hh:mm:ss pp'], # 'pp' denotes AM|PM for 12 hour representation
        },
    }
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>o</dt> 
<dd>Data::FormValidator</dd> 
<dt>o</dt> 
<dd>Data::FormValidator::Constraints::DateTime - This alternative features returning dates as DateTime objects and validating against the date formats required for the MySQL and PostgreSQL databases.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mark Stosberg, &lt;mark@summersault.com&gt;</p>
<p>Featuring clever code by Jan Krynicky.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003-2005 by Mark Stosberg</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
