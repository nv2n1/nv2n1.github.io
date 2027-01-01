---
title: "Regexp::Common::list(3)"
name: "regexp-common-list"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-list/"
description: "Regexp::Common::list – provide regexes for lists"
---

<p>Regexp::Common::list -- provide regexes for lists</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /list/;
    while (&lt;&gt;) {
        /$RE{list}{-pat =&gt; '\w+'}/          and print "List of words";
        /$RE{list}{-pat =&gt; $RE{num}{real}}/ and print "List of numbers";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{list}{-pat}{-sep}{-lastsep}&quot;</h3>
<p>Returns a pattern matching a list of (at least two) substrings.</p>
<p>If &quot;-pat=<i>P</i>&quot; is specified, it defines the pattern for each substring in the list. By default, <i>P</i> is &quot;qr/.*?\S/&quot;. In Regexp::Common 0.02 or earlier, the default pattern was &quot;qr/.*?/&quot;. But that will match a single space, causing unintended parsing of &quot;a, b, and c&quot; as a list of four elements instead of 3 (with &quot;-word&quot; being &quot;(?:and)&quot;). One consequence is that a list of the form &quot;a,,b&quot; will no longer be parsed. Use the pattern &quot;qr /.*?/&quot; to be able to parse this, but see the previous remark.</p>
<p>If &quot;-sep=<i>P</i>&quot; is specified, it defines the pattern <i>P</i> to be used as a separator between each pair of substrings in the list, except the final two. By default <i>P</i> is &quot;qr/\s*,\s*/&quot;.</p>
<p>If &quot;-lastsep=<i>P</i>&quot; is specified, it defines the pattern <i>P</i> to be used as a separator between the final two substrings in the list. By default <i>P</i> is the same as the pattern specified by the &quot;-sep&quot; flag.</p>
<p>For example:</p>

<pre>      $RE{list}{-pat=&gt;'\w+'}                # match a list of word chars
      $RE{list}{-pat=&gt;$RE{num}{real}}       # match a list of numbers
      $RE{list}{-sep=&gt;&quot;\t&quot;}                 # match a tab-separated list
      $RE{list}{-lastsep=&gt;',\s+and\s+'}     # match a proper English list
</pre>
<p>Under &quot;-keep&quot;:</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire list</dd> 
<dt>$2</dt> 
<dd>captures the last separator</dd>
</dl> <h3>&quot;$RE{list}{conj}{-word=<i>PATTERN</i>}&quot;</h3>
<p>An alias for &quot;$RE{list}{-lastsep=&gt;'\s*,?\s*<i>PATTERN</i>\s*'}&quot;</p>
<p>If &quot;-word&quot; is not specified, the default pattern is &quot;qr/and|or/&quot;.</p>
<p>For example:</p>

<pre>      $RE{list}{conj}{-word=&gt;'et'}        # match Jean, Paul, et Satre
      $RE{list}{conj}{-word=&gt;'oder'}      # match Bonn, Koln oder Hamburg
</pre> <h3>&quot;$RE{list}{and}&quot;</h3>
<p>An alias for &quot;$RE{list}{conj}{-word=&gt;'and'}&quot;</p> <h3>&quot;$RE{list}{or}&quot;</h3>
<p>An alias for &quot;$RE{list}{conj}{-word=&gt;'or'}&quot;</p> <h2>SEE ALSO</h2>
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
