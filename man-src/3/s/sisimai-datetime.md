---
title: "Sisimai::DateTime(3)"
name: "sisimai-datetime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sisimai-datetime/"
description: "Sisimai::DateTime – Date and time utilities"
---

<p>Sisimai::DateTime – Date and time utilities</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sisimai::DateTime;
    my $v = 'Sat Mar  1 13:47:46 JST 2014';
    print Sisimai::DateTime-&gt;parse($v);  # Sat, 1 Mar 2014 13:47:46 +0900</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Sisimai::DateTime&quot; provide methods for dealing date and time.</p> <h2>CLASS METHODS</h2> <h3>&quot;<b>parse(Date string)</b>&quot;</h3>
<p>parse() method converts a various date format string.</p>

<pre>    my $x = 'Fri, 9 Apr 2004 04:01:03 +0000 (GMT)';
    my $y = '27 Apr 2009 08:08:54 +0900';
    print Sisimai::DateTime-&gt;parse($x);  # Fri, 9 Apr 2004 04:01:03 +0000
    print Sisimai::DateTime-&gt;parse($y);  # Thu, 27 Apr 2009 08:08:54 +0900
</pre> <h3>&quot;<b>abbr2tz(Abbr)</b>&quot;</h3>
<p>abbr2tz() method converts a time zone abbreviation to 4 digit string of time zone.</p>

<pre>    print Sisimai::DateTime-&gt;abbr2tz('JST');   # +0900
    print Sisimai::DateTime-&gt;abbr2tz('UTC');   # +0000
    print Sisimai::DateTime-&gt;abbr2tz('CDT');   # -0500
</pre> <h2>AUTHOR</h2>
<p>azumakuniyuki</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2014-2025 azumakuniyuki, All rights reserved.</p> <h2>LICENSE</h2>
<p>This software is distributed under The BSD 2-Clause License.</p>
