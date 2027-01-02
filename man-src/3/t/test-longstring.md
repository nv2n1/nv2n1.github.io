---
title: "Test::LongString(3)"
name: "test-longstring"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-longstring/"
description: "Test::LongString – tests strings for equality, with more helpful failures"
---

<p>Test::LongString – tests strings for equality, with more helpful failures</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More tests =&gt; 1;
    use Test::LongString;
    like_string( $html, qr/(perl|cpan)\.org/ );
    #     Failed test (html-test.t at line 12)
    #          got: "&lt;!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Trans"...
    #       length: 58930
    #     doesn't match '(?-xism:(perl|cpan)\.org)'</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some drop-in replacements for the string comparison functions of Test::More, but which are more suitable when you test against long strings. If you've ever had to search for text in a multi-line string like an HTML document, or find specific items in binary data, this is the module for you.</p> <h2>FUNCTIONS</h2> <h3>is_string( $string, $expected [, $label ] )</h3>
<p>&quot;is_string()&quot; is equivalent to &quot;Test::More::is()&quot;, but with more helpful diagnostics in case of failure.</p>
<ul> <li>It doesn't print the entire strings in the failure message.</li> <li>It reports the lengths of the strings that have been compared.</li> <li>It reports the length of the common prefix of the strings.</li> <li>It reports the line and column the strings started to differ on.</li> <li>In the diagnostics, non-ASCII characters are escaped as &quot;\x{xx}&quot;.</li>
</ul>
<p>For example:</p>

<pre>    is_string( $soliloquy, $juliet );
    #     Failed test (soliloquy.t at line 15)
    #          got: &quot;To be, or not to be: that is the question:\x{0a}Whether&quot;...
    #       length: 1490
    #     expected: &quot;O Romeo, Romeo,\x{0a}wherefore art thou Romeo?\x{0a}Deny thy&quot;...
    #       length: 154
    #     strings begin to differ at char 1 (line 1 column 1)
</pre> <h3>is_string_nows( $string, $expected [, $label ] )</h3>
<p>Like &quot;is_string()&quot;, but removes whitespace (in the &quot;\s&quot; sense) from the arguments before comparing them.</p> <h3>like_string( $string, qr/regex/ [, $label ] )</h3> <h3>unlike_string( $string, qr/regex/ [, $label ] )</h3>
<p>&quot;like_string()&quot; and &quot;unlike_string()&quot; are replacements for &quot;Test::More:like()&quot; and &quot;unlike()&quot; that only print the beginning of the received string in the output. Unfortunately, they can't print out the position where the regex failed to match.</p>

<pre>    like_string( $soliloquy, qr/Romeo|Juliet|Mercutio|Tybalt/ );
    #     Failed test (soliloquy.t at line 15)
    #          got: &quot;To be, or not to be: that is the question:\x{0a}Whether&quot;...
    #       length: 1490
    #     doesn't match '(?-xism:Romeo|Juliet|Mercutio|Tybalt)'
</pre> <h3>contains_string( $string, $substring [, $label ] )</h3>
<p>&quot;contains_string()&quot; searches for <i></i><i>$substring</i><i></i> in <i></i><i>$string</i><i></i>. It's the same as &quot;like_string()&quot;, except that it's not a regular expression search.</p>

<pre>    contains_string( $soliloquy, &quot;Romeo&quot; );
    #     Failed test (soliloquy.t at line 10)
    #         searched: &quot;To be, or not to be: that is the question:\x{0a}Whether&quot;...
    #   and can't find: &quot;Romeo&quot;
</pre>
<p>As of version 0.12, &quot;contains_string()&quot; will also report the Longest Common SubString (LCSS) found in <i></i><i>$string</i><i></i> and, if the LCSS is short enough, the surroundings will also be shown under <i>LCSS Context</i>. This should help debug tests for really long strings like HTML output, so you'll get something like:</p>

<pre>   contains_string( $html, '&lt;div id=&quot;MainContent&quot;&gt;' );
   #   Failed test at t/foo.t line 10.
   #     searched: &quot;&lt;!DOCTYPE html PUBLIC &quot;-//W3C//DTD XHTML 1.0 Stric&quot;...
   #   can't find: &quot;&lt;div id=&quot;MainContent&quot;&gt;&quot;
   #         LCSS: &quot;ainContent&quot;&quot;
   # LCSS context: &quot;dolor sit amet&lt;/span&gt;\x{0a}&lt;div id=&quot;mainContent&quot; class=&quot;
</pre>
<p>You can turn off LCSS reporting by setting $Test::LongString::LCSS to 0, or by specifying an argument to &quot;use&quot;:</p>

<pre>    use Test::LongString lcss =&gt; 0;
</pre> <h3>lacks_string( $string, $substring [, $label ] )</h3>
<p>&quot;lacks_string()&quot; makes sure that <i></i><i>$substring</i><i></i> does NOT exist in <i></i><i>$string</i><i></i>. It's the same as &quot;like_string()&quot;, except that it's not a regular expression search.</p>

<pre>    lacks_string( $soliloquy, &quot;slings&quot; );
    #     Failed test (soliloquy.t at line 10)
    #         searched: &quot;To be, or not to be: that is the question:\x{0a}Whether&quot;...
    #        and found: &quot;slings&quot;
    #      at position: 147 (line 3 column 4)
</pre> <h2>CONTROLLING OUTPUT</h2>
<p>By default, only the first 50 characters of the compared strings are shown in the failure message. This value is in $Test::LongString::Max, and can be set at run-time.</p>
<p>You can also set it by specifying an argument to &quot;use&quot;:</p>

<pre>    use Test::LongString max =&gt; 100;
</pre>
<p>When the compared strings begin to differ after a large prefix, Test::LongString will not print them from the beginning, but will start at the middle, more precisely at $Test::LongString::Context characters before the first difference. By default this value is 10 characters. If you want Test::LongString to always print the beginning of compared strings no matter where they differ, undefine $Test::LongString::Context.</p>
<p>When computing line numbers this module uses &quot;\n&quot; to count line endings. This may not be appropriate for strings on your platform, and can be overridden by setting the $Test::LongString::EOL variable to a suitable regular expression (either a reference to a regular expression or a string that can be interpolated into a regular expression.)</p>
<p>You can also set it by specifying an argument to &quot;use&quot;:</p>

<pre>    use Test::LongString eol =&gt; &quot;\x{0a}\x{0c}&quot;;
</pre> <h2>AUTHOR</h2>
<p>Written by Rafael Garcia-Suarez. Thanks to Mark Fowler (and to Joss Whedon) for the inspirational Acme::Test::Buffy. Thanks to Andy Lester for lots of patches.</p>
<p>This program is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>A git repository for this module is available at</p>

<pre>    git://github.com/rgs/Test-LongString.git
</pre>
<p>and the project page at</p>

<pre>    http://github.com/rgs/Test-LongString
</pre> <h2>SEE ALSO</h2>
<p>Test::Builder, Test::Builder::Tester, Test::More.</p>
