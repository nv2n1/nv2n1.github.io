---
title: "DateTimeX::Easy(3)"
name: "datetimex-easy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetimex-easy/"
description: "DateTimeX::Easy – Parse a date/time string using the best method available"
---

<p>DateTimeX::Easy – Parse a date/time string using the best method available</p> <h2>SYNOPSIS</h2>
<pre><code>    # Make DateTimeX object for "now":
    my $dt = DateTimeX::Easy-&gt;new("today");
    # Same thing:
    my $dt = DateTimeX::Easy-&gt;new("now");
    # Uses ::F::Natural's coolness (similar in capability to Date::Manip)
    my $dt = DateTimeX::Easy-&gt;new("last monday");
    # ... but in 1969:
    my $dt = DateTimeX::Easy-&gt;new("last monday", year =&gt; 1969);
    # ... at the 100th nanosecond:
    my $dt = DateTimeX::Easy-&gt;new("last monday", year =&gt; 1969, nanosecond =&gt; 100);
    # ... in US/Eastern: (This will NOT do a timezone conversion)
    my $dt = DateTimeX::Easy-&gt;new("last monday", year =&gt; 1969, nanosecond =&gt; 100, timezone =&gt; "US/Eastern");
    # This WILL do a proper timezone conversion:
    my $dt = DateTimeX::Easy-&gt;new("last monday", year =&gt; 1969, nanosecond =&gt; 100, timezone =&gt; "US/Pacific");
    $dt-&gt;set_time_zone("US/Eastern");
    # Custom DateTimeX ability:
    my $dt = DateTimeX::Easy-&gt;new("last second of last month");
    $dt = DateTimeX::Easy-&gt;new("last second of first month of last year");
    $dt = DateTimeX::Easy-&gt;new("last second of first month of 2000");</code></pre><h2>DESCRIPTION</h2>
<p>DateTimeX::Easy makes DateTime object creation quick and easy. It uses a variety of DateTime::Format packages to do the bulk of the parsing, with some custom tweaks to smooth out the rough edges (mainly concerning timezone detection and selection).</p> <h2>PARSING</h2>
<p>Currently, DateTimeX::Easy will attempt to parse input in the following order:</p>
<dl> 
<dt>DateTime - Is the input a DateTime object?</dt> 
 
<dt>ICal - Was DT::F::ICal able to parse the input?</dt> 
 
<dt>DateParse - Was DT::F::DateParse able to parse the input?</dt> 
<dd>A caveat, I actually use a modified version of DateParse in order to avoid DateParse's default timezone selection.</dd> 
<dt>Natural - Was DT::F::Natural able to parse the input?</dt> 
<dd>Since this module barfs pretty loudly on strange input, we use a silent $SIG{__WARN__} to hide errors.</dd> 
<dt>Flexible - Was DT::F::Flexible able to parse the input?</dt> 
<dd>This step also looks at the string to see if there is any timezone information at the end.</dd> 
<dt>DateManip - Was DT::F::DateManip able to parse the input?</dt> 
<dd>DateManip isn't very nice with preserving the input timezone, but it's here as a last resort.</dd>
</dl> <h2>&quot;last second of first month of year of 2005&quot;</h2>
<p>DateTimeX::Easy also provides additional parsing and transformation for input like:</p>

<pre>    &quot;first day of last month&quot;
    &quot;last day of last month&quot;
    &quot;last day of this month&quot;
    &quot;last day of next month&quot;
    &quot;last second of first month of last year&quot;
    &quot;ending day of month of 2007-10-02&quot;
    &quot;last second of first month of year of 2005&quot;
    &quot;last second of last month of year of 2005&quot;
    &quot;beginning day of month of 2007-10-02&quot;
    &quot;last month of year of 2007&quot;
</pre>
<p>It will look at each sequence of &quot;&lt;first|last&gt; of &lt;period&gt;&quot; and do -&gt;add, -&gt;subtract, and -&gt;truncate operations on the parsed DateTime object</p>
<p>Also, It's best to be as explicit as possible; the following will work:</p>

<pre>    &quot;last month of 2007&quot;
    &quot;last second of last month of 2005&quot;
    &quot;beginning day of 2007-10-02&quot;
</pre>
<p>This won't, though:</p>

<pre>    &quot;last day of 2007&quot;
</pre>
<p>You'll have to do this instead:</p>

<pre>    &quot;last day of year of 2007&quot;
</pre>
<p>The reason is that the date portion is opaque to the parser. It doesn't know whether it has &quot;2007&quot; or &quot;2007-10&quot; or &quot;now&quot; as the last input. To fix this, you can give a hint to the parser, like &quot;&lt;period&gt; of &lt;date/time&gt;&quot; (as in &quot;year of 2007&quot; above).</p>
<p>WARNING: This feature is still somewhat new, so there may be bugs lurking about. Please forward failing tests/scenarios.</p> <h2>METHODS</h2> <h3>DateTimeX::Easy-&gt;new( ... )</h3> <h3>DateTimeX::Easy-&gt;parse( ... )</h3> <h3>DateTimeX::Easy-&gt;parse_date( ... )</h3> <h3>DateTimeX::Easy-&gt;parse_datetime( ... )</h3> <h3>DateTimeX::Easy-&gt;date( ... )</h3> <h3>DateTimeX::Easy-&gt;datetime( ... )</h3> <h3>DateTimeX::Easy-&gt;new_date( ... )</h3> <h3>DateTimeX::Easy-&gt;new_datetime( ... )</h3>
<p>Parse the given date/time specification using ::F::Flexible or ::F::Natural and use the result to create a DateTime object. Returns a DateTime object.</p>
<p>You can pass the following in:</p>

<pre>    parse       # The string or DateTime object to parse.
    year        # A year to override the result of parsing
    month       # A month to override the result of parsing
    day         # A day to override the result of parsing
    hour        # A hour to override the result of parsing
    minute      # A minute to override the result of parsing
    second      # A second to override the result of parsing
    truncate    # A truncation parameter (e.g. year, day, month, week, etc.)
    time_zone   # - Can be:
    timezone    # * A timezone (e.g. US/Pacific, UTC, etc.)
    tz          # * A DateTime special timezone (e.g. floating, local)
                #
                # - If neither &quot;tz&quot;, &quot;timezone&quot;, nor &quot;time_zone&quot; is set, then it'll use whatever is parsed.
                # - If no timezone is parsed, then the default is floating.
                # - If the given timezone is different from the parsed timezone,
                #   then a time conversion will take place (unless &quot;soft_time_zone_conversion&quot; is set).
                # - Either &quot;time_zone&quot;, &quot;timezone&quot;, &quot;tz&quot; will work (in that order), with &quot;time_zone&quot; having highest precedence
                # - See below for examples!
    soft_time_zone_conversion   # Set this flag to 1 if you don't want the time to change when a given timezone is
                                # different from a parsed timezone. For example, &quot;10:00 UTC&quot; soft converted to
                                # America/Los_Angeles would be &quot;10:00 America/Los_Angeles&quot;.
    time_zone_if_floating       # The value of this option should be a valid timezone. If this option is set, then a DateTime object
                                # with a floating timezone has it's timezone set to the value.
    default_time_zone           # Same as &quot;time_zone_if_floating&quot;
    ambiguous   # Set this flag to 0 if you want to disallow ambiguous input like:
                # &quot;last day of 2007&quot; or &quot;first minute of April&quot;
                # This will require you to specify them as &quot;last day of year of 2007&quot; and &quot;first minute of month of April&quot;
                # instead. This flag is 1 (false) by default.
    ... and anything else that you want to pass to the DateTime-&gt;new constructor
</pre>
<p>If &quot;truncate&quot; is specified, then DateTime-&gt;truncate will be run after object creation.</p>
<p>Furthermore, you can simply pass the value for &quot;parse&quot; as the first positional argument of the DateTimeX::Easy call, e.g.:</p>

<pre>    # This:
    DateTimeX::Easy-&gt;new(&quot;today&quot;, year =&gt; 2008, truncate =&gt; &quot;hour&quot;);
    # ... is the same as this:
    DateTimeX::Easy-&gt;new(parse =&gt; &quot;today&quot;, year =&gt; 2008, truncate =&gt; &quot;hour&quot;);
</pre>
<p>Timezone processing can be a little complicated. Here are some examples:</p>

<pre>    DateTimeX::Easy-&gt;parse(&quot;today&quot;); # Will use a floating timezone
    DateTimeX::Easy-&gt;parse(&quot;2007-07-01 10:32:10&quot;); # Will ALSO use a floating timezone
    DateTimeX::Easy-&gt;parse(&quot;2007-07-01 10:32:10 US/Eastern&quot;); # Will use US/Eastern as a timezone
    DateTimeX::Easy-&gt;parse(&quot;2007-07-01 10:32:10&quot;); # Will use the floating timezone
    DateTimeX::Easy-&gt;parse(&quot;2007-07-01 10:32:10&quot;, time_zone_if_floating =&gt; &quot;local&quot;); # Will use the local timezone
    DateTimeX::Easy-&gt;parse(&quot;2007-07-01 10:32:10 UTC&quot;, time_zone =&gt; &quot;US/Pacific&quot;); # Will convert from UTC to US/Pacific
    my $dt = DateTime-&gt;now-&gt;set_time_zone(&quot;US/Eastern&quot;);
    DateTimeX::Easy-&gt;parse($dt); # Will use US/Eastern as the timezone
    DateTimeX::Easy-&gt;parse($dt, time_zone =&gt; &quot;floating&quot;); # Will use a floating timezone
    DateTimeX::Easy-&gt;parse($dt, time_zone =&gt; &quot;US/Pacific&quot;, soft_time_zone_conversion =&gt; 1);
                                                            # Will use US/Pacific as the timezone with NO conversion
                                                            # For example, &quot;22:00 US/Eastern&quot; will become &quot;22:00 America/Los_Angeles&quot;
    DateTimeX::Easy-&gt;parse($dt)-&gt;set_time_zone(&quot;US/Pacific&quot;); # Will use US/Pacific as the timezone WITH conversion
                                                              # For example, &quot;22:00 US/Eastern&quot; will become &quot;19:00 America/Los_Angeles&quot;
    DateTimeX::Easy-&gt;parse($dt, time_zone =&gt; &quot;US/Pacific&quot;); # Will ALSO use US/Pacific as the timezone WITH conversion
</pre> <h2>EXPORT</h2> <h3>parse( ... )</h3> <h3>parse_date( ... )</h3> <h3>parse_datetime( ... )</h3> <h3>date( ... )</h3> <h3>datetime( ... )</h3> <h3>new_date( ... )</h3> <h3>new_datetime( ... )</h3>
<p>Same syntax as above. See above for more information.</p> <h2>MOTIVATION</h2>
<p>Although I really like using DateTime for date/time handling, I was often frustrated by its inability to parse even the simplest of date/time strings. There does exist a wide variety of DateTime::Format::* modules, but they all have different interfaces and different capabilities. Coming from a Date::Manip background, I wanted something that gave me the power of ParseDate while still returning a DateTime object. Most importantly, I wanted explicit control of the timezone setting at every step of the way. DateTimeX::Easy is the result.</p> <h2>THANKS</h2>
<p>Dave Rolsky and crew for writing DateTime</p> <h2>SEE ALSO</h2>
<p>DateTime</p>
<p>DateTime::Format::Natural</p>
<p>DateTime::Format::Flexible</p>
<p>DateTime::Format::DateManip</p>
<p>DateTime::Format::ParseDate</p>
<p>DateTime::Format::ICal</p>
<p>Date::Manip</p> <h2>AUTHOR</h2>
<p>Robert Krimen &lt;rokr@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Robert Krimen and others, see the git log.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
