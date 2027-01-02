---
title: "Unicode::CaseFold(3)"
name: "unicode-casefold"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-casefold/"
description: "Unicode::CaseFold – Unicode case-folding for case-insensitive lookups."
---

<p>Unicode::CaseFold – Unicode case-folding for case-insensitive lookups.</p> <h2>VERSION</h2>
<p>version 1.01</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::CaseFold;
    
    my $folded = fc $string;</code></pre><h3>What is Case-Folding?</h3><p>In non-Unicode contexts, a common idiom to compare two strings case-insensitively is "lc($this) eq lc($that)". Before comparing two strings we normalize them to an all-lowercase version. "Hello", "HELLO", and "HeLlO" all have the same lowercase form ("hello"), so it doesn't matter which one we start with; they are all equal to one another after "lc".</p><p>In Unicode, things aren't so simple. A Unicode character might have mappings for uppercase, lowercase, and titlecase, and the lowercase mapping of the uppercase mapping of a given character might not be the character that you started with! For example "lc(uc("\N{LATIN SMALL LETTER SHARP S"))" is "ss", not the eszett we started off with! Case-folding is a part of the Unicode standard that allows any two strings that differ from one another only by case to map to the same "case-folded" form, even when those strings include characters with complex case-mappings.</p><h3>Use for Case-insensitive Comparison</h3><p>Simply write "fc($this) eq fc($that)" instead of "lc($this) eq lc($that)". You can also use "index" on case-folded strings for substring search.</p><h3>Use for String Lookups</h3><p>Frequently we want to store data in a hash, or a database, or an external file for later retrieval. Sometimes we want to be able to match the keys in this data case-insensitively -- that is, we should be able to store some data under the key "hello" and later retrieve it with the key "HELLO". Some databases have complete support for collation, but in other databases the support is missing or broken, and Perl hashes don't support it at all. By making case-folding part of the process you use to normalize your keys before using them to access a database or data structure, you get case-insensitive lookup.</p><pre><code>    $roles{fc "Samuel L. Jackson"} = ["Gin Rummy", "Nick Fury", "Mace Windu"];
    
    $roles = $roles{fc "Samuel l. JACKSON"}; # Gets the data.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Unicode case-folding for Perl. Case-folding is a tool that allows a program to make case-insensitive string comparisons or do case-insensitive lookups.</p> <h2>EXPORTS</h2> <h3>fc($str)</h3>
<p>Exported by default when you use the module. &quot;use Unicode::CaseFold ()&quot; or &quot;use Unicode::CaseFold qw(case_fold !fc)&quot; if you don't want it to be exported.</p>
<p>Returns the case-folded version of $str. This function is prototyped to act as much as possible like the built-ins &quot;lc&quot; and &quot;uc&quot;; it imposes a scalar context on its argument, and if called with no argument it will return the case-folded version of $_.</p> <h3>case_fold($str)</h3>
<p>Exported on request. Just like &quot;fc&quot;, except that it has no prototype and won't case-fold $_ if called without an argument.</p> <h2>VARIABLES</h2> <h3>$Unicode::CaseFold::XS</h3>
<p>Whether the XS extension is in use. The pure-perl implementation is 5-10 times slower than the XS extension, and on versions of perl before 5.10.0 it will use simple case-folding instead of full case-folding (see below).</p> <h3>$Unicode::CaseFold::SIMPLE_FOLDING</h3>
<p>Is set to true if the perl version is prior to 5.10.0 and the XS extension is not available. In this case, &quot;fc&quot; will perform a simple case-folding instead of a full case-folding. Although relatively few characters are affected, strings case-folded using simple folding might not compare equal to the corresponding strings case-folded with full folding, which may cause compatibility issues.</p>
<p>Furthermore, when simple folding is in use, some strings that would have case-folded to the same value when using full folding will instead case-fold to different values. For example, fc(&quot;Wei\x{df}&quot;) and fc(&quot;Weiss&quot;) both produce &quot;weiss&quot; when full folding is in effect, but the former produces &quot;wei\x{df}&quot; when using simple folding.</p>
<p>If you want to check for this potentially dangerous situation, consult the $Unicode::CaseFold::SIMPLE_FOLDING variable.</p> <h2>COMPATIBILITY</h2>
<ul> <li>&quot;Unicode::CaseFold&quot; requires Perl 5.8.1 or newer.</li> <li>Different versions of perl include different versions of the Unicode database, which is revised over time. If you are likely to be comparing strings that have been folded using different versions of perl, you may need to consult the changes for intervening Unicode standard versions to find out whether your code will work correctly.</li> <li>&quot;Unicode::CaseFold&quot; uses &quot;simple&quot; rather than &quot;full&quot; case-folding when operating in Pure-perl mode on perl versions previous to 5.10.0. For compatibility implications, see &quot;$Unicode::CaseFold::SIMPLE_FOLDING&quot;.</li>
</ul> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;http://unicode.org/reports/tr21/tr21-5.html&gt;: Unicode Standard Annex #21: Case Mappings</dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Rodland &lt;arodland@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Andrew Rodland.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
