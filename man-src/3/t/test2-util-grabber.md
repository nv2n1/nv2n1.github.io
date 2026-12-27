---
title: "Test2::Util::Grabber(3)"
name: "test2-util-grabber"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-grabber/"
description: "Test2::Util::Grabber – Object used to temporarily intercept all events."
---

<p>Test2::Util::Grabber – Object used to temporarily intercept all events.</p> <h2>DESCRIPTION</h2>
<p>Once created this object will intercept and stash all events sent to the shared Test2::Hub object. Once the object is destroyed, events will once again be sent to the shared hub.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2 qw/Core Grab/;
    my $grab = grab();
    # Generate some events, they are intercepted.
    ok(1, "pass");
    ok(0, "fail");
    my $events_a = $grab-&gt;flush;
    # Generate some more events, they are intercepted.
    ok(1, "pass");
    ok(0, "fail");
    # Same as flush, except it destroys the grab object.
    my $events_b = $grab-&gt;finish;</code></pre><p>After calling finish() the grab object is destroyed and $grab is set to undef. $events_a is an arrayref with the first two events. $events_b is an arrayref with the second two events.</p><h2>EXPORTS</h2>
<dl> 
<dt>$grab = <b>grab()</b></dt> 
<dd>This lets you intercept all events for a section of code without adding anything to your call stack. This is useful for things that are sensitive to changes in the stack depth.  <pre>    my $grab = grab();
        ok(1, 'foo');
        ok(0, 'bar');
    # $grab is magically undef after this.
    my $events = $grab-&gt;finish;
    is(@$events, 2, &quot;grabbed two events.&quot;);
    </pre> <p>When you call finish() the $grab object will automagically undef itself, but only for the reference used in the method call. If you have other references to the $grab object they will not be set to undef.</p> <p>If the $grab object is destroyed without calling finish(), it will automatically clean up after itself and restore the parent hub.</p>  <pre>    {
        my $grab = grab();
        # Things are grabbed
    }
    # Things are back to normal
    </pre> <p>By default the hub used has &quot;no_ending&quot; set to true. This will prevent the hub from enforcing that you issued a plan and ran at least one test. You can turn enforcement back one like this:</p>  <pre>    $grab-&gt;hub-&gt;set_no_ending(0);
    </pre> <p>With &quot;no_ending&quot; turned off, &quot;finish&quot; will run the post-test checks to enforce the plan and that tests were run. In many cases this will result in additional events in your events array.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$grab = $class-&gt;<b>new()</b></dt> 
<dd>Create a new grab object, immediately starts intercepting events.</dd> 
<dt>$ar = $grab-&gt;<b>flush()</b></dt> 
<dd>Get an arrayref of all the events so far, clearing the grab objects internal list.</dd> 
<dt>$ar = $grab-&gt;<b>events()</b></dt> 
<dd>Get an arrayref of all events so far. Does not clear the internal list.</dd> 
<dt>$ar = $grab-&gt;<b>finish()</b></dt> 
<dd>Get an arrayref of all the events, then destroy the grab object.</dd> 
<dt>$hub = $grab-&gt;<b>hub()</b></dt> 
<dd>Get the hub that is used by the grab event.</dd>
</dl> <h2>ENDING BEHAVIOR</h2>
<p>By default the hub used has &quot;no_ending&quot; set to true. This will prevent the hub from enforcing that you issued a plan and ran at least one test. You can turn enforcement back one like this:</p>

<pre>    $grab-&gt;hub-&gt;set_no_ending(0);
</pre>
<p>With &quot;no_ending&quot; turned off, &quot;finish&quot; will run the post-test checks to enforce the plan and that tests were run. In many cases this will result in additional events in your events array.</p> <h2>SEE ALSO</h2>
<p>Test2::Tools::Intercept - Accomplish the same thing, but using blocks instead.</p> <h2>SOURCE</h2>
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
