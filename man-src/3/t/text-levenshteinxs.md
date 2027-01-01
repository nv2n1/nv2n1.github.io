---
title: "Text::LevenshteinXS(3)"
name: "text-levenshteinxs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-levenshteinxs/"
description: "Text::LevenshteinXS – An XS implementation of the Levenshtein edit distance"
---

<p>Text::LevenshteinXS – An XS implementation of the Levenshtein edit distance</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::LevenshteinXS qw(distance);
 print distance("foo","four");
 # prints "2"
 print distance("foo","bar");
 # prints "3"</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the Levenshtein edit distance in a XS way.</p>
<p>The Levenshtein edit distance is a measure of the degree of proximity between two strings. This distance is the number of substitutions, deletions or insertions (&quot;edits&quot;) needed to transform one string into the other one (and vice versa). When two strings have distance 0, they are the same. A good point to start is: &lt;http://www.merriampark.com/ld.htm&gt;</p> <h2>CREDITS</h2>
<p>All the credits go to Vladimir Levenshtein the author of the algorithm and to Lorenzo Seidenari who made the C implementation &lt;http://www.merriampark.com/ldc.htm&gt;</p> <h2>SEE ALSO</h2>
<p>Text::Levenshtein , Text::WagnerFischer , Text::Brew , String::Approx</p> <h2>AUTHOR</h2>
<p>Copyright 2003 Dree Mistrut &lt;<i>dree@friul.it</i>&gt; Modifications Copyright 2004 Josh Goldberg &lt;<i>josh@3io.com</i>&gt;</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
