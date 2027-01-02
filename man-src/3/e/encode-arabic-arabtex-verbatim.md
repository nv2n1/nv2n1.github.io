---
title: "Encode::Arabic::ArabTeX::Verbatim(3)"
name: "encode-arabic-arabtex-verbatim"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-arabtex-verbatim/"
description: "Encode::Arabic::ArabTeX::Verbatim – Interpreter of the Verbatim variant of the ArabTeX notation"
---

<p>Encode::Arabic::ArabTeX::Verbatim – Interpreter of the Verbatim variant of the ArabTeX notation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::ArabTeX::Verbatim;  # imports just like 'use Encode' would, plus extended options
    while ($line = &lt;&gt;) {                    # maps the ArabTeX notation for Arabic into the Arabic script
        print encode 'utf8', decode 'arabtex-verb', $line;      # 'ArabTeX-Verbatim' alias 'ArabTeX-Verb'
    }
    # ArabTeX language-dependent transliteration &lt;--&gt; ArabTeX verbatim transliteration
    $string = decode 'ArabTeX-Verbatim', $octets;
    $octets = encode 'ArabTeX-Verbatim', $string;</code></pre><h2>DESCRIPTION</h2>
<p>ArabTeX is an excellent extension to TeX/LaTeX designed for typesetting the right-to-left scripts of the Orient. It comes up with very intuitive and comprehensible lower ASCII transliterations, the expressive power of which is even better than that of the scripts.</p>
<p>Encode::Arabic::ArabTeX::Verbatim implements the rules needed for proper interpretation of the ArabTeX verbatim notation, which is discussed in the ArabTeX User Manual. The conversion ifself is done by Encode::Mapper, and the user interface is built on the Encode::Encoding module.</p>
<p>Relevant guidance is given in Encode::Arabic::ArabTeX, from which this module inherits. The transformation rules are, however, quite different ;)</p>
<p>This work is presented in its <b>development version</b>!</p> <h2>SEE ALSO</h2>
<p>Encode::Arabic::ArabTeX, Encode::Arabic, Encode::Mapper, Encode::Encoding, Encode</p>
<p>ArabTeX system &lt;ftp://ftp.informatik.uni-stuttgart.de/pub/arabtex/arabtex.htm&gt;</p>
<p>Klaus Lagally &lt;http://www.informatik.uni-stuttgart.de/ifi/bs/people/lagall_e.htm&gt;</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005-2008 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
