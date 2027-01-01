---
title: "Test::Mojibake(3)"
name: "test-mojibake"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mojibake/"
description: "Test::Mojibake – check your source for encoding misbehavior."
---

<p>Test::Mojibake – check your source for encoding misbehavior.</p> <h2>VERSION</h2>
<p>version 1.3</p> <h2>SYNOPSIS</h2>
<pre><code>    # Test::Mojibake lets you check for inconsistencies in source/documentation encoding, and report its results in standard Test::Simple fashion.
    no strict 'vars';
    use Test::Mojibake;
    file_encoding_ok($file, 'Valid encoding');
    done_testing($num_tests);</code></pre><h2>DESCRIPTION</h2>
<p>Many modern text editors automatically save files using UTF-8 codification, however, perl interpreter does not expects it <i>by default</i>. Whereas this does not represent a big deal on (most) backend-oriented programs, Web framework (Catalyst &lt;http://www.catalystframework.org/&gt;, Mojolicious &lt;http://mojolicio.us/&gt;) based applications will suffer of so-called Mojibake &lt;http://en.wikipedia.org/wiki/Mojibake&gt; (lit. &quot;unintelligible sequence of characters&quot;).</p>
<p>Even worse: if an editor saves BOM (Byte Order Mark, &quot;U+FEFF&quot; character in Unicode) at the start of the script with executable bit set (on Unix systems), it won't execute at all, due to shebang corruption.</p>
<p>Avoiding codification problems is quite simple:</p>
<ul> <li>Always &quot;use utf8&quot;/&quot;use common::sense&quot; when saving source as UTF-8;</li> <li>Always specify &quot;=encoding UTF-8&quot; when saving POD as UTF-8;</li> <li>Do neither of above when saving as ISO-8859-1;</li> <li><b>Never</b> save BOM (not that it's wrong; just avoid it as you'll barely notice it's presence when in trouble).</li>
</ul>
<p>However, if you find yourself upgrading old code to use UTF-8 or trying to standardize a big project with many developers each one using a different platform/editor, reviewing all files manually can be quite painful. Specially in cases when some files have multiple encodings (note: it all started when I realized that <i>Gedit</i> &amp; derivatives are unable to open files with character conversion tables).</p>
<p>Enter the Test::Mojibake &quot;;)&quot;</p> <h2>FUNCTIONS</h2> <h3>file_encoding_ok( FILENAME[, TESTNAME ] )</h3>
<p>Validates the codification of &quot;FILENAME&quot;.</p>
<p>When it fails, &quot;file_encoding_ok()&quot; will report the probable cause.</p>
<p>The optional second argument &quot;TESTNAME&quot; is the name of the test. If it is omitted, &quot;file_encoding_ok()&quot; chooses a default test name &quot;Mojibake test for FILENAME&quot;.</p> <h3>all_files_encoding_ok( [@entries] )</h3>
<p>Validates codification of all the files under @entries. It runs &quot;all_files()&quot; on directories and assumes everything else to be a file to be tested. It calls the &quot;plan()&quot; function for you (one test for each file), so you can't have already called &quot;plan&quot;.</p>
<p>If @entries is empty or not passed, the function finds all source/documentation files in files in the <i>blib</i> directory if it exists, or the <i>lib</i> directory if not. A source/documentation file is one that ends with <i>.pod</i>, <i>.pl</i> and <i>.pm</i>, or any file where the first line looks like a shebang line.</p> <h3>all_files( [@dirs] )</h3>
<p>Returns a list of all the Perl files in <i></i><i>@dirs</i><i></i> and in directories below. If no directories are passed, it defaults to <i>blib</i> if <i>blib</i> exists, or else <i>lib</i> if not. Skips any files in CVS, .svn, .git and similar directories. See %Test::Mojibake::ignore_dirs for a list of them.</p>
<p>A Perl file is:</p>
<ul> <li>Any file that ends in <i>.PL</i>, <i>.pl</i>, <i>.pm</i>, <i>.pod</i>, or <i>.t</i>;</li> <li>Any file that has a first line with a shebang and &quot;perl&quot; on it;</li> <li>Any file that ends in <i>.bat</i> and has a first line with &quot;--*-Perl-*--&quot; on it.</li>
</ul>
<p>The order of the files returned is machine-dependent. If you want them sorted, you'll have to sort them yourself.</p> <h3>_detect_utf8( \$string )</h3>
<p>Detects presence of UTF-8 encoded characters in a referenced octet stream.</p>
<p>Return codes:</p>
<ul> <li>0 - 8-bit characters detected, does not validate as UTF-8;</li> <li>1 - only 7-bit characters;</li> <li>2 - 8-bit characters detected, validates as UTF-8.</li>
</ul>
<p>Unicode::CheckUTF8 is highly recommended, however, it is optional and this function will fallback to the Pure Perl implementation of the following PHP code: &lt;http://www.php.net/manual/en/function.utf8-encode.php#85293&gt;</p> <h2>SAMPLE TEST SCRIPT</h2>
<p>Module authors can include the following in a <i>t/mojibake.t</i> file and have Test::Mojibake automatically find and check all source files in a module distribution:</p>

<pre>    #!perl -T
    use strict;
    BEGIN {
        unless ($ENV{RELEASE_TESTING}) {
            require Test::More;
            Test::More::plan(skip_all =&gt; 'these tests are for release candidate testing');
        }
    }
    use Test::More;
    eval 'use Test::Mojibake';
    plan skip_all =&gt; 'Test::Mojibake required for source encoding testing' if $@;
    all_files_encoding_ok();
</pre> <h2>OPERATION</h2>
<p>Test::Mojibake validates codification of both source (Perl code) and documentation (POD). Both are assumed to be encoded in ISO-8859-1 (aka latin1). Perl switches to UTF-8 through the statement:</p>

<pre> use utf8;
</pre>
<p>or:</p>

<pre> use utf8::all;
</pre>
<p>or even:</p>

<pre> use common::sense;
</pre>
<p>Similarly, POD encoding can be changed via:</p>

<pre> =encoding UTF-8
</pre>
<p>Correspondingly, &quot;no utf8&quot;/&quot;=encoding latin1&quot; put Perl back into ISO-8859-1 mode.</p>
<p>Actually, Test::Mojibake only cares about UTF-8, as it is roughly safe to be detected. So, when UTF-8 characters are detected without preceding declaration, an error is reported. On the other way, non-UTF-8 characters in UTF-8 mode are wrong, either.</p>
<p>If present, Unicode::CheckUTF8 module (XS wrapper) will be used to validate UTF-8 strings, note that it is <b>30 times faster</b> and a lot more Unicode Consortium compliant than the built-in Pure Perl implementation!</p>
<p>UTF-8 BOM (Byte Order Mark) is also detected as an error. While Perl is OK handling BOM, your OS probably isn't. Check out:</p>

<pre> ./bom.pl: line 1: $'\357\273\277#!/usr/bin/perl': command not found
</pre> <h3>Caveats</h3>
<p>Whole-line source comments, like:</p>

<pre> # this is a whole-line comment...
 print &quot;### hello world ###\n&quot;; # ...and this os not
</pre>
<p>are not checked at all. This is mainly because many scripts/modules do contain authors' names in headers, <b>before</b> the proper encoding specification. So, if you happen to have some acutes/umlauts in your name and your editor sign your code in the similar way, you probably won't be happy with Test::Mojibake flooding you with (false) error messages.</p>
<p>If you are wondering why only whole-line comments are stripped, check the second line of the above example.</p> <h2>SEE ALSO</h2>
<ul> <li>scan_mojibake</li> <li>common::sense</li> <li>utf8::all</li> <li>Dist::Zilla::Plugin::MojibakeTests</li> <li>Test::Perl::Critic</li> <li>Test::Pod</li> <li>Test::Pod::Coverage</li> <li>Test::Kwalitee</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module is based on Test::Pod.</p>
<p>Thanks to Andy Lester, David Wheeler, Paul Miller and Peter Edwards for contributions and to &quot;brian d foy&quot; for the original code.</p> <h2>AUTHOR</h2>
<p>Stanislaw Pusep &lt;stas@sysd.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Stanislaw Pusep.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Hunter McMillen &lt;mcmillhj@gmail.com&gt;</li> <li>John SJ Anderson &lt;john@genehack.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li>
</ul>
