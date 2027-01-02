---
title: "DateTime::Format::Flexible(3)"
name: "datetime-format-flexible"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-flexible/"
description: "DateTime::Format::Flexible – DateTime::Format::Flexible - Flexibly parse strings and turn them into DateTime objects."
---

<p>DateTime::Format::Flexible – DateTime::Format::Flexible - Flexibly parse strings and turn them into DateTime objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::Flexible;
  my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
      'January 8, 1999'
  );
  # $dt = a DateTime object set at 1999-01-08T00:00:00</code></pre><h2>DESCRIPTION</h2>
<p>If you have ever had to use a program that made you type in the date a certain way and thought &quot;Why can't the computer just figure out what date I wanted?&quot;, this module is for you.</p>
<p><i>DateTime::Format::Flexible</i> attempts to take any string you give it and parse it into a DateTime object.</p> <h2>USAGE</h2>
<p>This module uses <i>DateTime::Format::Builder</i> under the covers.</p> <h3>parse_datetime</h3>
<p>Give it a string and it attempts to parse it and return a DateTime object.</p>
<p>If it cannot it will throw an exception.</p>

<pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime( $date );
 my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     $date,
     strip    =&gt; [qr{\.\z}],                  # optional, remove a trailing period
     tz_map   =&gt; {EDT =&gt; 'America/New_York'}, # optional, map the EDT timezone to America/New_York
     lang     =&gt; ['es'],                      # optional, only parse using spanish
     european =&gt; 1,                           # optional, catch some cases of DD-MM-YY
 );
</pre>
<ul> <li>&quot;base&quot; (optional) <p>Does the same thing as the method &quot;base&quot;. Sets a base datetime for incomplete dates. Requires a valid DateTime object as an argument.</p> <p>example:</p>  <pre> my $base_dt = DateTime-&gt;new( year =&gt; 2005, month =&gt; 2, day =&gt; 1 );
 my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
    '18 Mar',
     base =&gt; $base_dt,
 );
 # $dt is now 2005-03-18T00:00:00
    </pre> </li> <li>&quot;strip&quot; (optional) <p>Remove a substring from the string you are trying to parse. You can pass multiple regexes in an arrayref.</p> <p>example:</p>  <pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     '2011-04-26 00:00:00 (registry time)',
     strip =&gt; [qr{\(registry time\)\z}],
 );
 # $dt is now 2011-04-26T00:00:00
    </pre> <p>This is helpful if you have a load of dates you want to normalize and you know of some weird formatting beforehand.</p> </li> <li>&quot;tz_map&quot; (optional) <p>Map a given timezone to another recognized timezone Values are given as a hashref.</p> <p>example:</p>  <pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     '25-Jun-2009 EDT',
     tz_map =&gt; {EDT =&gt; 'America/New_York'},
 );
 # $dt is now 2009-06-25T00:00:00 with a timezone of America/New_York
    </pre> <p>This is helpful if you have a load of dates that have timezones that are not recognized by <i>DateTime::Timezone</i>.</p> </li> <li>&quot;lang&quot; (optional) <p>Specify the language map plugins to use.</p> <p>When DateTime::Format::Flexible parses a date with a string in it, it will search for a way to convert that string to a number. By default it will search through all the language plugins to search for a match.</p> <p>NOTE: as of 0.22, it will only do this search if it detects a string in the given date.</p> <p>Setting &quot;lang&quot; this lets you limit the scope of the search.</p> <p>example:</p>  <pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     'Wed, Jun 10, 2009',
     lang =&gt; ['en'],
 );
 # $dt is now 2009-06-10T00:00:00
    </pre> <p>Currently supported languages are english (en), spanish (es) and german (de). Contributions, corrections, requests and examples are VERY welcome.</p> <p>See the <i>DateTime::Format::Flexible::lang::en</i>, <i>DateTime::Format::Flexible::lang::es</i>, and <i>DateTime::Format::Flexible::lang::de</i> for examples of the plugins.</p> </li> <li>&quot;european&quot; (optional) <p>If european is set to a true value, an attempt will be made to parse as a DD-MM-YYYY date instead of the default MM-DD-YYYY. There is a chance that this will not do the right thing due to ambiguity.</p> <p>example:</p>  <pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     '16/06/2010' , european =&gt; 1,
 );
 # $dt is now 2010-06-16T00:00:00
    </pre> </li> <li>&quot;MMYY&quot; (optional) <p>By default, this module will parse 12/10 as December 10th of the current year (MM/DD).</p> <p>If you want it to parse this as MM/YY instead, you can enable the &quot;MMYY&quot; option.</p> <p>example:</p>  <pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime('12/10');
 # $dt is now [current year]-12-10T00:00:00
 my $dt = DateTime::Format::Flexible-&gt;parse_datetime(
     '12/10', MMYY =&gt; 1,
 );
 # $dt is now 2010-12-01T00:00:00
    </pre> <p>This is useful if you know you are going to be parsing a credit card expiration date.</p> </li>
</ul> <h3>base</h3>
<p>gets/sets the base DateTime for incomplete dates. Requires a valid DateTime object as an argument when setting. This defaults to DateTime-&gt;now.</p>
<p>example:</p>

<pre> DateTime::Format::Flexible-&gt;base( DateTime-&gt;new(
     year =&gt; 2009, month =&gt; 6, day =&gt; 22
 ));
 my $dt = DateTime::Format::Flexible-&gt;parse_datetime( '23:59' );
 # $dt is now 2009-06-22T23:59:00
</pre> <h3>build</h3>
<p>an alias for parse_datetime</p> <h3>Example formats</h3>
<p>A small list of supported formats:</p>
<dl> 
<dt>YYYYMMDDTHHMMSS</dt> 
 
<dt>YYYYMMDDTHHMM</dt> 
 
<dt>YYYYMMDDTHH</dt> 
 
<dt>YYYYMMDD</dt> 
 
<dt>YYYYMM</dt> 
 
<dt>MM-DD-YYYY</dt> 
 
<dt>MM-D-YYYY</dt> 
 
<dt>MM-DD-YY</dt> 
 
<dt>M-DD-YY</dt> 
 
<dt>YYYY/DD/MM</dt> 
 
<dt>YYYY/M/DD</dt> 
 
<dt>YYYY/MM/D</dt> 
 
<dt>M-D</dt> 
 
<dt>MM-D</dt> 
 
<dt>M-D-Y</dt> 
 
<dt>Month D, YYYY</dt> 
 
<dt>Mon D, YYYY</dt> 
 
<dt>Mon D, YYYY HH:MM:SS</dt> 
 
<dt>... thousands more</dt> 

</dl>
<p>there are 9000+ variations that are detected correctly in the test files (see t/data/* for most of them). If you can think of any that I do not cover, please let me know.</p> <h2>NOTES</h2>
<p>As of version 0.11 you will get a DateTime::Infinite::Future object if the passed in date is 'infinity' and a DateTime::Infinite::Past object if the passed in date is '-infinity'. If you are expecting these types of strings, you might want to check for '<b>is_infinite()</b>' from the object returned.</p>
<p>example:</p>

<pre> my $dt = DateTime::Format::Flexible-&gt;parse_datetime( 'infinity' );
 if ( $dt-&gt;is_infinite )
 {
      # you have a Infinite object.
 }
</pre> <h2>BUGS/LIMITATIONS</h2>
<p>You cannot use a 1 or 2 digit year as the first field unless the year is &gt; 31:</p>

<pre> YY-MM-DD # not supported if YY is &lt;= 31
 Y-MM-DD  # not supported
</pre>
<p>It gets confused with MM-DD-YY</p> <h2>AUTHOR</h2>
<p>Tom Heady &lt;cpan@punch.net&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007-2018 Tom Heady.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<ul> <li>the GNU General Public License as published by the Free <br/> Software Foundation; either version 1, or (at your option) any <br/> later version, or</li> <li>the Artistic License.</li>
</ul> <h2>SEE ALSO</h2>
<p><i>DateTime::Format::Builder</i>, <i>DateTime::Timezone</i>, <i>DateTime::Format::Natural</i></p>
