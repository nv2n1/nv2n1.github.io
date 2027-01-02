---
title: "DateTime::Format::Flexible::lang::de(3)"
name: "datetime-format-flexible-lang-de"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-flexible-lang-de/"
description: "DateTime::Format::Flexible::lang::de – german language plugin"
---

<p>DateTime::Format::Flexible::lang::de – german language plugin</p> <h2>DESCRIPTION</h2>
<p>You should not need to use this module directly.</p>
<p>If you only want to use one language, specify the lang property when parsing a date.</p>
<p>example:</p>

<pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     'Montag, 6. Dez 2010' ,
     lang =&gt; ['de']
 );
 # $dt is now 2010-12-06T00:00:00
</pre>
<p>Note that this is not required, by default ALL languages are scanned when trying to parse a date.</p> <h3>new</h3>
<p>Instantiate a new instance of this module.</p> <h3>months</h3>
<p>month name regular expressions along with the month numbers (Jan(:?uar)? =&gt; 1)</p> <h3>days</h3>
<p>day name regular expressions along the the day numbers (Montag =&gt; 1)</p> <h3>day_numbers</h3>
<p>maps day of month names to the corresponding numbers (erster =&gt; 01)</p> <h3>hours</h3>
<p>maps hour names to numbers (Mittag =&gt; 12:00:00)</p> <h3>remove_strings</h3>
<p>strings to remove from the date (um as in um Mitternacht)</p> <h3>parse_time</h3>
<p>currently does nothing</p> <h3>string_dates</h3>
<p>maps string names to real dates (jetzt =&gt; DateTime-&gt;now)</p> <h3>relative</h3>
<p>parse relative dates (ago =&gt; vor, from =&gt; a jetzt, next =&gt; nachste, last =&gt; letzten)</p> <h3>math_strings</h3>
<p>useful strings when doing datetime math</p> <h3>timezone_map</h3>
<p>maps unofficial timezones to official timezones for this language (MEZ =&gt; Europe/Berlin)</p> <h2>AUTHOR</h2>
<pre>    Mark Trettin &lt;nulldevice.mark@gmx.de&gt;
    Based on DateTime::Format::Flexible::lang::en by
    Tom Heady
    CPAN ID: thinc
    Punch, Inc.
    cpan@punch.net
    http://www.punch.net/
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2011 Mark Trettin.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<ul> <li>the GNU General Public License as published by the Free <br/> Software Foundation; either version 1, or (at your option) any <br/> later version, or</li> <li>the Artistic License version.</li>
</ul> <h2>SEE ALSO</h2>
<p><i>DateTime::Format::Flexible</i></p>
