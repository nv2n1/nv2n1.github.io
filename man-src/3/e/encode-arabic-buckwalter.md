---
title: "Encode::Arabic::Buckwalter(3)"
name: "encode-arabic-buckwalter"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-buckwalter/"
description: "Encode::Arabic::Buckwalter – Tim Buckwalter's transliteration of Arabic"
---

<p>Encode::Arabic::Buckwalter – Tim Buckwalter's transliteration of Arabic</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::Buckwalter;         # imports just like 'use Encode' would, plus more
    while ($line = &lt;&gt;) {                    # Tim Buckwalter's mapping into the Arabic script
        print encode 'utf8', decode 'buckwalter', $line;    # 'Buckwalter' alias 'Tim'
    }
    # shell filter of data, e.g. in *n*x systems instead of viewing the Arabic script proper
    % perl -MEncode::Arabic::Buckwalter -pe '$_ = encode "buckwalter", decode "utf8", $_'
    # employing the modes of conversion for filtering and trimming
    Encode::Arabic::enmode 'buckwalter', 'nosukuun', '&gt;&amp;&lt; xml';
    Encode::Arabic::Buckwalter-&gt;demode(undef, undef, 'strip _');
    $decode = "Aiqora&gt;o h`*aA {l_n~a_S~a bi___{notibaAhK.";
    $encode = encode 'buckwalter', decode 'buckwalter', $decode;
    # $encode eq "AiqraO h`*aA Aln~aS~a biAntibaAhK."</code></pre><h2>DESCRIPTION</h2>
<p>Tim Buckwalter's notation is a one-to-one transliteration of the Arabic script for Modern Standard Arabic, using lower ASCII characters to encode the graphemes of the original script. This system has been very popular in Natural Language Processing, however, there are limits to its applicability due to numerous non-alphabetic codes involved.</p> <h3>IMPLEMENTATION</h3>
<p>The module takes care of the Encode::Encoding programming interface, while the effective code is Tim Buckwalter's &quot;tr&quot;ick:</p>

<pre>    $encode =~ tr[\x{060C}\x{061B}\x{061F}\x{0621}-\x{063A}\x{0640}-\x{0652}    # !! no break in true perl !!
                  \x{0670}\x{0671}\x{067E}\x{0686}\x{0698}\x{06A4}\x{06AF}\x{0660}-\x{0669}]
                 [,;?'|&gt;&amp;&lt;}AbptvjHxd*rzs$SDTZEg_fqklmnhwYyFNKaui~o`{PJRVG0-9];
    $decode =~ tr[,;?'|&gt;&amp;&lt;}AbptvjHxd*rzs$SDTZEg_fqklmnhwYyFNKaui~o`{PJRVG0-9]
                 [\x{060C}\x{061B}\x{061F}\x{0621}-\x{063A}\x{0640}-\x{0652}    # !! no break in true perl !!
                  \x{0670}\x{0671}\x{067E}\x{0686}\x{0698}\x{06A4}\x{06AF}\x{0660}-\x{0669}];
</pre> <h3>EXPORTS &amp; MODES</h3>
<p>If the first element in the list to &quot;use&quot; is &quot;:xml&quot;, the alternative mapping is introduced that suits the <b>XML etiquette</b>. This option is there only to replace the &quot;&gt;&amp;&lt;&quot; reserved characters by &quot;OWI&quot; while still having a one-to-one notation. There is no XML parsing involved, and the markup would get distorted if subject to &quot;decode&quot;!</p>

<pre>    $using_xml = eval q { use Encode::Arabic::Buckwalter ':xml'; decode 'buckwalter', 'OWI' };
    $classical = eval q { use Encode::Arabic::Buckwalter;        decode 'buckwalter', '&gt;&amp;&lt;' };
    # $classical eq $using_xml and $classical eq &quot;\x{0623}\x{0624}\x{0625}&quot;
</pre>
<p>The module exports as if &quot;use Encode&quot; also appeared in the package. The other &quot;import&quot; options are just delegated to Encode and imports performed properly.</p>
<p>The <b>conversion modes</b> of this module allow one to override the setting of the &quot;:xml&quot; option, in addition to filtering out diacritical marks and stripping off <i>kashida</i>. The modes and aliases relate like this:</p>

<pre>    our %Encode::Arabic::Buckwalter::modemap = (
            'default'       =&gt; 0,   'undef'         =&gt; 0,
            'fullvocalize'  =&gt; 0,   'full'          =&gt; 0,
            'nowasla'       =&gt; 4,
            'vocalize'      =&gt; 3,   'nosukuun'      =&gt; 3,
            'novocalize'    =&gt; 2,   'novowels'      =&gt; 2,   'none'          =&gt; 2,
            'noshadda'      =&gt; 1,   'noneplus'      =&gt; 1,
        );
</pre>
<dl> 
<dt>enmode (<i></i><i>$obj</i><i>,</i> $mode, $xml, $kshd)</dt> 
 
<dt>demode (<i></i><i>$obj</i><i>,</i> $mode, $xml, $kshd)</dt> 
<dd>These methods can be invoked directly or through the respective functions of Encode::Arabic. The meaning of the extra parameters follows from the examples of usage.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Encode::Arabic, Encode, Encode::Encoding</p>
<p>Tim Buckwalter's Qamus &lt;http://www.qamus.org/&gt;</p>
<p>Buckwalter Arabic Morphological Analyzer <br/> &lt;http://www.ldc.upenn.edu/Catalog/CatalogEntry.jsp?catalogId=LDC2002L49&gt;</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2016 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
