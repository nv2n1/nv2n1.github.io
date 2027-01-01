---
title: "Lingua::Translit::Tables(3)"
name: "lingua-translit-tables"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-translit-tables/"
description: "Lingua::Translit::Tables – provides transliteration tables"
---

<p>Lingua::Translit::Tables – provides transliteration tables</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::Translit::Tables qw/:checks/;
  my $truth;
  $truth = translit_supported("ISO 9");
  $truth = translit_reverse_supported("ISO 9");
  use Lingua::Translit::Tables qw/:list/;
  translit_list_supported();</code></pre><h2>DESCRIPTION</h2>
<p>This module is primary used to provide transliteration tables for Lingua::Translit and therefore allows one to separate data and algorithm.</p>
<p>Beyond that, it provides routines to check if a given transliteration is supported and allows one to print a simple list of supported transliterations along with some meta information.</p> <h2>EXPORTS</h2>
<p>No symbols are exported by default.</p>
<p>Use either the routine's name or one of the following <i>tags</i> to import symbols to your namespace.</p>
<dl> 
<dt><b>all</b></dt> 
<dd>Import all routines.</dd> 
<dt><b>checks</b></dt> 
<dd>Import all routines that allow one to check if a given transliteration is supported: <b>translit_supported()</b> and <b>translit_reverse_supported()</b>.</dd> 
<dt><b>list</b></dt> 
<dd>Import <b>translit_list_supported()</b>. (Convenience tag)</dd>
</dl> <h2>ROUTINES</h2> <h3>translit_supported(<i>translit_name</i>)</h3>
<p>Returns true (1), iff <i>translit_name</i> is supported. False (0) otherwise.</p> <h3>translit_reverse_supported(<i>translit_name</i>)</h3>
<p>Returns true (1), iff <i>translit_name</i> is supported and allows reverse transliteration. False (0) otherwise.</p> <h3><b>translit_list_supported()</b></h3>
<p>Prints a list of all supported transliterations to STDOUT (UTF-8 encoded), providing the following information:</p>

<pre>  * Name
  * Reversibility
  * Description
</pre>
<p>The same information is provided in this document as well:</p> <h2>SUPPORTED TRANSLITERATIONS</h2>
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
<p>A template of a transliteration table is provided as well (<i>xml/template.xml</i>) so you can easily start developing.</p> <h2>BUGS</h2>
<p>None known.</p>
<p>Please report bugs using CPAN's request tracker at &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Lingua-Translit&gt;.</p> <h2>SEE ALSO</h2>
<p>Lingua::Translit</p>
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
