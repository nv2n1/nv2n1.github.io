---
title: "Test2::Manual::Tooling::Testing(3)"
name: "test2-manual-tooling-testing"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-tooling-testing/"
description: "Test2::Manual::Tooling::Testing – Tutorial on how to test your testing tools."
---

<p>Test2::Manual::Tooling::Testing – Tutorial on how to test your testing tools.</p> <h2>DESCRIPTION</h2>
<p>Testing your test tools used to be a complex and difficult prospect. The old tools such as Test::Tester and Test::Builder::Tester were limited, and fragile. Test2 on the other hand was designed from the very start to be easily tested! This tutorial shows you how.</p> <h2>THE HOLY GRAIL OF TESTING YOUR TOOLS</h2>
<p>The key to making Test2 easily testable (specially when compared to Test::Builder) is the &quot;intercept&quot; function.</p>

<pre>    use Test2::API qw/intercept/;
    my $events = intercept {
        ok(1, &quot;pass&quot;);
        ok(0, &quot;fail&quot;);
        diag(&quot;A diag&quot;);
    };
</pre>
<p>The intercept function lets you use any test tools you want inside a codeblock. No events or contexts generated within the intercept codeblock will have any effect on the outside testing state. The &quot;intercept&quot; function completely isolates the tools called within.</p>
<p><b>Note:</b> Plugins and things that affect global API state may not be fully isolated. &quot;intercept&quot; is intended specifically for event isolation.</p>
<p>The &quot;intercept&quot; function will return an arrayref containing all the events that were generated within the codeblock. You can now make any assertions you want about the events you expected your tools to generate.</p>

<pre>    [
        bless({...}, 'Test2::Event::Ok'),   # pass
        bless({...}, 'Test2::Event::Ok'),   # fail
        bless({...}, 'Test2::Event::Diag'), # Failure diagnostics (not always a second event)
        bless({...}, 'Test2::Event::Diag'), # custom 'A diag' message
    ]
</pre>
<p>Most test tools eventually produce one or more events. To effectively verify the events you get from intercept you really should read up on how events work Test2::Manual::Anatomy::Event. Once you know about events you can move on to the next section which points you at some helpers.</p> <h2>ADDITIONAL HELPERS</h2> <h3>Test2::Tools::Tester</h3>
<p>This is the most recent set of tools to help you test your events. To really understand these you should familiarize yourself with Test2::Manual::Anatomy::Event. If you are going to be writing anything more than the most simple of tools you should know how events work.</p>
<p>The Test2::Tools::Tester documentation is a good place for further reading.</p> <h3>Test2::Tools::HarnessTester</h3>
<p>The Test2::Tools::HarnessTester can export the summarize_events() tool. This tool lets you run your event arrayref through Test2::Harness so that you can get a pass/fail summary.</p>

<pre>    my $summary = summarize_events($events);
</pre>
<p>The summary looks like this:</p>

<pre>    {
        plan       =&gt; $plan_facet,         # the plan event facet
        pass       =&gt; $bool,               # true if the events result in a pass
        fail       =&gt; $bool,               # true if the events result in a fail
        errors     =&gt; $error_count,        # Number of error facets seen
        failures   =&gt; $failure_count,      # Number of failing assertions seen
        assertions =&gt; $assertion_count,    # Total number of assertions seen
    }
</pre> <h3>Test2::Tools::Compare</h3>
<p><b>DEPRECATED</b> These tools were written before the switch to faceted events. These will still work, but are no longer the recommended way to test your tools.</p>
<p>The Test2::Tools::Compare library exports a handful of extras to help test events.</p>
<dl> 
<dt>event $TYPE =&gt; ...</dt> 
<dd>Use in an array check against $events to check for a specific type of event with the properties you specify.</dd> 
<dt>fail_events $TYPE =&gt; ...</dt> 
<dd>Use when you expect a failing assertion of $TYPE. This will automatically check that the next event following it is a diagnostics message with the default failure text. <p><b>Note:</b> This is outdated as a single event may now possess both the failing assertion AND the failing text, such events will fail this test.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
