---
title: "Encode::Arabic::ArabTeX::ZDMG::RE(3)"
name: "encode-arabic-arabtex-zdmg-re"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-arabtex-zdmg-re/"
description: "Encode::Arabic::ArabTeX::ZDMG::RE – Deprecated Encode::Arabic::ArabTeX::ZDMG implemented with regular expressions"
---

<p>Encode::Arabic::ArabTeX::ZDMG::RE – Deprecated Encode::Arabic::ArabTeX::ZDMG implemented with regular expressions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::ArabTeX::ZDMG::RE;
    $string = decode 'arabtex-zdmg-re', $octets;
    $octets = encode 'arabtex-zdmg-re', $string;    # not really implemented</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated method using sequential regular-expression substitutions. Limited in scope over the ArabTeX notation and non-efficient in data processing, still, not requiring the Encode::Mapper module.</p>
<p>Originally, the method helped data typesetting in TeX. It has been modified to produce correct Perl's representation engaging Combining Diacritical Marks from the Unicode Standard, Version 4.0.</p> <h3>EXPORT</h3>
<p>Exports as if &quot;use Encode&quot; also appeared in the package.</p> <h2>SEE ALSO</h2>
<p>Encode::Arabic::ArabTeX::ZDMG</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2012 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
