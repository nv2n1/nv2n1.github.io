---
title: "Test::SharedFork(3)"
name: "test-sharedfork"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-sharedfork/"
description: "Test::SharedFork – fork test"
---

<p>Test::SharedFork – fork test</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More tests =&gt; 200;
    use Test::SharedFork;
    my $pid = fork();
    if ($pid == 0) {
        # child
        ok 1, "child $_" for 1..100;
    } elsif ($pid) {
        # parent
        ok 1, "parent $_" for 1..100;
        waitpid($pid, 0);
    } else {
        die $!;
    }</code></pre><h2>DESCRIPTION</h2>
<p>Test::SharedFork is utility module for Test::Builder.</p>
<p>This module makes <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) safety in your test case.</p>
<p>This module merges test count with parent process &amp; child process.</p> <h2>LIMITATIONS</h2>
<p>This version of the Test::SharedFork does not support ithreads, because threads::shared conflicts with Storable.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom slkjfd gmail.com&gt;</p>
<p>yappo</p> <h2>THANKS TO</h2>
<p>kazuhooku</p>
<p>konbuizm</p> <h2>SEE ALSO</h2>
<p>Test::TCP, Test::Fork, Test::MultiFork</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
