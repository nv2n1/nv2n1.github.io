---
title: "Date::Extract(3)"
name: "date-extract"
section: "3"
letter: "d"
url: "/docs/linux/man/3-date-extract/"
description: "Date::Extract – Extract probable dates from strings"
---

<p>Date::Extract – Extract probable dates from strings</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $parser = Date::Extract-&gt;new();
    my $dt = $parser-&gt;extract($arbitrary_text)
        or die "No date found.";
    return $dt-&gt;ymd;</code></pre><h2>MOTIVATION</h2>
<p>There are already a few modules for getting a date out of a string. DateTime::Format::Natural should be your first choice. There's also Time::ParseDate which fits many formats. Finally, you can coerce Date::Manip to do your bidding.</p>
<p>But I needed something that will take an arbitrary block of text, search it for something that looks like a date string, and extract it. This module fills this niche. By design it will produce few false positives. This means it will not catch nearly everything that looks like a date string. So if you have the string &quot;do homework for class 2019&quot; it won't return a DateTime object with the year set to 2019. This is what your users would probably expect.</p> <h2>METHODS</h2> <h3>&quot;new(PARAMHASH)&quot; =&gt; &quot;Date::Extract&quot;</h3>
<p><i>arguments</i></p>
<dl> 
<dt>format</dt> 
<dd>Choose what format the extracted date(s) will be. The default is &quot;DateTime&quot;, which will return DateTime object(s). Other option include &quot;verbatim&quot; (return the original text), or &quot;epoch&quot; (return Unix timestamp).</dd> 
<dt>time_zone</dt> 
<dd>Only relevant when &quot;format&quot; is set to &quot;DateTime&quot;. <p>Forces a particular time zone to be set (this actually matters, as &quot;tomorrow&quot; on Monday at 11 PM means something different than &quot;tomorrow&quot; on Tuesday at 1 AM).</p> <p>By default it will use the &quot;floating&quot; time zone. See the documentation for DateTime.</p> <p>This controls both the input time zone and output time zone.</p> </dd> 
<dt>prefers</dt> 
<dd>This argument decides what happens when an ambiguous date appears in the input. For example, &quot;Friday&quot; may refer to any number of Fridays. The valid options for this argument are:</dd>
</dl> <dl> 
<dt>nearest</dt> 
<dd>Prefer the nearest date. This is the default.</dd> 
<dt>future</dt> 
<dd>Prefer the closest future date.</dd> 
<dt>past</dt> 
<dd>Prefer the closest past date. <b>NOT YET SUPPORTED</b>.</dd>
</dl> 
<dl> 
<dt>returns</dt> 
<dd>If the text has multiple possible dates, then this argument determines which date will be returned. By default it's 'first'.</dd>
</dl> <dl> 
<dt>first</dt> 
<dd>Returns the first date found in the string.</dd> 
<dt>last</dt> 
<dd>Returns the final date found in the string.</dd> 
<dt>earliest</dt> 
<dd>Returns the date found in the string that chronologically precedes any other date in the string.</dd> 
<dt>latest</dt> 
<dd>Returns the date found in the string that chronologically follows any other date in the string.</dd> 
<dt>all</dt> 
<dd>Returns all dates found in the string, in the order they were found in the string.</dd> 
<dt>all_cron</dt> 
<dd>Returns all dates found in the string, in chronological order.</dd>
</dl>  <h3>&quot;extract(text, ARGS) =&quot; dates</h3>
<p>Takes an arbitrary amount of text and extracts one or more dates from it. The return value will be zero or more dates, which by default are DateTime objects (but can be customized with the &quot;format&quot; argument). If called in scalar context, only one will be returned, even if the &quot;returns&quot; argument specifies multiple possible return values.</p>
<p>See the documentation of &quot;new&quot; for the configuration of this method. Any arguments passed into this method will trump those from the constructor.</p>
<p>You may reuse a parser for multiple calls to &quot;extract&quot;.</p>
<p>You do not need to have an instantiated &quot;Date::Extract&quot; object to call this method. Just &quot;Date::Extract-&gt;extract($foo)&quot; will work.</p> <h2>FORMATS HANDLED</h2>
<ul> <li>&quot;today&quot;; &quot;tomorrow&quot;; &quot;yesterday&quot;</li> <li>&quot;last Friday&quot;; &quot;next Monday&quot;; &quot;previous Sat&quot;</li> <li>&quot;Monday&quot;; &quot;Mon&quot;</li> <li>&quot;November 13th, 1986&quot;; &quot;Nov 13, 1986&quot;</li> <li>&quot;13 November 1986&quot;; &quot;13 Nov 1986&quot;</li> <li>&quot;November 13th&quot;; &quot;Nov 13&quot;</li> <li>&quot;13 Nov&quot;; &quot;13th November&quot;</li> <li>&quot;1986/11/13&quot;; &quot;1986-11-13&quot;</li> <li>&quot;11-13-86&quot;; &quot;11/13/1986&quot;</li>
</ul> <h2>CAVEATS</h2>
<p>This module is <i>intentionally</i> very simple. Surprises are <i>not</i> welcome here.</p> <h2>SEE ALSO</h2>
<p>DateTime::Format::Natural, Time::ParseDate, Date::Manip</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Steven Schubiger for writing the fine DateTime::Format::Natural. We still use it, but it doesn't quite fill all the particular needs we have.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Date-Extract&gt; (or bug-Date-Extract@rt.cpan.org &lt;mailto:bug-Date-Extract@rt.cpan.org&gt;).</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p> <h2>AUTHOR</h2>
<p>Shawn M Moore, &lt;sartak@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Steven Haryanto &lt;stevenharyanto@gmail.com&gt;</li> <li>Jim Brandt &lt;jbrandt@bestpractical.com&gt;</li> <li>Alex Vandiver &lt;alex@chmrr.net&gt;</li> <li>Jesse Vincent &lt;jesse@bestpractical.com&gt;</li> <li>Thomas Sibley &lt;trs@bestpractical.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2007 by Best Practical Solutions.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
