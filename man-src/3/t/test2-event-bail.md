---
title: "Test2::Event::Bail(3)"
name: "test2-event-bail"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-bail/"
description: "Test2::Event::Bail – Bailout!"
---

<p>Test2::Event::Bail – Bailout!</p> <h2>DESCRIPTION</h2>
<p>The bailout event is generated when things go horribly wrong and you need to halt all testing in the current file.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    use Test2::Event::Bail;
    my $ctx = context();
    my $event = $ctx-&gt;bail('Stuff is broken');</code></pre><h2>METHODS</h2>
<p>Inherits from Test2::Event. Also defines:</p>
<dl> 
<dt>$reason = $e-&gt;reason</dt> 
<dd>The reason for the bailout.</dd>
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
