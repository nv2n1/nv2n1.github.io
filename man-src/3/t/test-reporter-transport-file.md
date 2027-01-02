---
title: "Test::Reporter::Transport::File(3)"
name: "test-reporter-transport-file"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-reporter-transport-file/"
description: "Test::Reporter::Transport::File – File transport for Test::Reporter"
---

<p>Test::Reporter::Transport::File – File transport for Test::Reporter</p> <h2>VERSION</h2>
<p>version 1.62</p> <h2>SYNOPSIS</h2>
<pre><code>    my $report = Test::Reporter-&gt;new(
        transport =&gt; 'File',
        transport_args =&gt; [ $dir ],
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module saves a Test::Reporter report to the specified directory (using the &quot;write&quot; method from Test::Reporter.</p>
<p>This lets you save reports during offline operation. The files may later be uploaded using &quot;Test::Reporter-&gt;read()&quot;.</p>

<pre>    Test::Reporter-&gt;new-&gt;read( $file )-&gt;send();
</pre> <h2>USAGE</h2>
<p>See Test::Reporter and Test::Reporter::Transport for general usage information.</p> <h3>Transport Arguments</h3>
<pre>    $report-&gt;transport_args( $dir );
</pre>
<p>This transport class must have a writeable directory as its argument.</p> <h2>METHODS</h2>
<p>These methods are only for internal use by Test::Reporter.</p> <h3>new</h3>
<pre>    my $sender = Test::Reporter::Transport::File-&gt;new( $dir );
</pre>
<p>The &quot;new&quot; method is the object constructor.</p> <h3>send</h3>
<pre>    $sender-&gt;send( $report );
</pre>
<p>The &quot;send&quot; method transmits the report.</p> <h2>AUTHORS</h2>
<ul> <li>Adam J. Foxson &lt;afoxson@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Kirrily &quot;Skud&quot; Robert &lt;skud@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Richard Soderberg &lt;rsod@cpan.org&gt;</li> <li>Kurt Starsinic &lt;Kurt.Starsinic@isinet.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Authors and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
