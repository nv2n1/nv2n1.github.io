---
title: "Test2::Harness::Auditor::Watcher(3)"
name: "test2-harness-auditor-watcher"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-auditor-watcher/"
description: "Test2::Harness::Auditor::Watcher – Class to monitor events for a single job and pass judgement on the result."
---

<p>Test2::Harness::Auditor::Watcher – Class to monitor events for a single job and pass judgement on the result.</p> <h2>DESCRIPTION</h2>
<p>This module represents a per-job state tracker. This module sees every event and manages the state produced. In the end this tracker determines if a test job passed or failed, and why.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Harness::Auditor::Watcher;
    my $watcher = Test2::Harness::Auditor::Watcher-&gt;new();
    for my $event (@events) {
        $watcher-&gt;process($event);
    }
    print "Pass!" if $watcher-&gt;pass;
    print "Fail!" if $watcher-&gt;fail;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$int = $watcher-&gt;<b>assertion_count()</b></dt> 
<dd>Number of assertions that have been seen.</dd> 
<dt>$exit = $watcher-&gt;<b>exit()</b></dt> 
<dd>If the job has exited this will return the exit value (integer, 0 or greater). If the job has not exited yet (or at least if the watcher has not seen the exit event yet) this will return undef.</dd> 
<dt>$bool = $watcher-&gt;<b>fail()</b></dt> 
<dd>Returns true if the job has failed/is failing.</dd> 
<dt>@error_facets = $watcher-&gt;fail_error_facet_list</dt> 
<dd>Used internally to get a list of 'error' facets to inject into the harness_job_exit event.</dd> 
<dt>$file = $watcher-&gt;file</dt> 
<dd>If the test file is known this will return it (string). This will return undef if the file is not yet known.</dd> 
<dt>$string = $watcher-&gt;halt</dt> 
<dd>If the test was halted (bail-out) this will contain the human readible reason.</dd> 
<dt>$bool = $watcher-&gt;has_exit</dt> 
<dd>Check if the exit value is known.</dd> 
<dt>$bool = $watcher-&gt;has_plan</dt> 
<dd>Check if a plan has been seen.</dd> 
<dt>$job = $watcher-&gt;job</dt> 
<dd>If the job is known this will return the detailed structure of the job.</dd> 
<dt>$int = $watcher-&gt;nested</dt> 
<dd>If this watcher represents a subtest this will be an integer greater than 0, the top-level test is 0.</dd> 
<dt>$hash = $watcher-&gt;numbers</dt> 
<dd>This is an internal state tracking what test numbers have been seen. This is really only applicable in tests that produced TAP.</dd> 
<dt>$bool = $watcher-&gt;pass</dt> 
<dd>Check if the test job is passing.</dd> 
<dt>$plan_facet = $watcher-&gt;<b>plan()</b></dt> 
<dd>If the plan facet has been seen this will return it.</dd> 
<dt>$watcher-&gt;process($event);</dt> 
<dd>Modify the state based on the provided event.</dd> 
<dt>$watcher-&gt;subtest_fail_error_facet_list</dt> 
<dd>Used internally to get a list of 'error' facets to inject into the harness_job_exit event.</dd> 
<dt>$times = $watcher-&gt;<b>times()</b></dt> 
<dd>Retuns the Test2::Harness::Auditor::TimeTracker instance.</dd> 
<dt>$int = $watcher-&gt;<b>try()</b></dt> 
<dd>Sometimes a job is run more than once, in those cases this will be an integer greater than 0 representing the try. 0 is used for the first try.</dd>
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
