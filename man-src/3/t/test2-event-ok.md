---
title: "Test2::Event::Ok(3)"
name: "test2-event-ok"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-ok/"
description: "Test2::Event::Ok – Ok event type"
---

<p>Test2::Event::Ok – Ok event type</p> <h2>DESCRIPTION</h2>
<p>Ok events are generated whenever you run a test that produces a result. Examples are ok(), and is().</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    use Test2::Event::Ok;
    my $ctx = context();
    my $event = $ctx-&gt;ok($bool, $name, \@diag);</code></pre><p>or:</p><pre><code>    my $ctx   = context();
    my $event = $ctx-&gt;send_event(
        'Ok',
        pass =&gt; $bool,
        name =&gt; $name,
    );</code></pre><h2>ACCESSORS</h2>
<dl> 
<dt>$rb = $e-&gt;pass</dt> 
<dd>The original true/false value of whatever was passed into the event (but reduced down to 1 or 0).</dd> 
<dt>$name = $e-&gt;name</dt> 
<dd>Name of the test.</dd> 
<dt>$b = $e-&gt;effective_pass</dt> 
<dd>This is the true/false value of the test after TODO and similar modifiers are taken into account.</dd>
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
