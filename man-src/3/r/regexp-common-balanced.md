---
title: "Regexp::Common::balanced(3)"
name: "regexp-common-balanced"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-balanced/"
description: "Regexp::Common::balanced – provide regexes for strings with balanced parenthesized delimiters or arbitrary delimiters."
---

<p>Regexp::Common::balanced -- provide regexes for strings with balanced parenthesized delimiters or arbitrary delimiters.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /balanced/;
    while (&lt;&gt;) {
        /$RE{balanced}{-parens=&gt;'()'}/
                                   and print q{balanced parentheses\n};
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{balanced}{-parens}&quot;</h3>
<p>Returns a pattern that matches a string that starts with the nominated opening parenthesis or bracket, contains characters and properly nested parenthesized subsequences, and ends in the matching parenthesis.</p>
<p>More than one type of parenthesis can be specified:</p>

<pre>        $RE{balanced}{-parens=&gt;'(){}'}
</pre>
<p>in which case all specified parenthesis types must be correctly balanced within the string.</p>
<p>Since version 2013030901, $1 will always be set (to the entire matched substring), regardless whether &quot;{-keep}&quot; is used or not.</p> <h3>&quot;$RE{balanced}{-begin =&gt; &quot;begin&quot;}{-end =&gt; &quot;end&quot;}&quot;</h3>
<p>Returns a pattern that matches a string that is properly balanced using the <i>begin</i> and <i>end</i> strings as start and end delimiters. Multiple sets of begin and end strings can be given by separating them by &quot;|&quot;s (which can be escaped with a backslash).</p>

<pre>    qr/$RE{balanced}{-begin =&gt; &quot;do|if|case&quot;}{-end =&gt; &quot;done|fi|esac&quot;}/
</pre>
<p>will match properly balanced strings that either start with <i>do</i> and end with <i>done</i>, start with <i>if</i> and end with <i>fi</i>, or start with <i>case</i> and end with <i>esac</i>.</p>
<p>If <i>-end</i> contains less cases than <i>-begin</i>, the last case of <i>-end</i> is repeated. If it contains more cases than <i>-begin</i>, the extra cases are ignored. If either of <i>-begin</i> or <i>-end</i> isn't given, or is empty, <i>-begin =&gt; '('</i> and <i>-end =&gt; ')'</i> are assumed.</p>
<p>Since version 2013030901, $1 will always be set (to the entire matched substring), regardless whether &quot;{-keep}&quot; is used or not.</p> <h3>Note</h3>
<p>Since version 2013030901 the pattern will make of the recursive construct &quot;(?-1)&quot;, instead of using the problematic &quot;(??{ })&quot; construct. This fixes an problem that was introduced in the 5.17 development track.</p> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p>
<p>For a start, there are many common regexes missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
