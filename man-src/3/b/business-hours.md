---
title: "Business::Hours(3)"
name: "business-hours"
section: "3"
letter: "b"
url: "/docs/linux/man/3-business-hours/"
description: "Business::Hours – Calculate business hours in a time period"
---

<p>Business::Hours – Calculate business hours in a time period</p> <h2>SYNOPSIS</h2>
<pre><code>  use Business::Hours;
  my $hours = Business::Hours-&gt;new();    
  # Get a Set::IntSpan of all the business hours in the next week.
  # use the default business hours of 9am to 6pm localtime.
  $hours-&gt;for_timespan( Start =&gt; time(), End =&gt; time()+(86400*7) );</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple tool for calculating business hours in a time period. Over time, additional functionality will be added to make it easy to calculate the number of business hours between arbitrary dates.</p> <h2>USAGE</h2> <h3>new</h3>
<p>Creates a new Business::Hours object. Takes no arguments.</p> <h3>business_hours HASH</h3>
<p>Gets / sets the business hours for this object. Takes a hash (NOT a hash reference) of the form:</p>

<pre>    my %hours = (
        0 =&gt; { Name     =&gt; 'Sunday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
        1 =&gt; { Name     =&gt; 'Monday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
        ....
        6 =&gt; { Name     =&gt; 'Saturday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
    );
</pre>
<p>Start and End times are of the form HH:MM. Valid times are from 00:00 to 23:59. If your hours are from 9am to 6pm, use Start =&gt; '9:00', End =&gt; '18:00'. A given day MUST have a start and end time OR may declare both Start and End to be undef, if there are no valid hours on that day.</p>
<p>You can use the array Breaks to mark interruptions between Start/End (for instance lunch hour). It's an array of periods, each with a Start and End time:</p>

<pre>    my %hours = (
        0 =&gt; { Name     =&gt; 'Sunday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM',
               Breaks  =&gt; [ 
                             { Start    =&gt; 'HH:MM',
                             End      =&gt; 'HH:MM' },
                             { Start    =&gt; 'HH:MM',
                             End      =&gt; 'HH:MM' },
                           ],
        1 =&gt; { Name     =&gt; 'Monday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
        ....
        6 =&gt; { Name     =&gt; 'Saturday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
    );
</pre>
<p>Note that the ending time is really &quot;what is the first minute we're closed. If you specify an &quot;End&quot; of 18:00, that means that at 6pm, you are closed. The last business second was 17:59:59.</p>
<p>As well, you can pass information about holidays using key 'holidays' and an array reference value, for example:</p>

<pre>    $hours-&gt;business_hours(
        0 =&gt; { Name     =&gt; 'Sunday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
        ....
        6 =&gt; { Name     =&gt; 'Saturday',
               Start    =&gt; 'HH:MM',
               End      =&gt; 'HH:MM' },
        holidays =&gt; [qw(01-01 12-25 2009-05-08)],
    );
</pre>
<p>Read more about holidays specification below in holidays.</p> <h3>preprocess_business_hours</h3>
<p>Checks and transforms business hours data. No need to call it.</p> <h3>holidays ARRAY</h3>
<p>Gets / sets holidays for this object. Takes an array where each element is ether 'MM-DD' or 'YYYY-MM-DD'.</p>
<p>Specification with year defined may be required when a holiday matches Sunday or Saturday. In many countries days are shifted in such case.</p>
<p>Holidays can be set via business_hours method as well, so you can use this feature without changing your code.</p> <h3>for_timespan HASH</h3>
<p>Takes a hash with the following parameters:</p>
<dl> 
<dt>Start</dt> 
<dd>The start of the period in question in seconds since the epoch</dd> 
<dt>End</dt> 
<dd>The end of the period in question in seconds since the epoch</dd>
</dl>
<p>Returns a Set::IntSpan of business hours for this period of time.</p> <h3>between START, END</h3>
<p>Returns the number of business seconds between START and END Both START and END should be specified in seconds since the epoch.</p>
<p>Returns -1 if START or END are outside the calculated business hours.</p> <h3>first_after START</h3>
<p>Returns START if START is within business hours. Otherwise, returns the next business second after START. START should be specified in seconds since the epoch.</p>
<p>Returns -1 if it can't find any business hours within thirty days.</p> <h3>add_seconds START, SECONDS</h3>
<p>Returns a time SECONDS business seconds after START. START should be specified in seconds since the epoch.</p>
<p>Returns -1 if it can't find any business hours within thirty days.</p> <h2>BUGS</h2>
<p>Yes, most likely. Please report them to bug-business-hours@rt.cpan.org.</p> <h2>AUTHOR</h2>
<p>Jesse Vincent, jesse@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2008 Best Practical Solutions, LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
