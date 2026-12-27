---
title: "Test2::Event::Pass(3)"
name: "test2-event-pass"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-pass/"
description: "Test2::Event::Pass – Event for a simple passing assertion"
---

<p>Test2::Event::Pass – Event for a simple passing assertion</p> <h2>DESCRIPTION</h2>
<p>This is an optimal representation of a passing assertion.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::API qw/context/;
    sub pass {
        my ($name) = @_;
        my $ctx = context();
        $ctx-&gt;pass($name);
        $ctx-&gt;release;
    }</code></pre><h2>SOURCE</h2>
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
