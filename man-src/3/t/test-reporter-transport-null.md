---
title: "Test::Reporter::Transport::Null(3)"
name: "test-reporter-transport-null"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-reporter-transport-null/"
description: "Test::Reporter::Transport::Null – Null transport for Test::Reporter"
---

<p>Test::Reporter::Transport::Null – Null transport for Test::Reporter</p> <h2>VERSION</h2>
<p>version 1.62</p> <h2>SYNOPSIS</h2>
<pre><code>    my $report = Test::Reporter-&gt;new(
        transport =&gt; 'Null',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a &quot;null&quot; transport option that does nothing when &quot;send()&quot; is called.</p> <h2>USAGE</h2>
<p>See Test::Reporter and Test::Reporter::Transport for general usage information.</p> <h2>AUTHORS</h2>
<ul> <li>Adam J. Foxson &lt;afoxson@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Kirrily &quot;Skud&quot; Robert &lt;skud@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Richard Soderberg &lt;rsod@cpan.org&gt;</li> <li>Kurt Starsinic &lt;Kurt.Starsinic@isinet.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Authors and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
