---
title: "Test2::Harness::Auditor::TimeTracker(3)"
name: "test2-harness-auditor-timetracker"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-auditor-timetracker/"
description: "Test2::Harness::Auditor::TimeTracker – Module that tracks timing data while an event stream is processed."
---

<p>Test2::Harness::Auditor::TimeTracker – Module that tracks timing data while an event stream is processed.</p> <h2>DESCRIPTION</h2>
<p>The timetracker module tracks timing data of an event stream. All events for a given job should be run through a timetracker, which can then give data on how long the test took in each of several stages.</p>
<dl> 
<dt>startup - Time from launch to first test event.</dt> 
 
<dt>events - Time spent generating test events.</dt> 
 
<dt>cleanup - Time from last test event to test exit.</dt> 
 
<dt>total - Total time.</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Auditor::TimeTracker;
    my $tracker = Test2::Harness::Auditor::TimeTracker-&gt;new();
    my $assert_count = 0;
    for my $event (@events) {
        my $facet_data = $events-&gt;facet_data;
        $assert_count++ if $facet_data-&gt;{assert};
        $tracker-&gt;process($event, $facet_data, $assert_count);
    }
    print $tracker-&gt;summary;
    # Startup: 0.00708s | Events: 0.00000s | Cleanup: 0.10390s | Total: 0.11098s</code></pre><h2>METHODS</h2>
<dl> 
<dt>$tracker-&gt;process($event, $facet_data, $assert_count)</dt> 
 
<dt>$tracker-&gt;process($event, undef, $assert_count)</dt> 
<dd>TimeTracker builds its state from multiple events, each event should be processed by this method. <p>The second argument is optional, if no facet_data is provided it will pull the facet_data from the event itself. This is mainly a micro-optimization to avoid calling the facet_data() method on the event multiple times if you have already called it.</p> </dd> 
<dt>$bool = $tracker-&gt;<b>useful()</b></dt> 
<dd>Returns true if there is any useful data to display.</dd> 
<dt>$totals = $tracker-&gt;<b>totals()</b></dt> 
<dd>Returns the totals like this:  <pre>    {
        # Raw numbers
        startup =&gt; ...,
        events  =&gt; ...,
        cleanup =&gt; ...,
        total   =&gt; ...,
        # Human friendly versions
        h_startup =&gt; ...,
        h_events  =&gt; ...,
        h_cleanup =&gt; ...,
        h_total   =&gt; ...,
    }
    </pre> </dd> 
<dt>$source = $tracker-&gt;<b>source()</b></dt> 
<dd>This method returns the data from which the totals are derived.  <pre>    {
        start =&gt; ...,    # timestamp of the job starting
        stop  =&gt; ...,    # timestamp of the job ending
        first =&gt; ...,    # timestamp of the first non-harness event
        last  =&gt; ...,    # timestamp of the last non-harness event
        # These are event_id's of the events that provided the above stamps.
        start_id    =&gt; ...,
        stop_id     =&gt; ...,
        first_id    =&gt; ...,
        last_id     =&gt; ...,
        complete_id =&gt; ...,
    }
    </pre> </dd> 
<dt>$data = $tracker-&gt;data_dump</dt> 
<dd>This dumps the totals and source data:  <pre>    {
        totals =&gt; $tracker-&gt;totals,
        source =&gt; $tracker-&gt;source,
    }
    </pre> </dd> 
<dt>$string = $tracker-&gt;summary</dt> 
<dd>This produces a summary string of the totals data:  <pre>    Startup: 0.00708s | Events: 0.00000s | Cleanup: 0.10390s | Total: 0.11098s
    </pre> <p>Fields that have no data will be ommited from the string.</p> </dd> 
<dt>$table = $tracker-&gt;table</dt> 
<dd>Returns this structure that is good for use in Term::Table.  <pre>    {
        header =&gt; [&quot;Phase&quot;, &quot;Time&quot;, &quot;Raw&quot;, &quot;Explanation&quot;],
        rows   =&gt; [
            ['startup', $human_readible, $raw, &quot;Time from launch to first test event.&quot;],
            ['events',  $human_radible,  $raw, 'Time spent generating test events.'],
            ['cleanup', $human_radible,  $raw, 'Time from last test event to test exit.'],
            ['total',   $human_radible,  $raw, 'Total time.'],
        ],
    }
    </pre> </dd> 
<dt>@items = $tracker-&gt;<b>job_fields()</b></dt> 
<dd>This is used to obtain extra data to attach to the job completion event.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
