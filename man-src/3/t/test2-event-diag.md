---
title: "Test2::Event::Diag(3)"
name: "test2-event-diag"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-diag/"
description: "Test2::Event::Diag – Diag event type"
---

<p>Test2::Event::Diag – Diag event type</p> <h2>DESCRIPTION</h2>
<p>Diagnostics messages, typically rendered to STDERR.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    use Test2::Event::Diag;
    my $ctx = context();
    my $event = $ctx-&gt;diag($message);</code></pre><h2>ACCESSORS</h2>
<dl> 
<dt>$diag-&gt;message</dt> 
<dd>The message for the diag.</dd>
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
