---
title: "iCal::Parser(3)"
name: "ical-parser"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ical-parser/"
description: "iCal::Parser – Parse iCalendar files into a data structure"
---

<p>iCal::Parser – Parse iCalendar files into a data structure</p> <h2>SYNOPSIS</h2>
<pre><code>  use iCal::Parser;
  my $parser=iCal::Parser-&gt;new();
  my $hash=$parser-&gt;parse($file);
  $parser-&gt;parse($another_file);
  my $combined=$parser-&gt;calendar;
  my $combined=iCal::Parser-&gt;new-&gt;parse(@files);
  my $combined=iCal::Parser-&gt;new-&gt;parse_files(@files);
  my $combined=iCal::Parser-&gt;new-&gt;parse_strings(@strings);</code></pre><h2>DESCRIPTION</h2>
<p>This module processes iCalendar (vCalendar 2.0) files as specified in RFC 2445 into a data structure. It handles recurrences (&quot;RRULE&quot;s), exclusions (&quot;EXDATE&quot;s), event updates (events with a &quot;RECURRENCE-ID&quot;), and nested data structures (&quot;ATTENDEES&quot; and &quot;VALARM&quot;s). It currently ignores the &quot;VTIMEZONE&quot;, &quot;VJOURNAL&quot; and &quot;VFREEBUSY&quot; entry types.</p>
<p>The data structure returned is a hash like the following:</p>

<pre>    {
      calendars=&gt;[\%cal, ...],
      events=&gt;{yyyy=&gt;{mm=&gt;{dd}=&gt;{UID=&gt;\%event}}
      todos=&gt;[\%todo, ...]
    }
</pre>
<p>That is, it contains an array of calendar hashes, a hash of events key by &quot;year=&gt;month=&gt;day=&gt;eventUID&quot;, and an array of todos.</p>
<p>Calendars, events and todos are &quot;rolled up&quot; version os the hashes returned from Text::vFile::asData, with dates replaced by &quot;DateTime&quot; objects.</p>
<p>During parsing, events in the input calendar are expanded out into multiple events, one per day covered by the event, as follows:</p>
<ul> <li>If the event is a one day &quot;all day&quot; event (in ical, the event is 24hrs long, starts at midnight on the day and ends a midnight of the next day), it contains no &quot;hour&quot; field and the &quot;allday&quot; field is set to 1.</li> <li>If the event is a recurrence (&quot;RRULE&quot;), one event per day is created as per the &quot;RRULE&quot; specification.</li> <li>If the event spans more than one day (the start and end dates are on different days, but does not contain an &quot;RRULE&quot;), it is expanded into multiple events, the first events end time is set to midnight, subsequent events are set to start at midnight and end at midnight the following day (same as an &quot;allday&quot; event, but the &quot;allday&quot; field is not set), and the last days event is set to run from midnight to the end time of the original multi-day event.</li> <li>If the event is an update (it contains a &quot;RECURRENCE-ID&quot;), the original event is updated. If the referenced event does not exist (e.g., it was deleted after the update), then the event is added as a new event.</li>
</ul>
<p>An example of each hash is below.</p> <h3>Calendar Hash</h3>
<pre>    {
        'X-WR-CALNAME' =&gt; 'Test',
        'index' =&gt; 1,
        'X-WR-RELCALID' =&gt; '7CCE8555-3516-11D9-8A43-000D93C45D90',
        'PRODID' =&gt; '-//Apple Computer\\, Inc//iCal 1.5//EN',
        'CALSCALE' =&gt; 'GREGORIAN',
        'X-WR-TIMEZONE' =&gt; 'America/New_York',
        'X-WR-CALDESC' =&gt; 'My Test Calendar',
        'VERSION' =&gt; '2.0'
    }
</pre> <h3>Event Hash</h3>
<p>Note that &quot;hours&quot; and &quot;allday&quot; are mutually exclusive in the actual data. The &quot;idref&quot; field contains the &quot;id&quot; of the calendar the event came from, which is useful if the hash was created from multiple calendars.</p>

<pre>    {
        'SUMMARY' =&gt; 'overnight',
        'hours' =&gt; '15.00',
        'allday' =&gt; 1,
        'UID' =&gt; '95CCBF98-3685-11D9-8CA5-000D93C45D90',
        'idref' =&gt; '7CCE8555-3516-11D9-8A43-000D93C45D90',
        'DTSTAMP' =&gt; \%DateTime,
        'DTEND' =&gt; \%DateTime,
        'DTSTART' =&gt; \%DateTime
        'ATTENDEE' =&gt; [
           {
              'CN' =&gt; 'Jay',
              'value' =&gt; 'mailto:jayl@my.server'
           },
          ],
          'VALARM' =&gt; [
            {
              'when' =&gt; \%DateTime,
              'SUMMARY' =&gt; 'Alarm notification',
              'ACTION' =&gt; 'EMAIL',
              'DESCRIPTION' =&gt; 'This is an event reminder',
              'ATTENDEE' =&gt; [
                 {
                   'value' =&gt; 'mailto:cpan@my.server'
                 }
              ]
           }
         ],
    }
</pre> <h3>Todo Hash</h3>
<pre>    {
        'URL' =&gt; 'mailto:me',
        'SUMMARY' =&gt; 'todo 1',
        'UID' =&gt; 'B78E68F2-35E7-11D9-9E64-000D93C45D90',
        'idref' =&gt; '7CCE8555-3516-11D9-8A43-000D93C45D90',
        'STATUS' =&gt; 'COMPLETED',
        'COMPLETED' =&gt; \%DateTime,
        'DTSTAMP' =&gt; \%DateTime,
        'PRIORITY' =&gt; '9',
        'DTSTART' =&gt; \%DateTime,
        'DUE' =&gt; \%DateTime,
        'DESCRIPTION' =&gt; 'not much',
        'VALARM' =&gt; [
           {
              'when' =&gt; \%DateTime,
              'ATTACH' =&gt; 'file://localhost/my-file',
              'ACTION' =&gt; 'PROCEDURE'
           }
        ],
    },
</pre> <h2>Methods</h2> <h3>new(%opt_args)</h3>
<p><i>Optional Arguments</i></p>
<dl> 
<dt>start {yyymmdd|DateTime}</dt> 
<dd>Only include events on or after &quot;yyymmdd&quot;. Defaults to Jan of this year.</dd> 
<dt>end {yyyymmdd|DateTime}</dt> 
<dd>Only include events before &quot;yyymmdd&quot;.</dd> 
<dt>no_events</dt> 
<dd>Don't include events in the output (todos only).</dd> 
<dt>no_todos</dt> 
<dd>Don't include todos in the output (events only).</dd> 
<dt>months n</dt> 
<dd>DateTime::Sets (used for calculating recurrences) are limited to approximately 200 entries. If an &quot;end&quot; date is not specified, the &quot;to&quot; date is set to the &quot;start&quot; date plus this many months. The default is 60.</dd> 
<dt>tz (string|DateTime::TimeZone)</dt> 
<dd>Use tz as timezone for date values. The default is 'local', which will adjust the parsed dates to the current timezone.</dd> 
<dt>debug</dt> 
<dd>Set to non-zero for some debugging output during processing.</dd>
</dl> <h3>parse({file|file_handle}+)</h3>
<p>Parse the input files or opened file handles and return the generated hash.</p>
<p>This function can be called mutitple times and the calendars will be merge into the hash, each event tagged with the unique id of its calendar.</p> <h3>parse_files({file|file_handle}+)</h3>
<p>Alias for parse()</p> <h3>parse_strings(string+)</h3>
<p>Parse the input strings (each assumed to be a valid iCalendar) and return the generated hash.</p> <h2>AUTHOR</h2>
<p>Rick Frankel, cpan@rickster.com</p> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p>Text::vFile::asData, DateTime::Set, DateTime::Span, iCal::Parser::SAX</p>
