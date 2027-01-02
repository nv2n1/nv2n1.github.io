---
title: "Encode::Arabic::Habash(3)"
name: "encode-arabic-habash"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-habash/"
description: "Encode::Arabic::Habash – Habash-Soudi-Buckwalter transliteration of Arabic"
---

<p>Encode::Arabic::Habash – Habash-Soudi-Buckwalter transliteration of Arabic</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::Habash;             # imports just like 'use Encode' would, plus more
    while ($line = &lt;&gt;) {                    # Habash-Soudi-Buckwalter mapping into the Arabic script
        print encode 'utf8', decode 'habash', $line;        # 'Habash' alias 'Soudi' alias 'HSB'
    }
    # shell filter of data, e.g. in *n*x systems instead of viewing the Arabic script proper
    % perl -MEncode::Arabic::Habash -pe '$_ = encode "habash", decode "utf8", $_'</code></pre><h2>DESCRIPTION</h2>
<p>Habash-Soudi-Buckwalter notation is a one-to-one transliteration of the graphemes of the Arabic script into various symbols of Unicode defined in &lt;http://scholar.google.com/scholar?q=habash+soudi+buckwalter&gt;.</p> <h3>IMPLEMENTATION</h3>
<p>Similar to that in Encode::Arabic::Buckwalter.</p> <h2>SEE ALSO</h2>
<p>Encode::Arabic, Encode, Encode::Encoding</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2016 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
