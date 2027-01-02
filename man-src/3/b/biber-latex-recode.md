---
title: "Biber::LaTeX::Recode(3)"
name: "biber-latex-recode"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biber-latex-recode/"
description: "Biber::LaTeX::Recode – Encode/Decode chars to/from UTF-8/lacros in LaTeX"
---

<p>Biber::LaTeX::Recode – Encode/Decode chars to/from UTF-8/lacros in LaTeX</p> <h2>SYNOPSIS</h2>
<pre><code>    use Biber::LaTeX:Recode
    my $string = 'Muḥammad ibn Mūsā al-Khwārizmī';
    my $latex_string = latex_encode($string);
        # =&gt; 'Mu\d{h}ammad ibn M\=us\=a al-Khw\=arizm\={\i}'
    my $string = 'Mu\d{h}ammad ibn M\=us\=a al-Khw\=arizm\={\i}';
    my $utf8_string   = latex_decode($string);
        # =&gt; 'Muḥammad ibn Mūsā al-Khwārizmī'</code></pre><h2>DESCRIPTION</h2>
<p>Allows conversion between Unicode chars and LaTeX macros.</p> <h2>GLOBAL OPTIONS</h2>
<p>Possible values for the encoding/decoding set to use are 'null', 'base' and 'full'; default value is 'base'.</p>
<p>null =&gt; No conversion</p>
<p>base =&gt; Most common macros and diacritics (sufficient for Western languages <br/> and common symbols)</p>
<p>full =&gt; Also converts punctuation, larger range of diacritics and macros <br/> (e.g. for IPA, Latin Extended Additional, etc.), symbols, Greek letters, <br/> dingbats, negated symbols, and superscript characters and symbols ...</p> <h3>init_sets(&lt;decode set&gt;, &lt;encode_set&gt;)</h3>
<pre>  Initialise recoding sets. We can't do this on loading the module as we don't have the config
  information to do this yet
</pre> <h3>latex_decode($text, @options)</h3>
<p>Converts LaTeX macros in the $text to Unicode characters.</p>
<p>The function accepts a number of options:</p>

<pre>    * normalize =&gt; $bool (default 1)
        whether the output string should be normalized with Unicode::Normalize
    * normalization =&gt; &lt;normalization form&gt; (default 'NFD')
        and if yes, the normalization form to use (see the Unicode::Normalize documentation)
</pre> <h3>latex_encode($text, @options)</h3>
<p>Converts UTF-8 to LaTeX</p> <h2>AUTHOR</h2>
<p>Philip Kime &quot;&lt;philip at kime.org.uk&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on our Github tracker at &lt;https://github.com/plk/biber/issues&gt;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 François Charette and Philip Kime, all rights reserved. Copyright 2012-2026 Philip Kime, all rights reserved.</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
