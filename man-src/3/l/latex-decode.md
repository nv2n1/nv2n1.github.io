---
title: "LaTeX::Decode(3)"
name: "latex-decode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-decode/"
description: "LaTeX::Decode – Decode from LaTeX to Unicode"
---

<p>LaTeX::Decode – Decode from LaTeX to Unicode</p> <h2>VERSION</h2>
<p>Version 0.05</p> <h2>SYNOPSIS</h2>
<pre><code>    use LaTeX::Decode;
    my $latex_string = 'Mu\\d{h}ammad ibn M\\=us\=a al-Khw\\=arizm\\={\\i}';
    my $new_string   = latex_decode($latex_string); # =&gt; 'MuXammad ibn MXsX al-KhwXrizmX'</code></pre>  <h2>FUNCTIONS</h2> <h3>latex_decode($text, %options)</h3>
<p>Decodes the given text from LaTeX to Unicode.</p>
<p>The function accepts a number of options:</p>

<pre>    * normalize =&gt; $bool (default 0)
        whether the output string should be normalized with Unicode::Normalize
    * normalization =&gt; &lt;normalization form&gt; (default 'NFC')
        and if yes, the normalization form to use (see the Unicode::Normalize documentation)
    * strip_outer_braces =&gt; $bool (default 0)
        whether the outer curly braces around letters+combining marks should be
        stripped off. By default &quot;fut{\\'e}&quot; becomes fut{e}, to prevent something
        like '\\textuppercase{\\'e}' to become '\\textuppercasee'. Setting this option to
        TRUE can be useful for instance when converting BibTeX files.
</pre> <h2>GLOBAL OPTIONS</h2>
<p>The decoding scheme can be set with <br/> $LaTeX::Decode::DefaultScheme = '&lt;name&gt;'; Possible values are 'base', 'extra' and 'full'; default value is 'extra'.</p>
<p>TODO : explain these scheme!</p>
<p>base =&gt; Most common macros and diacritics (sufficient for Western languages <br/> and common symbols)</p>
<p>extra =&gt; Also converts punctuation, larger range of diacritics and macros (e.g. for IPA, Latin Extended <br/> Additional, etc.)</p>
<p>full =&gt; Also converts symbols, Greek letters, dingbats, negated symbols, and <br/> superscript characters and symbols ...</p> <h2>AUTHOR</h2>
<p>Francois Charette, &quot;&lt;firmicus@cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-latex-decode at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=LaTeX-Decode&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2015 Francois Charette, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
