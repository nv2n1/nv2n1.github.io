---
title: "Encode::Arabic(3)"
name: "encode-arabic"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic/"
description: "Encode::Arabic – Encodings of Arabic"
---

<p>Encode::Arabic – Encodings of Arabic</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic;                 # imports just like 'use Encode' even with options would
    while ($line = &lt;&gt;) {                # renders the ArabTeX notation for Arabic both in the ..
        print encode 'utf8', decode 'arabtex', $line;          # .. Arabic script proper and the
        print encode 'utf8', decode 'arabtex-zdmg', $line;     # .. Latin phonetic transcription
    }
    # 'use Encode::Arabic ":modes"' would export the functions controlling the conversion modes
    Encode::Arabic::demode 'arabtex', 'default';
    Encode::Arabic::enmode 'buckwalter', 'full', 'xml', 'strip off kashida';
    # Arabic in lower ASCII transliterations &lt;--&gt; Arabic script in Perl's internal encoding
    $string = decode 'ArabTeX', $octets;
    $octets = encode 'Buckwalter', $string;
    $string = decode 'Buckwalter', $octets;
    $octets = encode 'ArabTeX', $string;
    # Arabic in lower ASCII transliterations &lt;--&gt; Latin phonetic transcription, Perl's utf8
    $string = decode 'Buckwalter', $octets;
    $octets = encode 'ArabTeX', $string;
    $string = decode 'ArabTeX-ZDMG', $octets;
    $octets = encode 'utf8', $string;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper for various implementations of the encoding systems used for the Arabic language and covering even some non-Arabic extensions to the Arabic script. The included modules fit in the philosophy of Encode::Encoding and can be used directly with the Encode module.</p> <h3>LIST OF ENCODINGS</h3>
<dl> 
<dt>ArabTeX</dt> 
<dd>ArabTeX multi-character notation for Arabic / Perl's internal format for the Arabic script <p>Encode::Arabic::ArabTeX, uses Encode::Mapper</p> </dd> 
<dt>ArabTeX-RE</dt> 
<dd>Deprecated method using sequential regular-expression substitutions. Limited in scope over the ArabTeX notation and non-efficient in data processing, still, not requiring the Encode::Mapper module. <p>Encode::Arabic::ArabTeX::RE</p> </dd> 
<dt>ArabTeX-Verbatim</dt> 
<dd>ArabTeX multi-character <i>verbatim</i> notation for Arabic / Perl's internal format for the Arabic script <p>Encode::Arabic::ArabTeX::Verbatim, uses Encode::Mapper</p> </dd> 
<dt>ArabTeX-ZDMG</dt> 
<dd>ArabTeX multi-character notation for Arabic / Perl's internal format for the Latin phonetic trascription in the ZDMG style <p>Encode::Arabic::ArabTeX::ZDMG, uses Encode::Mapper</p> </dd> 
<dt>ArabTeX-ZDMG-RE</dt> 
<dd>Deprecated method using sequential regular-expression substitutions. Limited in scope over the ArabTeX notation and non-efficient in data processing, still, not requiring the Encode::Mapper module. <p>Encode::Arabic::ArabTeX::ZDMG::RE</p> </dd> 
<dt>Buckwalter</dt> 
<dd>Buckwalter one-to-one notation for Arabic / Perl's internal format for the Arabic script <p>Encode::Arabic::Buckwalter</p> </dd> 
<dt>Parkinson</dt> 
<dd>Parkinson one-to-one notation for Arabic / Perl's internal format for the Arabic script <p>Encode::Arabic::Parkinson</p> </dd> 
<dt>Habash</dt> 
<dd>Habash-Soudi-Buckwalter one-to-one notation for Arabic / Perl's internal format for the Arabic script <p>Encode::Arabic::Habash</p> </dd>
</dl>
<p>There are generic aliases to these provided by Encode. Case does not matter and all characters of the class &quot;[ _-]&quot; are interchangeable.</p>
<p>Note that the standard Encode module already deals with several other single-byte encoding schemes for Arabic popular with whichever operating system, be it *n*x, Windows, DOS or Macintosh. See Encode::Supported and Encode::Byte for their identification names and aliases.</p> <h3>EXPORTS &amp; MODES</h3>
<p>The module exports as if &quot;use Encode&quot; also appeared in the calling package. The &quot;import&quot; options are just delegated to Encode and imports performed properly, with the exception of the &quot;:modes&quot; option coming first in the list. In such a case, the following functions will be introduced into the namespace of the importing package:</p>
<dl> 
<dt>enmode ($enc, @list)</dt> 
<dd>Calls the &quot;enmode&quot; method associated with the given $enc encoding, and passes the @list to it. The idea is similar to the &quot;encode&quot; functions and methods of the Encode and Encode::Encoding modules, respectively. Used for control over the modes of conversion.</dd> 
<dt>demode ($enc, @list)</dt> 
<dd>Analogous to &quot;enmode&quot;, but calling the appropriate &quot;demode&quot; method. See the individual implementations of the listed encodings.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Encode::Arabic Online Interface &lt;http://encode-arabic.sourceforge.net/&gt;</p>
<p>Encode Arabic Project &lt;http://sourceforge.net/projects/encode-arabic/&gt;</p>
<p>ElixirFM Online Interface &lt;http://elixir-fm.sourceforge.net/&gt;</p>
<p>ElixirFM Project &lt;http://sourceforge.net/projects/elixir-fm/&gt;</p>
<p>Encode, Encode::Encoding, Encode::Mapper, Encode::Byte</p>
<p>Locale::Recode</p>
<p>MARC::Charset</p>
<p>Lingua::AR::MacArabic, Lingua::AR::Word</p>
<p>Text::TransMetaphone</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2016 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
