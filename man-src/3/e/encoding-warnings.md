---
title: "encoding::warnings(3)"
name: "encoding-warnings"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encoding-warnings/"
description: "encoding::warnings – Warn on implicit encoding conversions"
---

<p>encoding::warnings – Warn on implicit encoding conversions</p> <h2>VERSION</h2>
<p>This document describes version 0.13 of encoding::warnings, released June 20, 2016.</p> <h2>NOTICE</h2>
<p>As of Perl 5.26.0, this module has no effect. The internal Perl feature that was used to implement this module has been removed. In recent years, much work has been done on the Perl core to eliminate discrepancies in the treatment of upgraded versus downgraded strings. In addition, the encoding pragma, which caused many of the problems, is no longer supported. Thus, the warnings this module produced are no longer necessary.</p>
<p>Hence, if you load this module on Perl 5.26.0, you will get one warning that the module is no longer supported; and the module will do nothing thereafter.</p> <h2>SYNOPSIS</h2>
<pre><code>    use encoding::warnings; # or 'FATAL' to raise fatal exceptions
    utf8::encode($a = chr(20000));  # a byte-string (raw bytes)
    $b = chr(20000);                # a unicode-string (wide characters)
    # "Bytes implicitly upgraded into wide characters as iso-8859-1"
    $c = $a . $b;</code></pre><h2>DESCRIPTION</h2> <h3>Overview of the problem</h3>
<p>By default, there is a fundamental asymmetry in Perl's unicode model: implicit upgrading from byte-strings to unicode-strings assumes that they were encoded in <i>ISO 8859-1 (Latin-1)</i>, but unicode-strings are downgraded with UTF-8 encoding. This happens because the first 256 codepoints in Unicode happens to agree with Latin-1.</p>
<p>However, this silent upgrading can easily cause problems, if you happen to mix unicode strings with non-Latin1 data -- i.e. byte-strings encoded in UTF-8 or other encodings. The error will not manifest until the combined string is written to output, at which time it would be impossible to see where did the silent upgrading occur.</p> <h3>Detecting the problem</h3>
<p>This module simplifies the process of diagnosing such problems. Just put this line on top of your main program:</p>

<pre>    use encoding::warnings;
</pre>
<p>Afterwards, implicit upgrading of high-bit bytes will raise a warning. Ex.: &quot;Bytes implicitly upgraded into wide characters as iso-8859-1 at - line 7&quot;.</p>
<p>However, strings composed purely of ASCII code points (0x00..0x7F) will <i>not</i> trigger this warning.</p>
<p>You can also make the warnings fatal by importing this module as:</p>

<pre>    use encoding::warnings 'FATAL';
</pre> <h3>Solving the problem</h3>
<p>Most of the time, this warning occurs when a byte-string is concatenated with a unicode-string. There are a number of ways to solve it:</p>
<ul> <li>Upgrade both sides to unicode-strings <p>If your program does not need compatibility for Perl 5.6 and earlier, the recommended approach is to apply appropriate IO disciplines, so all data in your program become unicode-strings. See encoding, open and &quot;binmode&quot; in perlfunc for how.</p> </li> <li>Downgrade both sides to byte-strings <p>The other way works too, especially if you are sure that all your data are under the same encoding, or if compatibility with older versions of Perl is desired.</p> <p>You may downgrade strings with &quot;Encode::encode&quot; and &quot;utf8::encode&quot;. See Encode and utf8 for details.</p> </li> <li>Specify the encoding for implicit byte-string upgrading <p>If you are confident that all byte-strings will be in a specific encoding like UTF-8, <i>and</i> need not support older versions of Perl, use the &quot;encoding&quot; pragma:</p>  <pre>    use encoding 'utf8';
    </pre> <p>Similarly, this will silence warnings from this module, and preserve the default behaviour:</p>  <pre>    use encoding 'iso-8859-1';
    </pre> <p>However, note that &quot;use encoding&quot; actually had three distinct effects:</p> </li>
</ul> <ul> <li>PerlIO layers for <b>STDIN</b> and <b>STDOUT</b> <p>This is similar to what open pragma does.</p> </li> <li>Literal conversions <p>This turns <i>all</i> literal string in your program into unicode-strings (equivalent to a &quot;use utf8&quot;), by decoding them using the specified encoding.</p> </li> <li>Implicit upgrading for byte-strings <p>This will silence warnings from this module, as shown above.</p> </li>
</ul> <p>Because literal conversions also work on empty strings, it may surprise some people:</p>

<pre>    use encoding 'big5';
    my $byte_string = pack(&quot;C*&quot;, 0xA4, 0x40);
    print length $a;    # 2 here.
    $a .= &quot;&quot;;           # concatenating with a unicode string...
    print length $a;    # 1 here!
</pre>
<p>In other words, do not &quot;use encoding&quot; unless you are certain that the program will not deal with any raw, 8-bit binary data at all.</p>
<p>However, the &quot;Filter =&gt; 1&quot; flavor of &quot;use encoding&quot; will <i>not</i> affect implicit upgrading for byte-strings, and is thus incapable of silencing warnings from this module. See encoding for more details.</p> <h2>CAVEATS</h2>
<p>For Perl 5.9.4 or later, this module's effect is lexical.</p>
<p>For Perl versions prior to 5.9.4, this module affects the whole script, instead of inside its lexical block.</p> <h2>SEE ALSO</h2>
<p>perlunicode, perluniintro</p>
<p>open, utf8, encoding, Encode</p> <h2>AUTHORS</h2>
<p>Audrey Tang</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004, 2005, 2006, 2007 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
