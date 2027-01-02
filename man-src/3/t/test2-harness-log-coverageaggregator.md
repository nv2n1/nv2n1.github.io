---
title: "Test2::Harness::Log::CoverageAggregator(3)"
name: "test2-harness-log-coverageaggregator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-log-coverageaggregator/"
description: "Test2::Harness::Log::CoverageAggregator – Module for aggregating coverage data from a stream of events."
---

<p>Test2::Harness::Log::CoverageAggregator – Module for aggregating coverage data from a stream of events.</p> <h2>DESCRIPTION</h2>
<p>This module takes a stream of events and produces aggregated coverage data.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Log::CoverageAggregator;
    my $agg = Test2::Harness::Log::CoverageAggregator-&gt;new();
    while (my $e = $log-&gt;next_event) {
        $agg-&gt;process_event($e);
    }
    # Get a structure like { source_file =&gt; { source_method =&gt; $touched_count, ... }, ...}
    my $touched_source = $agg-&gt;touched;
    # Get a structure like
    # {
    #     files =&gt; {total =&gt; 5,  tested =&gt; 2},
    #     subs  =&gt; {total =&gt; 20, tested =&gt; 12},
    #     untested =&gt; {files =&gt; \@file_list, subs =&gt; {file =&gt; \@sub_list, ...}},
    # }
    my $metrics = $agg-&gt;metrics;</code></pre><h2>METHODS</h2> <h3>IMPLEMENTABLE IN SUBLCASSES</h3>
<p>If you implement these in a subclass they will be called for you at the proper times, making subclassing much easier. In most cases you can avoid overriding <b>process_event()</b>.</p>
<dl> 
<dt>$agg-&gt;start_test($test, $event)</dt> 
<dd>This is called once per test when it starts. <p><b>Note:</b> If a test is run more than once (re-run) it will start and stop again for each re-run. The event is also provided as an argument so that you can check for a try-id or similar in the event that re-runs matter to you.</p> </dd> 
<dt>$agg-&gt;stop_test($test, $event)</dt> 
<dd>This is called once per test when it stops. <p><b>Note:</b> If a test is run more than once (re-run) it will start and stop again for each re-run. The event is also provided as an argument so that you can check for a try-id or similar in the event that re-runs matter to you.</p> </dd> 
<dt>$agg-&gt;record_coverage($test, $coverage_data, $event)</dt> 
<dd>This is called once per coverage event (there can be several in a test, specially if it forks or uses threads). <p>In most cases you probably want to leave this unimplemented and implement the touch() method instead of iterating over the coverage structure yourself.</p> </dd> 
<dt>$agg-&gt;touch(source =&gt; $file, sub =&gt; $sub, test =&gt; $test, manager_data =&gt; $mdata, event =&gt; $event)</dt> 
<dd>Every touch applied to a source file (and sub) will trigger this method call.</dd>
</dl> <dl> 
<dt>source =&gt; $file</dt> 
<dd>The source file that was touched</dd> 
<dt>sub =&gt; $sub</dt> 
<dd>The source subroutine that was touched. <b>Note:</b> This may be '&lt;&gt;' if the source file was opened via open() or '*' if code outside of a subroutine was executed by the test.</dd> 
<dt>test =&gt; $test</dt> 
<dd>The test file that did the touching.</dd> 
<dt>manager_data =&gt; $mdata</dt> 
<dd>If the test file makes use of a source manager to attach extra data to coverage, this is where that data will be. A good example would be test suites that use tools similar to Test::Class or Test::Class::Moose where all tests are run in methods and you want to track what test method does the touching. Please note that this level of coverage tracking is not automatic.</dd> 
<dt>event =&gt; $event</dt> 
<dd>The full event being processed.</dd>
</dl>  <h3>PUBLIC API</h3>
<dl> 
<dt>$agg-&gt;process_event($event)</dt> 
<dd>Process the event, aggregating any coverage info it may contain.</dd> 
<dt>$touched = $add-&gt;<b>touched()</b></dt> 
<dd>Returns the following structure, which tells you how many times a specific source file's subroutines were called. There are also &quot;special&quot; subroutines '&lt;&gt;' and '*' which mean &quot;file was opened via open&quot; and &quot;code outside of a subroutine&quot;.  <pre>    {
        source_file =&gt; {
            source_method =&gt; $touched_count,
            ...
        },
        ...
    }
    </pre> </dd> 
<dt>$metrics = $agg-&gt;<b>build_metrics()</b></dt> 
 
<dt>$metrics = $agg-&gt;build_metrics(exclude_private =&gt; $BOOL)</dt> 
<dd>Will build metrics, and include them in the output from &quot;$agg-&gt;coverage()&quot; next time it is called. <p>The &quot;exclude_private&quot; option, when set to true, will exclude any method that beings with an underscore from the coverage metrics and untested sub list.</p> <p>Metrics:</p>  <pre>    {
        files =&gt; {total =&gt; 20, tested =&gt; 18},
        subs  =&gt; {total =&gt; 80, tested =&gt; 70},
        untested =&gt; {
            files =&gt; \@file_list,
            subs =&gt; {
                file =&gt; \@sub_list,
                ...
            }
        },
    }
    </pre> </dd>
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
