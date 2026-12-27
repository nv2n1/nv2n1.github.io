---
title: "Test2::Event::Encoding(3)"
name: "test2-event-encoding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-encoding/"
description: "Test2::Event::Encoding – Set the encoding for the output stream"
---

<p>Test2::Event::Encoding – Set the encoding for the output stream</p> <h2>DESCRIPTION</h2>
<p>The encoding event is generated when a test file wants to specify the encoding to be used when formatting its output. This event is intended to be produced by formatter classes and used for interpreting test names, message contents, etc.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    use Test2::Event::Encoding;
    my $ctx = context();
    my $event = $ctx-&gt;send_event('Encoding', encoding =&gt; 'UTF-8');</code></pre><h2>METHODS</h2>
<p>Inherits from Test2::Event. Also defines:</p>
<dl> 
<dt>$encoding = $e-&gt;encoding</dt> 
<dd>The encoding being specified.</dd>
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
