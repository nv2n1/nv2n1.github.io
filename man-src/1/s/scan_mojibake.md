---

title: "scan_mojibake(1)"
name: "scan_mojibake"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan_mojibake/"
description: "scan_mojibake – scan Perl source and report bad character encoding"
---

<p>scan_mojibake – scan Perl source and report bad character encoding</p> <h2>VERSION</h2>
<p>version 1.3</p> <h2>SYNOPSIS</h2>
<pre><code> scan_mojibake [FILES|DIRS]</code></pre><h2>DESCRIPTION</h2>
<p>Standalone CLI wrapper for the Test::Mojibake module.</p>
<p>Does exactly the same as:</p>

<pre> perl -MTest::Mojibake -e 'all_files_encoding_ok(@ARGV)' bin/ lib/ t/*.t
</pre> <h2>EXAMPLE</h2>
<pre> $ scan_mojibake bin/ lib/ t/*.t
 1..14
 ok 1 - Mojibake test for bin/scan_mojibake
 ok 2 - Mojibake test for lib/Test/Mojibake.pm
 ok 3 - Mojibake test for t/00-load.t
 ok 4 - Mojibake test for t/01-bad-check.t
 ok 5 - Mojibake test for t/01-self-check.t
 ok 6 - Mojibake test for t/01-test-check.t
 ok 7 - Mojibake test for t/02-bad-source.t
 ok 8 - Mojibake test for t/02-good-source.t
 ok 9 - Mojibake test for t/03-bad-pod.t
 ok 10 - Mojibake test for t/03-good-pod.t
 ok 11 - Mojibake test for t/04-bom.t
 ok 12 - Mojibake test for t/05-encode.t
 ok 13 - Mojibake test for t/06-pp-vs-xs.t
 ok 14 - Mojibake test for t/07-broken-utf8.t
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Test::Mojibake</dd>
</dl> <h2>AUTHOR</h2>
<p>Stanislaw Pusep &lt;stas@sysd.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Stanislaw Pusep.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
