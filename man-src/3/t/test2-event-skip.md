---
title: "Test2::Event::Skip(3)"
name: "test2-event-skip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-skip/"
description: "Test2::Event::Skip – Skip event type"
---

<p>Test2::Event::Skip – Skip event type</p> <h2>DESCRIPTION</h2>
<p>Skip events bump test counts just like Test2::Event::Ok events, but they can never fail.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    use Test2::Event::Skip;
    my $ctx = context();
    my $event = $ctx-&gt;skip($name, $reason);</code></pre><p>or:</p><pre><code>    my $ctx   = context();
    my $event = $ctx-&gt;send_event(
        'Skip',
        name   =&gt; $name,
        reason =&gt; $reason,
    );</code></pre><h2>ACCESSORS</h2>
<dl> 
<dt>$reason = $e-&gt;reason</dt> 
<dd>The original true/false value of whatever was passed into the event (but reduced down to 1 or 0).</dd>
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
