---
title: "Encode::Arabic::Parkinson(3)"
name: "encode-arabic-parkinson"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-parkinson/"
description: "Encode::Arabic::Parkinson – Dil Parkinson's transliteration of Arabic"
---

<p>Encode::Arabic::Parkinson – Dil Parkinson's transliteration of Arabic</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::Parkinson;          # imports just like 'use Encode' would, plus more
    while ($line = &lt;&gt;) {                    # Dil Parkinson's mapping into the Arabic script
        print encode 'utf8', decode 'parkinson', $line;     # 'Parkinson' alias 'Dil'
    }
    # shell filter of data, e.g. in *n*x systems instead of viewing the Arabic script proper
    % perl -MEncode::Arabic::Parkinson -pe '$_ = encode "parkinson", decode "utf8", $_'</code></pre><h2>DESCRIPTION</h2>
<p>Dil Parkinson's notation is a one-to-one transliteration of the Arabic script for Modern Standard Arabic, using lower ASCII characters to encode the graphemes of the original script.</p> <h3>IMPLEMENTATION</h3>
<p>Similar to that in Encode::Arabic::Buckwalter.</p> <h2>SEE ALSO</h2>
<p>Encode::Arabic, Encode, Encode::Encoding</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2016 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
