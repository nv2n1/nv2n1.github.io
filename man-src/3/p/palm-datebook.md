---
title: "Palm::Datebook(3)"
name: "palm-datebook"
section: "3"
letter: "p"
url: "/docs/linux/man/3-palm-datebook/"
description: "Palm::Datebook – Handler for Palm OS DateBook and Calendar databases"
---

<p>Palm::Datebook – Handler for Palm OS DateBook and Calendar databases</p> <h2>VERSION</h2>
<p>This document describes version 1.400 of Palm::Datebook, released March 14, 2015 as part of Palm version 1.400.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Palm::Datebook;</code></pre><h2>DESCRIPTION</h2>
<p>The Datebook PDB handler is a helper class for the Palm::PDB package. It parses DateBook and Calendar databases.</p> <h3>AppInfo block</h3>
<p>The AppInfo block begins with standard category support. See Palm::StdAppInfo for details.</p> <h3>Sort block</h3>
<pre>    $pdb-&gt;{sort}
</pre>
<p>This is a scalar, the raw data of the sort block.</p> <h3>Records</h3>
<pre>    $record = $pdb-&gt;{records}[N]
    $record-&gt;{day}
    $record-&gt;{month}
    $record-&gt;{year}
</pre>
<p>The day, month and year of the event. The day and month start at 1 (<i>i.e.</i>, for January, &quot;$record-&gt;{month}&quot; is set to 1). The year is a four-digit number (for dates in 2001, &quot;$record-&gt;{year}&quot; is &quot;2001&quot;).</p>
<p>For repeating events, these fields specify the first date at which the event occurs.</p>

<pre>    $record-&gt;{start_hour}
    $record-&gt;{start_minute}
    $record-&gt;{end_hour}
    $record-&gt;{end_minute}
</pre>
<p>The start and end times of the event. For untimed events, all of these are 0xff.</p>

<pre>    $record-&gt;{when_changed}
</pre>
<p>This is defined and true iff the &quot;when info&quot; for the record has changed. I don't know what this means.</p>

<pre>    $record-&gt;{alarm}{advance}
    $record-&gt;{alarm}{unit}
</pre>
<p>If the record has an alarm associated with it, the %{$record-&gt;{alarm}} hash exists. The &quot;unit&quot; subfield is an integer: 0 for minutes, 1 for hours, 2 for days. The &quot;advance&quot; subfield specifies how many units before the event the alarm should ring. <i>e.g.</i>, if &quot;unit&quot; is 1 and &quot;advance&quot; is 5, then the alarm will sound 5 hours before the event.</p>
<p>If &quot;advance&quot; is -1, then there is no alarm associated with this event. New records created via &quot;new_Record&quot; have a 10 minute alarm set by default. &quot;undef $record-&gt;{alarm}&quot; to remove this alarm before writing. An alarm icon will still show up in the Datebook if the &quot;alarm&quot; field exists, even with &quot;advance&quot; set to -1.</p>

<pre>    %{ $record-&gt;{repeat} }
</pre>
<p>This exists iff this is a repeating event.</p>

<pre>    $record-&gt;{repeat}{type}
</pre>
<p>An integer which specifies the type of repeat:</p>
<dl> 
<dt>0</dt> 
<dd>no repeat.</dd> 
<dt>1</dt> 
<dd>a daily event, one that occurs every day.</dd> 
<dt>2</dt> 
<dd>a weekly event, one that occurs every week on the same day(s). An event may occur on several days every week, <i>e.g.</i>, every Monday, Wednesday and Friday. <p>For weekly events, the following fields are defined:</p>  <pre>    @{ $record-&gt;{repeat}{repeat_days} }
    </pre> <p>This is an array of 7 elements; each element is true iff the event occurs on the corresponding day. Element 0 is Sunday, element 1 is Monday, and so forth.</p>  <pre>    $record-&gt;{repeat}{start_of_week}
    </pre> <p>Day the week starts on (0 for Sunday, 1 for Monday). This affects the phase of events that repeat every 2nd (or more) Sunday.</p> </dd> 
<dt>3</dt> 
<dd>a &quot;monthly by day&quot; event, <i>e.g.</i>, one that occurs on the second Friday of every month. <p>For &quot;monthly by day&quot; events, the following fields are defined:</p>  <pre>    $record-&gt;{repeat}{weeknum}
    </pre> <p>The number of the week on which the event occurs. 0 means the first week of the month, 1 means the second week of the month, and so forth. A value of 5 means that the event occurs on the last week of the month.</p>  <pre>    $record-&gt;{repeat}{daynum}
    </pre> <p>An integer, the day of the week on which the event occurs. 0 means Sunday, 1 means Monday, and so forth.</p> </dd> 
<dt>4</dt> 
<dd>a &quot;monthly by date&quot; event, <i>e.g.</i>, one that occurs on the 12th of every month.</dd> 
<dt>5</dt> 
<dd>a yearly event, <i>e.g.</i>, one that occurs every year on December 25th.  <pre>    $record-&gt;{repeat}{frequency}
    </pre> <p>Specifies the frequency of the repeat. For instance, if the event is a daily one, and $record-&gt;{repeat}{frequency} is 3, then the event occurs every 3 days.</p> </dd>
</dl>

<pre>    $record-&gt;{repeat}{unknown}
</pre>
<p>I don't know what this is.</p>

<pre>    $record-&gt;{repeat}{end_day}
    $record-&gt;{repeat}{end_month}
    $record-&gt;{repeat}{end_year}
</pre>
<p>The last day, month and year on which the event occurs.</p>

<pre>    @{ $record-&gt;{exceptions} }
    $day   = $record-&gt;{exceptions}[N][0]
    $month = $record-&gt;{exceptions}[N][1]
    $year  = $record-&gt;{exceptions}[N][2]
</pre>
<p>If there are any exceptions to a repeating event, <i>e.g.</i> a weekly meeting that was cancelled one time, then the @{$record-&gt;{exceptions}} array is defined.</p>
<p>Each element in this array is a reference to an anonymous array with three elements: the day, month, and year of the exception.</p>

<pre>    $record-&gt;{description}
</pre>
<p>A text string, the description of the event.</p>

<pre>    $record-&gt;{location}
</pre>
<p>A text string, the location (if any) of the event (Calendar database only).</p>

<pre>    $record-&gt;{note}
</pre>
<p>A text string, the note (if any) attached to the event.</p>

<pre>    %{ $record-&gt;{timezone} }
</pre>
<p>This exists iff a time zone has been set for the event.</p>

<pre>    $record-&gt;{timezone}{name}
</pre>
<p>The time zone name, <i>e.g.</i>, &quot;London&quot; or &quot;San Francisco&quot;.</p>

<pre>    $record-&gt;{timezone}{country}
</pre>
<p>The country the time zone is in. This is an integer defined in Core/System/PalmLocale.h.</p>

<pre>    $record-&gt;{timezone}{offset}
</pre>
<p>This gives the offset from UTC, in minutes, of the time zone.</p>

<pre>    $record-&gt;{timezone}{dst_adjustment}
</pre>
<p>This gives the additional offset while daylight savings time is in effect. The offset from UTC is $record-&gt;{timezone}{offset} + $record-&gt;{timezone}{dst_adjustment} (actually only 0 or 60 are used).</p>

<pre>    $record-&gt;{timezone}{custom}
</pre>
<p>Should indicate whether this location was created by the user, though this always seems to be true.</p>

<pre>    $record-&gt;{timezone}{flags}
</pre>
<p>Reserved flags.</p>

<pre>    $record-&gt;{timezone}{start_hour}
    $record-&gt;{timezone}{start_daynum}
    $record-&gt;{timezone}{start_weeknum}
    $record-&gt;{timezone}{start_month}
    $record-&gt;{timezone}{end_hour}
    $record-&gt;{timezone}{end_daynum}
    $record-&gt;{timezone}{end_weeknum}
    $record-&gt;{timezone}{end_month}
</pre>
<p>These define the period during which daylight savings time is in effect if $record-&gt;{timezone}{dst_adjustment} is non-zero. daynum specifies the day of week (0=Sunday, 6=Saturday) and weeknum specifies the week of month (0=1st, 3=4th, 4=last), analagously to the &quot;monthly by day&quot; repeating event. <i>e.g.</i>, The &quot;London&quot; time zone has DST starting on the last Sunday of March, which is indicated with start_daynum=0 (Sunday), start_weeknum=4 (last week of the month), and start_month=3 (March).</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $pdb = new Palm::Datebook;
  $pdb = new Palm::Datebook({app =&gt; 'Calendar'});
</pre>
<p>Create a new PDB, initialized with the various Palm::Datebook fields and an empty record list. Creates a Datebook PDB by default. Specify the app parameter as 'Calendar' to create a Calendar PDB.</p> <h3>new_Record</h3>
<pre>  $record = $pdb-&gt;new_Record;
</pre>
<p>Creates a new Datebook record, with blank values for all of the fields.</p>
<p>&quot;new_Record&quot; does <b>not</b> add the new record to $pdb. For that, you want &quot;$pdb-&gt;append_Record&quot;.</p> <h2>SEE ALSO</h2>
<p>Palm::PDB</p>
<p>Palm::StdAppInfo</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Palm::Datebook requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHORS</h2>
<p>Andrew Arensburger &quot;&lt;arensb AT ooblick.com&gt;&quot;</p>
<p>Currently maintained by Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Palm AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Palm&gt;.</p>
<p>You can follow or contribute to p5-Palm's development at &lt;https://github.com/madsen/p5-Palm&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Andrew Arensburger &amp; Alessandro Zummo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
