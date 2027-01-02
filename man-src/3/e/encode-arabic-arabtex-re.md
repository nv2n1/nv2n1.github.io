---
title: "Encode::Arabic::ArabTeX::RE(3)"
name: "encode-arabic-arabtex-re"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-arabtex-re/"
description: "Encode::Arabic::ArabTeX::RE – Deprecated Encode::Arabic::ArabTeX implemented with regular expressions"
---

<p>Encode::Arabic::ArabTeX::RE – Deprecated Encode::Arabic::ArabTeX implemented with regular expressions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::ArabTeX::RE;
    $string = decode 'arabtex-re', $octets;
    $octets = encode 'arabtex-re', $string;</code></pre><h2>DESCRIPTION</h2>
<p>Deprecated method using sequential regular-expression substitutions. Limited in scope over the ArabTeX notation and non-efficient in data processing, still, not requiring the Encode::Mapper module.</p> <h3>EXPORTS &amp; MODES</h3>
<p>Exports as if &quot;use Encode&quot; also appeared in the package. Experimental and incomplete support for <b>conversion modes</b> is provided, see Encode::Arabic::ArabTeX.</p> <h2>SEE ALSO</h2>
<p>Encode::Arabic::ArabTeX</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2016 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
