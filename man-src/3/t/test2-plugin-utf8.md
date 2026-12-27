---
title: "Test2::Plugin::UTF8(3)"
name: "test2-plugin-utf8"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin-utf8/"
description: "Test2::Plugin::UTF8 – Test2 plugin to test with utf8."
---

<p>Test2::Plugin::UTF8 – Test2 plugin to test with utf8.</p> <h2>DESCRIPTION</h2>
<p>When used, this plugin will make tests work with utf8. This includes turning on the utf8 pragma and updating the Test2 output formatter to use utf8.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Plugin::UTF8;</code></pre><p>This is similar to:</p><pre><code>    use utf8;
    BEGIN {
        require Test2::Tools::Encoding;
        Test2::Tools::Encoding::set_encoding('utf8');
    }</code></pre><p>You can also disable the utf8 import by using 'encoding_only' to only enable utf8 encoding on the output format.</p><pre><code>    use Test2::Plugin::UTF8 qw(encoding_only);</code></pre><h2>import options</h2> <h3>encoding_only</h3>
<p>Does not import utf8 in your test and only enables the encoding mode on the output.</p> <h2>NOTES</h2>
<p>This module currently sets output handles to have the ':utf8' output layer. Some might prefer ':encoding(utf-8)' which is more strict about verifying characters. There is a debate about whether or not encoding to utf8 from perl internals can ever fail, so it may not matter. This was also chosen because the alternative causes threads to segfault, see perlbug 31923 &lt;https://rt.perl.org/Public/Bug/Display.html?id=31923&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
