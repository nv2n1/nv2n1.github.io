---
title: "Lingua::Translit(3)"
name: "lingua-translit"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-translit/"
description: "Lingua::Translit – transliterates text between writing systems"
---

<p>Lingua::Translit – transliterates text between writing systems</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::Translit;
  my $tr = new Lingua::Translit("ISO 843");
  my $text_tr = $tr-&gt;translit("character oriented string");
  if ($tr-&gt;can_reverse()) {
    $text_tr = $tr-&gt;translit_reverse("character oriented string");
  }</code></pre><h2>DESCRIPTION</h2>
<p>Lingua::Translit can be used to convert text from one writing system to another, based on national or international transliteration tables. Where possible a reverse transliteration is supported.</p>
<p>The term &quot;transliteration&quot; describes the conversion of text from one writing system or alphabet to another one. The conversion is ideally unique, mapping one character to exactly one character, so the original spelling can be reconstructed. Practically this is not always the case and one single letter of the original alphabet can be transcribed as two, three or even more letters.</p>
<p>Furthermore there is more than one transliteration scheme for one writing system. Therefore it is an important and necessary information, which scheme will be or has been used to transliterate a text, to work integrative and be able to reconstruct the original data.</p>
<p>Reconstruction is a problem though for non-unique transliterations, if no language specific knowledge is available as the resulting clusters of letters may be ambiguous. For example, the Greek character &quot;PSI&quot; maps to &quot;ps&quot;, but &quot;ps&quot; could also result from the sequence &quot;PI&quot;, &quot;SIGMA&quot; since &quot;PI&quot; maps to &quot;p&quot; and &quot;SIGMA&quot; maps to s. If a transliteration table leads to ambiguous conversions, the provided table cannot be used reverse.</p>
<p>Otherwise the table can be used in both directions, if appreciated. So if ISO 9 is originally created to convert Cyrillic letters to the Latin alphabet, the reverse transliteration will transform Latin letters to Cyrillic.</p> <h2>METHODS</h2> <h3>new(<i>&quot;name of table&quot;</i>)</h3>
<p>Initializes an object with the specific transliteration table, e.g. &quot;ISO 9&quot;.</p> <h3>translit(<i>&quot;character oriented string&quot;</i>)</h3>
<p>Transliterates the given text according to the object's transliteration table. Returns the transliterated text.</p> <h3>translit_reverse(<i>&quot;character oriented string&quot;</i>)</h3>
<p>Transliterates the given text according to the object's transliteration table, but uses it the other way round. For example table ISO 9 is a transliteration scheme for the conversion of Cyrillic letters to the Latin alphabet. So if used reverse, Latin letters will be mapped to Cyrillic ones.</p>
<p>Returns the transliterated text.</p> <h3><b>can_reverse()</b></h3>
<p>Returns true (1), iff reverse transliteration is possible. False (0) otherwise.</p> <h3><b>name()</b></h3>
<p>Returns the name of the chosen transliteration table, e.g. &quot;ISO 9&quot;.</p> <h3><b>desc()</b></h3>
<p>Returns a description for the transliteration, e.g. &quot;ISO 9:1995, Cyrillic to Latin&quot;.</p> <h2>SUPPORTED TRANSLITERATIONS</h2>
<dl> 
<dt>Cyrillic</dt> 
<dd><i>ALA-LC RUS</i>, not reversible, ALA-LC:1997, Cyrillic to Latin, Russian <p><i>ISO 9</i>, reversible, ISO 9:1995, Cyrillic to Latin</p> <p><i>ISO/R 9</i>, reversible, ISO 9:1954, Cyrillic to Latin</p> <p><i>DIN 1460 RUS</i>, reversible, DIN 1460:1982, Cyrillic to Latin, Russian</p> <p><i>DIN 1460 UKR</i>, reversible, DIN 1460:1982, Cyrillic to Latin, Ukrainian</p> <p><i>DIN 1460 BUL</i>, reversible, DIN 1460:1982, Cyrillic to Latin, Bulgarian</p> <p><i>Streamlined System BUL</i>, not reversible, The Streamlined System: 2006, Cyrillic to Latin, Bulgarian</p> <p><i>GOST 7.79 RUS</i>, reversible, GOST 7.79:2000 (table B), Cyrillic to Latin, Russian</p> <p><i>GOST 7.79 RUS OLD</i>, not reversible, GOST 7.79:2000 (table B), Cyrillic to Latin with support for Old Russian (pre 1918), Russian</p> <p><i>GOST 7.79 UKR</i>, reversible, GOST 7.79:2000 (table B), Cyrillic to Latin, Ukrainian</p> <p><i>BGN/PCGN RUS Standard</i>, not reversible, BGN/PCGN:1947 (Standard Variant), Cyrillic to Latin, Russian</p> <p><i>BGN/PCGN RUS Strict</i>, not reversible, BGN/PCGN:1947 (Strict Variant), Cyrillic to Latin, Russian</p> </dd> 
<dt>Greek</dt> 
<dd><i>ISO 843</i>, not reversible, ISO 843:1997, Greek to Latin <p><i>DIN 31634</i>, not reversible, DIN 31634:1982, Greek to Latin</p> <p><i>Greeklish</i>, not reversible, Greeklish (Phonetic), Greek to Latin</p> </dd> 
<dt>Latin</dt> 
<dd><i>Common CES</i>, not reversible, Czech without diacritics <p><i>Common DEU</i>, not reversible, German without umlauts</p> <p><i>Common POL</i>, not reversible, Unaccented Polish</p> <p><i>Common RON</i>, not reversible, Romanian without diacritics as commonly used</p> <p><i>Common SLK</i>, not reversible, Slovak without diacritics</p> <p><i>Common SLV</i>, not reversible, Slovenian without diacritics</p> <p><i>ISO 8859-16 RON</i>, reversible, Romanian with appropriate diacritics</p> </dd> 
<dt>Arabic</dt> 
<dd><i>Common ARA</i>, not reversible, Common Romanization of Arabic</dd> 
<dt>Sanskrit</dt> 
<dd><i>IAST Devanagari</i>, not reversible, IAST Romanization to Devanāgarī <p><i>Devanagari IAST</i>, not reversible, Devanāgarī to IAST Romanization</p> </dd>
</dl> <h2>ADDING NEW TRANSLITERATIONS</h2>
<p>In case you want to add your own transliteration tables to Lingua::Translit, have a look at the developer documentation at &lt;https://www.netzum-sorglos.de/software/lingua-translit/developer-documentation.html&gt;.</p>
<p>A template of a transliteration table is provided as well (<i>xml/template.xml</i>) so you can easily start developing.</p> <h2>RESTRICTIONS</h2>
<p>Lingua::Translit is suited to handle <b>Unicode</b> and utilizes comparisons and regular expressions that rely on <b>code points</b>. Therefore, any input is supposed to be <b>character oriented</b> (&quot;use utf8;&quot;, ...) instead of byte oriented.</p>
<p>However, if your data is byte oriented, be sure to pass it <b>UTF-8 encoded</b> to <b>translit()</b> and/or <b>translit_reverse()</b> - it will be converted internally.</p> <h2>BUGS</h2>
<p>None known.</p>
<p>Please report bugs using CPAN's request tracker at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Lingua-Translit&gt;.</p> <h2>SEE ALSO</h2>
<p>Lingua::Translit::Tables, Encode, perlunicode</p>
<p>&quot;translit&quot;'s manpage</p>
<p>&lt;http://www.netzum-sorglos.de/software/lingua-translit/&gt;</p> <h2>CREDITS</h2>
<p>Thanks to Dr. Daniel Eiwen, Romanisches Seminar, Universitaet Koeln for his help on Romanian transliteration.</p>
<p>Thanks to Dmitry Smal and Rusar Publishing for contributing the &quot;ALA-LC RUS&quot; transliteration table.</p>
<p>Thanks to Ahmed Elsheshtawy for his help implementing the &quot;Common ARA&quot; Arabic transliteration.</p>
<p>Thanks to Dusan Vuckovic for contributing the &quot;ISO/R 9&quot; transliteration table.</p>
<p>Thanks to Ștefan Suciu for contributing the &quot;ISO 8859-16 RON&quot; transliteration table.</p>
<p>Thanks to Philip Kime for contributing the &quot;IAST Devanagari&quot; and &quot;Devanagari IAST&quot; transliteration tables.</p>
<p>Thanks to Nikola Lečić for contributing the &quot;BGN/PCGN RUS Standard&quot; and &quot;BGN/PCGN RUS Strict&quot; transliteration tables.</p> <h2>AUTHORS</h2>
<p>Alex Linke &lt;alinke@netzum-sorglos.de&gt;</p>
<p>Rona Linke &lt;rlinke@netzum-sorglos.de&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2007-2008 Alex Linke and Rona Linke</p>
<p>Copyright (C) 2009-2016 Lingua-Systems Software GmbH</p>
<p>Copyright (C) 2016-2017 Netzum Sorglos, Lingua-Systems Software GmbH</p>
<p>Copyright (C) 2017-2022 Netzum Sorglos Software GmbH</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
