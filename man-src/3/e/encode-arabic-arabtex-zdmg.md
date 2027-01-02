---
title: "Encode::Arabic::ArabTeX::ZDMG(3)"
name: "encode-arabic-arabtex-zdmg"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-arabtex-zdmg/"
description: "Encode::Arabic::ArabTeX::ZDMG – ZDMG phonetic transcription of Arabic using the ArabTeX notation"
---

<p>Encode::Arabic::ArabTeX::ZDMG – ZDMG phonetic transcription of Arabic using the ArabTeX notation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::ArabTeX::ZDMG;  # imports just like 'use Encode' would, plus extended options
    while ($line = &lt;&gt;) {                # maps the ArabTeX notation for Arabic into the Latin symbols
        print encode 'utf8', decode 'zdmg', $line;        # 'ZDMG' alias 'ArabTeX-ZDMG'
    }
    # ArabTeX lower ASCII transliteration &lt;--&gt; Latin phonetic transcription, ZDMG style
    $string = decode 'ArabTeX-ZDMG', $octets;
    $octets = encode 'ArabTeX-ZDMG', $string;</code></pre><h2>DESCRIPTION</h2>
<p>ArabTeX is an excellent extension to TeX/LaTeX designed for typesetting the right-to-left scripts of the Orient. It comes up with very intuitive and comprehensible lower ASCII transliterations, the expressive power of which is even better than that of the scripts.</p>
<p>Encode::Arabic::ArabTeX::ZDMG implements the rules needed for proper interpretation of the ArabTeX notation of Arabic into the phonetic transcription in the ZDMG style. The conversion ifself is done by Encode::Mapper, and the user interface is built on the Encode::Encoding module.</p>
<p>Relevant guidance is given in Encode::Arabic::ArabTeX, from which this module inherits. The transformation rules are, however, quite different ;)</p> <h2>SEE ALSO</h2>
<p>Encode::Arabic::ArabTeX, Encode::Arabic, Encode::Mapper, Encode::Encoding, Encode</p>
<p>ArabTeX system &lt;ftp://ftp.informatik.uni-stuttgart.de/pub/arabtex/arabtex.htm&gt;</p>
<p>Klaus Lagally &lt;http://www.informatik.uni-stuttgart.de/ifi/bs/people/lagall_e.htm&gt;</p>
<p>ArabTeX extensions &lt;http://sourceforge.net/projects/encode-arabic/&gt;</p>
<p>ArabXeTeX &lt;http://tug.ctan.org/info/?id=arabxetex&gt;</p>
<p>Encode Arabic: Exercise in Functional Parsing <br/> &lt;http://ufal.mff.cuni.cz/padt/online/2006/06/encode-arabic.html&gt;</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2010 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
