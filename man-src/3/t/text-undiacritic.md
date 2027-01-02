---
title: "Text::Undiacritic(3)"
name: "text-undiacritic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-undiacritic/"
description: "Text::Undiacritic – remove diacritics from a string"
---

<p>Text::Undiacritic – remove diacritics from a string</p> <h2>VERSION</h2>
<p>This document describes Text::Undiacritic 0.01</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Undiacritic qw(undiacritic);
    $ascii_string = undiacritic( $czech_string );</code></pre><h2>DESCRIPTION</h2>
<p>Changes characters with diacritics into their base characters.</p>
<p>Also changes into base character in cases where UNICODE does not provide a decomposition.</p>
<p>E.g. all characters '... WITH STROKE' like 'LATIN SMALL LETTER L WITH STROKE' do not have a decomposition. In the latter case the result will be 'LATIN SMALL LETTER L'.</p>
<p>Removing diacritics is useful for matching text independent of spelling variants.</p> <h2>SUBROUTINES/METHODS</h2> <h3>undiacritic</h3>
<pre>    $ascii_string = undiacritic( $characters );
</pre>
<p>Removes diacritics from $characters and returns a simplified character string.</p>
<p>The input string must be in character modus, i.e. UNICODE code points.</p>   <h2>DEPENDENCIES</h2>
<ul> <li>version</li> <li>charnames</li> <li>Unicode::Normalize</li>
</ul>  <h2>BUGS AND LIMITATIONS</h2>
<p>There is no experience if this module gives useful results for scripts other than Latin.</p> <h2>AUTHOR</h2>
<p>Helmut Wollmersdorfer &quot;&lt;WOLLMERS@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007, Helmut Wollmersdorfer &quot;&lt;WOLLMERS@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
