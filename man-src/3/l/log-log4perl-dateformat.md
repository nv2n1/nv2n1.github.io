---
title: "Log::Log4perl::DateFormat(3)"
name: "log-log4perl-dateformat"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-dateformat/"
description: "Log::Log4perl::DateFormat – Log4perl advanced date formatter helper class"
---

<p>Log::Log4perl::DateFormat – Log4perl advanced date formatter helper class</p> <h2>SYNOPSIS</h2>
<pre><code>      # Either in a log4j.conf file ...
    log4perl.appender.Logfile.layout = \
        Log::Log4perl::Layout::PatternLayout
    log4perl.appender.Logfile.layout.ConversionPattern = %d{MM/dd HH:mm} %m
      # ... or via the PatternLayout class ...
    use Log::Log4perl::Layout::PatternLayout;
    my $layout = Log::Log4perl::Layout::PatternLayout-&gt;new(
        "%d{HH:mm:ss,SSS} %m");
      # ... or even directly with this helper class:
    use Log::Log4perl::DateFormat;
    my $format = Log::Log4perl::DateFormat-&gt;new("HH:mm:ss,SSS");
    my $time = time();
    print $format-&gt;format($time), "\n";
        # =&gt; "17:02:39,000"</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Log4perl::DateFormat&quot; is a helper class for the advanced date formatting functions in &quot;Log::Log4perl::Layout::PatternLayout&quot;, and adheres (mostly) to the log4j SimpleDateFormat spec available on</p>

<pre>    http://download.oracle.com/javase/1.4.2/docs/api/java/text/SimpleDateFormat.html
</pre>
<p>It supports the following placeholders:</p>

<pre>    Symbol Meaning              Presentation    Example
    ------ -------              ------------    -------
    G      era designator       (Text)          AD
    e      epoch seconds        (Number)        1315011604
    y      year                 (Number)        1996
    M      month in year        (Text &amp; Number) July &amp; 07
    d      day in month         (Number)        10
    h      hour in am/pm (1~12) (Number)        12
    H      hour in day (0~23)   (Number)        0
    m      minute in hour       (Number)        30
    s      second in minute     (Number)        55
    S      millisecond          (Number)        978
    E      day in week          (Text)          Tuesday
    D      day in year          (Number)        189
    F      day of week in month (Number)        2 (2nd Wed in July)
    w      week in year         (Number)        27
    W      week in month        (Number)        2
    a      am/pm marker         (Text)          PM
    k      hour in day (1~24)   (Number)        24
    K      hour in am/pm (0~11) (Number)        0
    z      time zone            (Text)          Pacific Standard Time
    Z      RFC 822 time zone    (Text)          -0800
    '      escape for text      (Delimiter)
    ''     single quote         (Literal)       '
    Presentation explanation:
    (Text): 4 or more pattern letters--use full form, &lt; 4--use short or 
            abbreviated form if one exists. 
    (Number): the minimum number of digits. Shorter numbers are 
              zero-padded to this amount. Year is handled 
              specially; that is, if the count of 'y' is 2, the 
              Year will be truncated to 2 digits. 
    (Text &amp; Number): 3 or over, use text, otherwise use number.
</pre>
<p>For example, if you want to format the current Unix time in &quot;MM/dd HH:mm&quot; format, all you have to do is specify it in the %d{...} section of the PatternLayout in a Log4perl configuration file:</p>

<pre>    # log4j.conf
    # ...
    log4perl.appender.Logfile.layout = \
        Log::Log4perl::Layout::PatternLayout
    log4perl.appender.Logfile.layout.ConversionPattern = %d{MM/dd HH:mm} %m
</pre>
<p>Same goes for Perl code defining a PatternLayout for Log4perl:</p>

<pre>    use Log::Log4perl::Layout::PatternLayout;
    my $layout = Log::Log4perl::Layout::PatternLayout-&gt;new(
        &quot;%d{MM/dd HH:mm} %m&quot;);
</pre>
<p>Or, on a lower level, you can use the class directly:</p>

<pre>    use Log::Log4perl::DateFormat;
    my $format = Log::Log4perl::DateFormat-&gt;new(&quot;MM/dd HH:mm&quot;);
    my $time = time();
    print $format-&gt;format($time), &quot;\n&quot;;
</pre>
<p>While the &quot;new()&quot; method is expensive, because it parses the format strings and sets up all kinds of structures behind the scenes, followup calls to &quot;format()&quot; are fast, because &quot;DateFormat&quot; will just call &quot;localtime()&quot; and &quot;sprintf()&quot; once to return the formatted date/time string.</p>
<p>So, typically, you would initialize the formatter once and then reuse it over and over again to display all kinds of time values.</p>
<p>Also, for your convenience, the following predefined formats are available, just as outlined in the log4j spec:</p>

<pre>    Format   Equivalent                     Example
    ABSOLUTE &quot;HH:mm:ss,SSS&quot;                 &quot;15:49:37,459&quot;
    DATE     &quot;dd MMM yyyy HH:mm:ss,SSS&quot;     &quot;06 Nov 1994 15:49:37,459&quot;
    ISO8601  &quot;yyyy-MM-dd HH:mm:ss,SSS&quot;      &quot;1999-11-27 15:49:37,459&quot;
    APACHE   &quot;[EEE MMM dd HH:mm:ss yyyy]&quot;   &quot;[Wed Mar 16 15:49:37 2005]&quot;
</pre>
<p>So, instead of passing</p>

<pre>    Log::Log4perl::DateFormat-&gt;new(&quot;HH:mm:ss,SSS&quot;);
</pre>
<p>you could just as well say</p>

<pre>    Log::Log4perl::DateFormat-&gt;new(&quot;ABSOLUTE&quot;);
</pre>
<p>and get the same result later on.</p> <h3>Known Shortcomings</h3>
<p>The following placeholders are currently <i>not</i> recognized, unless someone (and that could be you :) implements them:</p>

<pre>    F day of week in month
    w week in year 
    W week in month
    k hour in day 
    K hour in am/pm
    z timezone (but we got 'Z' for the numeric time zone value)
</pre>
<p>Also, &quot;Log::Log4perl::DateFormat&quot; just knows about English week and month names, internationalization support has to be added.</p> <h2>Millisecond Times</h2>
<p>More granular timestamps down to the millisecond are also supported, just provide the millsecond count as a second argument:</p>

<pre>    # Advanced time, resoluion in milliseconds
    use Time::HiRes;
    my ($secs, $msecs) = Time::HiRes::gettimeofday();
    print $format-&gt;format($secs, $msecs), &quot;\n&quot;;
        # =&gt; &quot;17:02:39,959&quot;
</pre> <h2>LICENSE</h2>
<p>Copyright 2002-2016 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
