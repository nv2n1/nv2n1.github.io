---
title: "Test2::Warnings(3)"
name: "test2-warnings"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-warnings/"
description: "Test2::Warnings – Test for warnings and the lack of them"
---

<p>Test2::Warnings – Test for warnings and the lack of them</p> <h2>VERSION</h2>
<p>version 0.038</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::V0;
    use Test::Warnings;
    pass('yay!');
    done_testing;</code></pre><p>emits TAP:</p><pre><code>    ok 1 - yay!
    ok 2 - no (unexpected) warnings (via done_testing)
    1..2</code></pre><p>and:</p><pre><code>    use Test::More tests =&gt; 3;
    use Test::Warnings 0.005 ':all';
    pass('yay!');
    like(warning { warn "oh noes!" }, qr/^oh noes/, 'we warned');</code></pre><p>emits TAP:</p><pre><code>    ok 1 - yay!
    ok 2 - we warned
    ok 3 - no (unexpected) warnings (via END block)
    1..3</code></pre><h2>DESCRIPTION</h2>
<p>See Test::Warnings for full documentation.</p>
<p>For now, this is a simple wrapper around Test::Warnings, but there is a plan to make this a full port and eject all the old Test::Builder compatibility and use the Test2 suite correctly.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Test-Warnings&gt; (or bug-Test-Warnings@rt.cpan.org &lt;mailto:bug-Test-Warnings@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/perl-qa.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#perl&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#perl-qa&gt;.</p>
<p>I am also usually active on irc, as 'ether' at &quot;irc.perl.org&quot; and &quot;irc.libera.chat&quot;.</p> <h2>AUTHOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013 by Karen Etheridge.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
