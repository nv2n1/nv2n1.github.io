---
title: "Test2::Tools::HarnessTester(3)"
name: "test2-tools-harnesstester"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-harnesstester/"
description: "Test2::Tools::HarnessTester – Run events through a harness for a summary"
---

<p>Test2::Tools::HarnessTester – Run events through a harness for a summary</p> <h2>DESCRIPTION</h2>
<p>This tool allows you to process events through the Test2::Harness auditor. The main benefit here is to get a pass/fail result, as well as counts for assertions, failures, and errors.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V0;
    use Test2::API qw/intercept/;
    use Test2::Tools::HarnessTester qw/summarize_events/;
    my $events = intercept {
        ok(1, "pass");
        ok(2, "pass gain");
        done_testing;
    };
    is(
        summarize_events($events),
        {
            # Each of these is the negation of the other, no need to check both
            pass       =&gt; 1,
            fail       =&gt; 0,
            # The plan facet, see Test2::EventFacet::Plan
            plan       =&gt; {count =&gt; 2},
            # Statistics
            assertions =&gt; 2,
            errors     =&gt; 0,
            failures   =&gt; 0,
        }
    );</code></pre><h2>EXPORTS</h2> <h3>$summary = summarize_events($events)</h3>
<p>This takes an arrayref of events, such as that produced by &quot;intercept {...}&quot; from Test2::API. The result is a hashref that summarizes the results of the events as processed by Test2::Harness, specifically the Test2::Harness::Auditor::Watcher module.</p>
<p>Fields in the summary hash:</p>
<dl> 
<dt>pass =&gt; $BOOL</dt> 
 
<dt>fail =&gt; $BOOL</dt> 
<dd>These are negatives of eachother. These represent the pass/fail state after processing the events. When one is true the other should be false. These are normalized to 1 and 0.</dd> 
<dt>plan =&gt; $HASHREF</dt> 
<dd>If a plan was provided this will have the Test2::EventFacet::Plan facet, but as a hashref, not a blessed instance. <p><b>Note:</b> This is reference to the original data, not a copy, if you modify it you will modify the event as well.</p> </dd> 
<dt>assertions =&gt; $INT</dt> 
<dd>Count of assertions made.</dd> 
<dt>errors =&gt; $INT</dt> 
<dd>Count of errors seen.</dd> 
<dt>failures =&gt; $INT</dt> 
<dd>Count of failures seen.</dd>
</dl> <h3>$path = <b>make_example_dir()</b></h3>
<p>This will create a temporary directory with 't', 't2', and 'xt' subdirectories each of which will contain a single passing test.</p>
<p>This is re-exported from App::Yath::Tester.</p> <h2>SOURCE</h2>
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
