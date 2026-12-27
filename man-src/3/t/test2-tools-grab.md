---
title: "Test2::Tools::Grab(3)"
name: "test2-tools-grab"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-grab/"
description: "Test2::Tools::Grab – Temporarily intercept all events without adding a scope level."
---

<p>Test2::Tools::Grab – Temporarily intercept all events without adding a scope level.</p> <h2>DESCRIPTION</h2>
<p>This package provides a function that returns an object that grabs all events. Once the object is destroyed events will once again be sent to the main hub.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Grab;
    my $grab = grab();
    # Generate some events, they are intercepted.
    ok(1, "pass");
    ok(0, "fail");
    my $events_a = $grab-&gt;flush;
    # Generate some more events, they are intercepted.
    ok(1, "pass");
    ok(0, "fail");
    my $events_b = $grab-&gt;finish;</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$grab = <b>grab()</b></dt> 
<dd>This lets you intercept all events for a section of code without adding anything to your call stack. This is useful for things that are sensitive to changes in the stack depth.  <pre>    my $grab = grab();
        ok(1, 'foo');
        ok(0, 'bar');
    my $events = $grab-&gt;finish;
    is(@$events, 2, &quot;grabbed 2 events.&quot;);
    </pre> <p>If the $grab object is destroyed without calling finish(), it will automatically clean up after itself and restore the parent hub.</p>  <pre>    {
        my $grab = grab();
        # Things are grabbed
    }
    # Things are back to normal
    </pre> <p>By default the hub used has &quot;no_ending&quot; set to true. This will prevent the hub from enforcing that you issued a plan and ran at least 1 test. You can turn enforcement back one like this:</p>  <pre>    $grab-&gt;hub-&gt;set_no_ending(0);
    </pre> <p>With &quot;no_ending&quot; turned off, &quot;finish&quot; will run the post-test checks to enforce the plan and that tests were run. In many cases this will result in additional events in your events array.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Test2::Util::Grabber - The object constructed and returned by this tool.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
