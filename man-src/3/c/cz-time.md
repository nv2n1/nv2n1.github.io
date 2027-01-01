---
title: "Cz::Time(3)"
name: "cz-time"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cz-time/"
description: "Cz::Time – Routines for printing dates in Czech"
---

<p>Cz::Time – Routines for printing dates in Czech</p> <h2>SYNOPSIS</h2>
<pre><code>        use Cz::Time;
        my $today = cz_wday() . " " . cz_date();
        my $new_year = " 1. " . cz_month_base(1);</code></pre><h2>DESCRIPTION</h2>
<p>Implements czech names of months and weekdays. The following functions are exported:</p>
<dl> 
<dt>cz_date</dt> 
<dd>Converts time (localtime if not specified) into Czech string, eg. 15. ledna 1997.</dd> 
<dt>cz_month_base, cz_month</dt> 
<dd>Czech names of months (1..12)</dd> 
<dt>cz_wday, cz_ab_wday</dt> 
<dd>Czech names of weekdays and weekdays' abreviation.</dd>
</dl>
<p>By default they are returned in ISO-8859-2.</p> <h2>AUTHORS</h2>
<p>(c) 1997 Jan Pazdziora <br/> 1997 Michael Mráka</p>
<p>at Faculty of Informatics, Masaryk University, Brno</p> <h2>VERSION</h2>
<p>0.02</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Cz::Cstocs</b>(3).</p>
