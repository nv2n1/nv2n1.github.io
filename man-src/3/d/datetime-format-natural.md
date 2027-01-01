---
title: "DateTime::Format::Natural(3)"
name: "datetime-format-natural"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-natural/"
description: "DateTime::Format::Natural – Parse informal natural language date/time strings"
---

<p>DateTime::Format::Natural – Parse informal natural language date/time strings</p> <h2>SYNOPSIS</h2>
<pre><code> use DateTime::Format::Natural;
 $parser = DateTime::Format::Natural-&gt;new;
 $dt = $parser-&gt;parse_datetime($date_string);
 @dt = $parser-&gt;parse_datetime_duration($date_string);
 $date_string  = $parser-&gt;extract_datetime($extract_string);
 @date_strings = $parser-&gt;extract_datetime($extract_string);
 if ($parser-&gt;success) {
     # operate on $dt/@dt, for example:
     print $dt-&gt;strftime('%d.%m.%Y %H:%M:%S'), "\n";
 } else {
     warn $parser-&gt;error;
 }
 @traces = $parser-&gt;trace;
 # examples
 12:14 PM
 next tuesday at 2am
 tomorrow morning
 4pm yesterday
 10 weeks ago
 1st tuesday last november
 2nd friday in august
 final thursday in april
 for 3 hours
 monday to friday
 1 April 10 am to 1 May 8am
 jan 24, 2011 12:00</code></pre><h2>DESCRIPTION</h2>
<p>&quot;DateTime::Format::Natural&quot; parses informal natural language date/time strings. In addition, parsable date/time substrings may be extracted from ordinary strings.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Creates a new &quot;DateTime::Format::Natural&quot; object. Arguments to new() are options and not necessarily required.</p>

<pre> $parser = DateTime::Format::Natural-&gt;new(
           datetime       =&gt; DateTime-&gt;new(...),
           lang           =&gt; 'en',
           format         =&gt; 'mm/dd/yy',
           prefer_future  =&gt; [0|1],
           demand_future  =&gt; [0|1],
           time_zone      =&gt; 'floating',
           calendar_class =&gt; 'DateTime::Calendar::Julian',
           daytime        =&gt; { morning   =&gt; 06,
                               afternoon =&gt; 13,
                               evening   =&gt; 20,
                             },
 );
</pre>
<ul> <li>&quot;datetime&quot; <p>Overrides the present now with a DateTime object provided.</p> </li> <li>&quot;lang&quot; <p>Contains the language selected, currently limited to &quot;en&quot; (english). Defaults to '&quot;en&quot;'.</p> </li> <li>&quot;format&quot; <p>Specifies the format of numeric dates.</p> <p>The format is used to influence how numeric dates are parsed. Given two numbers separated by a slash, the month/day order expected comes from this option. If there is a third number, this option describes where to expect the year. When this format can't be used to interpret the date, some unambiguous dates may be parsed, but there is no form guarantee.</p> <p>Current supported &quot;month/day&quot; formats: &quot;dd/mm&quot;, &quot;mm/dd&quot;.</p> <p>Current supported &quot;year/month/day&quot; formats (with slashes): &quot;dd/mm/yy&quot;, &quot;dd/mm/yyyy&quot;, &quot;mm/dd/yyyy&quot;, &quot;yyyy/mm/dd&quot;.</p> <p>Note that all of the above formats with three units do also parse with dots or dashes as format separators.</p> <p>Furthermore, formats can be abbreviated as long as they remain unambiguous.</p> <p>Defaults to '&quot;d/m/y&quot;'.</p> </li> <li>&quot;prefer_future&quot; <p>Prefers future time and dates. Accepts a boolean, defaults to false.</p> </li> <li>&quot;demand_future&quot; <p>Demands future time and dates. Similar to &quot;prefer_future&quot;, but stronger. Accepts a boolean, defaults to false.</p> </li> <li>&quot;time_zone&quot; <p>The time zone to use when parsing and for output. Accepts any time zone recognized by DateTime. Defaults to 'floating'.</p> </li> <li>&quot;calendar_class&quot; <p>The calendar class used for fixed-date holidays such as &quot;christmas day&quot;. Accepts &quot;DateTime::Calendar::Julian&quot;. Defaults to '&quot;gregorian&quot;'.</p> </li> <li>&quot;daytime&quot; <p>A hash reference consisting of customized daytime hours, which may be selectively changed.</p> </li>
</ul> <h2>METHODS</h2> <h3>parse_datetime</h3>
<p>Returns a DateTime object constructed from a natural language date/time string.</p>

<pre> $dt = $parser-&gt;parse_datetime($date_string);
 $dt = $parser-&gt;parse_datetime(string =&gt; $date_string);
</pre>
<dl> 
<dt>•</dt> 
<dd>&quot;string&quot; <p>The date string.</p> </dd>
</dl> <h3>parse_datetime_duration</h3>
<p>Returns one or two DateTime objects constructed from a natural language date/time string which may contain timespans/durations. <i>Same</i> interface and options as parse_datetime(), but should be explicitly called in list context.</p>

<pre> @dt = $parser-&gt;parse_datetime_duration($date_string);
 @dt = $parser-&gt;parse_datetime_duration(string =&gt; $date_string);
</pre> <h3>extract_datetime</h3>
<p>Returns parsable date/time substrings (also known as expressions) extracted from the string provided; in scalar context only the first parsable substring is returned, whereas in list context all parsable substrings are returned. Each extracted substring can then be passed to the parse_datetime()/ parse_datetime_duration() methods.</p>

<pre> $date_string  = $parser-&gt;extract_datetime($extract_string);
 @date_strings = $parser-&gt;extract_datetime($extract_string);
 # or
 $date_string  = $parser-&gt;extract_datetime(string =&gt; $extract_string);
 @date_strings = $parser-&gt;extract_datetime(string =&gt; $extract_string);
</pre> <h3>success</h3>
<p>Returns a boolean indicating success or failure for parsing the date/time string given.</p> <h3>error</h3>
<p>Returns the error message if the parsing did not succeed.</p> <h3>trace</h3>
<p>Returns one or two strings with the grammar keyword for the valid expression parsed, traces of methods which were called within the Calc class and a summary how often certain units have been modified. More than one string is commonly returned for durations. Useful as a debugging aid.</p> <h2>GRAMMAR</h2>
<p>The grammar handling has been rewritten to be easily extendable and hence everybody is encouraged to propose sensible new additions and/or changes.</p>
<p>See the class DateTime::Format::Natural::Lang::EN if you're intending to hack a bit on the grammar guts.</p> <h2>EXAMPLES</h2>
<p>See the class DateTime::Format::Natural::Lang::EN for an overview of currently valid input.</p> <h2>BUGS &amp; CAVEATS</h2>
<p>parse_datetime()/parse_datetime_duration() always return one or two DateTime objects regardless whether the parse was successful or not. In case no valid expression was found or a failure occurred, an unaltered DateTime object with its initial values (most often the &quot;current&quot; now) is likely to be returned. It is therefore recommended to use success() to assert that the parse did succeed (at least, for common uses), otherwise the absence of a parse failure cannot be guaranteed.</p>
<p>parse_datetime() is not capable of handling durations.</p> <h2>CREDITS</h2>
<p>Thanks to Tatsuhiko Miyagawa for the initial inspiration. See Miyagawa's journal entry &lt;http://use.perl.org/~miyagawa/journal/31378&gt; for more information.</p>
<p>Furthermore, thanks to (in order of appearance) who have contributed valuable suggestions and patches:</p>

<pre> Clayton L. Scott
 Dave Rolsky
 CPAN Author 'SEKIMURA'
 mike (pulsation)
 Mark Stosberg
 Tuomas Jormola
 Cory Watson
 Urs Stotz
 Shawn M. Moore
 Andreas J. König
 Chia-liang Kao
 Jonny Schulz
 Jesse Vincent
 Jason May
 Pat Kale
 Ankur Gupta
 Alex Bowley
 Elliot Shank
 Anirvan Chatterjee
 Michael Reddick
 Christian Brink
 Giovanni Pensa
 Andrew Sterling Hanenkamp
 Eric Wilhelm
 Kevin Field
 Wes Morgan
 Vladimir Marek
 Rod Taylor
 Tim Esselens
 Colm Dougan
 Chifung Fan
 Xiao Yafeng
 Roman Filippov
 David Steinbrunner
 Debian Perl Group
 Tim Bunce
 Ricardo Signes
 Felix Ostmann
 Jörn Clausen
 Jim Avera
 Olaf Alders
 Karen Etheridge
 Graham Ollis
 isla w
 gibus
</pre> <h2>SEE ALSO</h2>
<p>dateparse, DateTime, Date::Calc, &lt;http://datetime.perl.org&gt;</p> <h2>AUTHOR</h2>
<p>Steven Schubiger &lt;schubiger@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
