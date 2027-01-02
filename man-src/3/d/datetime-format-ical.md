---
title: "DateTime::Format::ICal(3)"
name: "datetime-format-ical"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datetime-format-ical/"
description: "DateTime::Format::ICal – Parse and format iCal datetime and duration strings"
---

<p>DateTime::Format::ICal – Parse and format iCal datetime and duration strings</p> <h2>SYNOPSIS</h2>
<pre><code>  use DateTime::Format::ICal;
  my $dt = DateTime::Format::ICal-&gt;parse_datetime( '20030117T032900Z' );
  my $dur = DateTime::Format::ICal-&gt;parse_duration( '+P3WT4H55S' );
  # 20030117T032900Z
  DateTime::Format::ICal-&gt;format_datetime($dt);
  # +P3WT4H55S
  DateTime::Format::ICal-&gt;format_duration($dur);</code></pre><h2>DESCRIPTION</h2>
<p>This module understands the ICal date/time and duration formats, as defined in RFC 2445. It can be used to parse these formats in order to create the appropriate objects.</p> <h2>METHODS</h2>
<p>This class offers the following methods.</p>
<ul> <li>parse_datetime($string) <p>Given an iCal datetime string, this method will return a new &quot;DateTime&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>parse_duration($string) <p>Given an iCal duration string, this method will return a new &quot;DateTime::Duration&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>parse_period($string) <p>Given an iCal period string, this method will return a new &quot;DateTime::Span&quot; object.</p> <p>If given an improperly formatted string, this method may die.</p> </li> <li>parse_recurrence( recurrence =&gt; $string, ... ) <p>Given an iCal recurrence description, this method uses &quot;DateTime::Event::ICal&quot; to create a &quot;DateTime::Set&quot; object representing that recurrence. Any parameters given to this method beside &quot;recurrence&quot; will be passed directly to the &quot;DateTime::Event::ICal-&gt;recur&quot; method.</p> <p>If given an improperly formatted string, this method may die.</p> <p>This method accepts optional parameters &quot;dtstart&quot; and &quot;dtend&quot;. These parameters must be &quot;DateTime&quot; objects.</p> <p>The iCal spec requires that &quot;dtstart&quot; always be included in the recurrence set, unless this is an &quot;exrule&quot; statement. Since we don't know what kind of statement is being parsed, we do not include &quot;dtstart&quot; in the recurrence set.</p> </li> <li>format_datetime($datetime) <p>Given a &quot;DateTime&quot; object, this methods returns an iCal datetime string.</p> <p>The iCal spec requires that datetimes be formatted either as floating times (no time zone), UTC (with a 'Z' suffix) or with a time zone id at the beginning ('TZID=America/Chicago;...'). If this method is asked to format a &quot;DateTime&quot; object that has an offset-only time zone, then the object will be converted to the UTC time zone internally before formatting.</p> <p>For example, this code:</p>  <pre>    my $dt = DateTime-&gt;new( year =&gt; 1900, hour =&gt; 15, time_zone =&gt; '-0100' );
    print $ical-&gt;format_datetime($dt);
    </pre> <p>will print the string &quot;19000101T160000Z&quot;.</p> </li> <li>format_duration($duration) <p>Given a &quot;DateTime::Duration&quot; object, this methods returns an iCal duration string.</p> <p>The iCal standard does not allow for months or years in a duration, so if a duration for which &quot;delta_months()&quot; is not zero is given, then this method will die.</p> </li> <li>format_period($span) <p>Given a &quot;DateTime::Span&quot; object, this methods returns an iCal period string, using the format &quot;DateTime/DateTime&quot;.</p> </li> <li>format_period_with_duration($span) <p>Given a &quot;DateTime::Span&quot; object, this methods returns an iCal period string, using the format &quot;DateTime/Duration&quot;.</p> </li> <li>format_recurrence($arg [,$arg...] ) <p>This method returns a list of strings containing ICal statements. In scalar context it returns a single string which may contain embedded newlines.</p> <p>The argument can be a &quot;DateTime&quot; list, a &quot;DateTime::Span&quot; list, a &quot;DateTime::Set&quot;, or a &quot;DateTime::SpanSet&quot;.</p> <p>ICal &quot;DATE&quot; values are not supported. Whenever a date value is found, a &quot;DATE-TIME&quot; is generated.</p> <p>If a recurrence has an associated &quot;DTSTART&quot; or &quot;DTEND&quot;, those values must be formatted using &quot;format_datetime()&quot;. The &quot;format_recurrence()&quot; method will not do this for you.</p> <p>If a &quot;union&quot; or &quot;complement&quot; of recurrences is being formatted, they are assumed to have the same &quot;DTSTART&quot; value.</p> <p>Only &quot;union&quot; and &quot;complement&quot; operations are supported for recurrences. This is a limitation of the ICal specification.</p> <p>If given a set it cannot format, this method may die.</p> <p>Only &quot;DateTime::Set::ICal&quot; objects are formattable. A set may change class after some set operations:</p>  <pre>    $recurrence = $recurrence-&gt;union( $dt_set );
    # Ok - $recurrence still is a DT::Set::ICal
    $recurrence = $dt_set-&gt;union( $recurrence );
    # Not Ok! - $recurrence is a DT::Set now
    </pre> <p>The only unbounded recurrences currently supported are the ones generated by the &quot;DateTime::Event::ICal&quot; module.</p> <p>You can add ICal formatting support to a custom recurrence by using the &quot;DateTime::Set::ICal&quot; module:</p>  <pre>    $custom_recurrence =
        DateTime::Set::ICal-&gt;from_recurrence
            ( recurrence =&gt;
              sub { $_[0]-&gt;truncate( to =&gt; 'month' )-&gt;add( months =&gt; 1 ) }
            );
    $custom_recurrence-&gt;set_ical( include =&gt; [ 'FREQ=MONTHLY' ] );
    </pre> </li>
</ul> <h2>SUPPORT</h2>
<p>Support for this module is provided via the datetime@perl.org email list. See http://lists.perl.org/ for more details.</p> <h2>AUTHORS</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt; and Flavio Soibelmann Glock &lt;fglock@pucrs.br&gt;</p>
<p>Some of the code in this module comes from Rich Bowen's &quot;Date::ICal&quot; module.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 David Rolsky. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>datetime@perl.org mailing list</p>
<p>http://datetime.perl.org/</p>
