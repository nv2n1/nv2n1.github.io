---
title: "Test2::Event::Plan(3)"
name: "test2-event-plan"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-plan/"
description: "Test2::Event::Plan – The event of a plan"
---

<p>Test2::Event::Plan – The event of a plan</p> <h2>DESCRIPTION</h2>
<p>Plan events are fired off whenever a plan is declared, done testing is called, or a subtext completes.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    use Test2::Event::Plan;
    my $ctx = context();
    # Plan for 10 tests to run
    my $event = $ctx-&gt;plan(10);
    # Plan to skip all tests (will exit 0)
    $ctx-&gt;plan(0, skip_all =&gt; "These tests need to be skipped");</code></pre><h2>ACCESSORS</h2>
<dl> 
<dt>$num = $plan-&gt;max</dt> 
<dd>Get the number of expected tests</dd> 
<dt>$dir = $plan-&gt;directive</dt> 
<dd>Get the directive (such as TODO, skip_all, or no_plan).</dd> 
<dt>$reason = $plan-&gt;reason</dt> 
<dd>Get the reason for the directive.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
