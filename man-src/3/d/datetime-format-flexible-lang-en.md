---
title: "DateTime::Format::Flexible::lang::en(3)"
name: "datetime-format-flexible-lang-en"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-flexible-lang-en/"
description: "DateTime::Format::Flexible::lang::en – the english language plugin"
---

<p>DateTime::Format::Flexible::lang::en – the english language plugin</p> <h2>DESCRIPTION</h2>
<p>You should not need to use this module directly.</p>
<p>If you only want to use one language, specify the lang property when parsing a date.</p>
<p>example:</p>

<pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     'Wed, Jun 10, 2009' ,
     lang =&gt; ['en']
 );
 # $dt is now 2009-06-10T00:00:00
</pre>
<p>Note that this is not required, by default ALL languages are scanned when trying to parse a date.</p> <h3>new</h3>
<p>Instantiate a new instance of this module.</p> <h3>months</h3>
<p>month name regular expressions along with the month numbers (Jan(?:uary)? =&gt; 1)</p> <h3>days</h3>
<p>day name regular expressions along the the day numbers (Mon(?:day)? =&gt; 1)</p> <h3>day_numbers</h3>
<p>maps day of month names to the corresponding numbers (first =&gt; 01)</p> <h3>hours</h3>
<p>maps hour names to numbers (noon =&gt; 12:00:00)</p> <h3>remove_strings</h3>
<p>strings to remove from the date (rd as in 3rd)</p> <h3>parse_time</h3>
<p>searches for the string 'at' to help determine a time substring (sunday at 3:00)</p> <h3>string_dates</h3>
<p>maps string names to real dates (now =&gt; DateTime-&gt;now)</p> <h3>relative</h3>
<p>parse relative dates (ago =&gt; ago, from =&gt; from now, next =&gt; next, last =&gt; last)</p> <h3>math_strings</h3>
<p>useful strings when doing datetime math</p> <h3>timezone_map</h3>
<p>maps unofficial timezones to official timezones for this language (CST =&gt; America/Chicago)</p> <h2>AUTHOR</h2>
<pre>    Tom Heady
    CPAN ID: thinc
    Punch, Inc.
    cpan@punch.net
    http://www.punch.net/
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2011 Tom Heady.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<ul> <li>the GNU General Public License as published by the Free <br/> Software Foundation; either version 1, or (at your option) any <br/> later version, or</li> <li>the Artistic License.</li>
</ul> <h2>SEE ALSO</h2>
<p><i>DateTime::Format::Flexible</i></p>
