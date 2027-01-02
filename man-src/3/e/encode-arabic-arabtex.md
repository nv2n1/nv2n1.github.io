---
title: "Encode::Arabic::ArabTeX(3)"
name: "encode-arabic-arabtex"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-arabic-arabtex/"
description: "Encode::Arabic::ArabTeX – Interpreter of the ArabTeX notation of Arabic"
---

<p>Encode::Arabic::ArabTeX – Interpreter of the ArabTeX notation of Arabic</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode::Arabic::ArabTeX;        # imports just like 'use Encode' would, plus extended options
    while ($line = &lt;&gt;) {                # maps the ArabTeX notation for Arabic into the Arabic script
        print encode 'utf8', decode 'arabtex', $line;       # 'ArabTeX' alias 'Lagally' alias 'TeX'
    }
    # ArabTeX lower ASCII transliteration &lt;--&gt; Arabic script in Perl's internal format
    $string = decode 'ArabTeX', $octets;
    $octets = encode 'ArabTeX', $string;
    Encode::Arabic::ArabTeX-&gt;encoder('dump' =&gt; '!./encoder.code');  # dump the encoder engine to file
    Encode::Arabic::ArabTeX-&gt;decoder('load');   # load the decoder engine from module's extra sources</code></pre><h2>DESCRIPTION</h2>
<p>ArabTeX is an excellent extension to TeX/LaTeX designed for typesetting the right-to-left scripts of the Orient. It comes up with very intuitive and comprehensible lower ASCII transliterations, the expressive power of which is even better than that of the scripts.</p>
<p>Encode::Arabic::ArabTeX implements the rules needed for proper interpretation of the ArabTeX notation of Arabic. The conversion ifself is done by Encode::Mapper, and the user interface is built on the Encode::Encoding module.</p> <h3>ENCODING BUSINESS</h3>
<p>Since the ArabTeX notation is not a simple mapping to the graphemes of the Arabic script, encoding the script into the notation is ambiguous. Two different strings in the notation may correspond to identical strings in the script. Heuristics must be engaged to decide which of the representations is more appropriate.</p>
<p>Together with this bottle-neck, encoding may not be perfectly invertible by the decode operation, due to over-generation or approximations in the encoding algorithm.</p>
<p>There are situations where conversion from the Arabic script to the ArabTeX notation is still convenient and useful. Imagine you need to edit the data, enhance it with vowels or other diacritical marks, produce phonetic transcripts and trim the typography of the script ... Do it in the ArabTeX notation, having an unrivalled control over your acts!</p>
<p>Nonetheless, encoding is not the very purpose for this module's existence ;)</p> <h3>DECODING BUSINESS</h3>
<p>The module decodes the ArabTeX notation as defined in the User Manual Version 4.00 of March 11, 2004, &lt;ftp://ftp.informatik.uni-stuttgart.de/pub/arabtex/doc/arabdoc.pdf&gt;. The implementation uses three levels of Encode::Mapper engines to solve the problem:</p>
<dl> 
<dt><i>Hamza</i> writing</dt> 
<dd><i>Hamza</i> carriers are determined from the context in accordance with the Arabic orthographical conventions. The first level of mapping expands every &quot;&lt;'&gt;&quot; into the verbatim encoding of the relevant carrier. This level of processing can become optional, if people ever need to encode the <i>hamza</i> carriers explicitly. <p>Interpretation of geminated <i>hamza</i> &quot;&lt;''&gt;&quot; is <b>correct</b> here, as opposed to ArabTeX itself. In order to deduce the proper spelling rules, we resorted to &lt;http://www.arabic-morphology.com/&gt; and experimented with words like &quot;&lt;ra''asa&gt;&quot;, &quot;&lt;ru''isa&gt;&quot;, &quot;&lt;tara''usuN&gt;&quot;, etc.</p> <p>On this level, word-internal occurrences of &quot;&lt;T&gt;&quot; get translated into &quot;&lt;t&gt;&quot;, which is an extension to the notation that simplifies some requirements in modeling of the Arabic morphology.</p> </dd> 
<dt>Grapheme generation</dt> 
<dd>The core level includes most of the rules needed, and converts the ArabTeX notation to Arabic graphemes in Unicode. The engine recognizes all the consonants of Modern Standard Arabic, plus the following letters:  <pre>                    [ &quot;|&quot;,           &quot;&quot;         ],              # invisible consonant
                    [ &quot;B&quot;,           &quot;\x{0640}&quot; ],              # consonantal ta.twil
                    [ &quot;T&quot;,           &quot;\x{0629}&quot; ],              # ta' marbu.ta
                    [ &quot;H&quot;,           &quot;\x{0629}&quot; ],              # ta' marbu.ta silent
                    [ &quot;p&quot;,           &quot;\x{067E}&quot; ],              # pa'
                    [ &quot;v&quot;,           &quot;\x{06A4}&quot; ],              # va'
                    [ &quot;g&quot;,           &quot;\x{06AF}&quot; ],              # gaf
                    [ &quot;c&quot;,           &quot;\x{0681}&quot; ],              # .ha with hamza
                    [ &quot;^c&quot;,          &quot;\x{0686}&quot; ],              # gim with three
                    [ &quot;,c&quot;,          &quot;\x{0685}&quot; ],              # _ha with three
                    [ &quot;^z&quot;,          &quot;\x{0698}&quot; ],              # zay with three
                    [ &quot;^n&quot;,          &quot;\x{06AD}&quot; ],              # kaf with three
                    [ &quot;^l&quot;,          &quot;\x{06B5}&quot; ],              # lam with bow above
                    [ &quot;.r&quot;,          &quot;\x{0695}&quot; ],              # ra' with bow below
    </pre> <p>There are many nice features in the notation, like assimilation, gemination, hyphenation, all implemented here. Defective and historical writings of vowels are supported, too! Try yourself if your fonts can handle these ;)</p> <p>Word-initial sequences like &quot;&lt;lV-all&gt;&quot;, &quot;&lt;lV-al-&gt;&quot;, &quot;&lt;lV-al-CC&gt;&quot; and &quot;&lt;lV-aC-C&gt;&quot;, where &quot;V&quot; stands for a short, possibly quoted or missing, vowel, and &quot;C&quot; represents a fixed consonant, are processed according to the requirements of the Arabic orthography. Thus, &quot;&lt;li-al-laylaTi&gt;&quot; reduces to &quot;&lt;li-llaylaTi&gt;&quot;, &quot;&lt;li-al-rra^guli&gt;&quot; becomes &quot;&lt;lir-ra^guli&gt;&quot;, and &quot;&lt;la-al-ma^gdu&gt;&quot; equals &quot;&lt;lal-ma^gdu&gt;&quot;, while &quot;&lt;li-alla_dI&gt;&quot; turns into &quot;&lt;lilla_dI&gt;&quot;.</p> </dd> 
<dt><i>Wasla</i> and ligatures</dt> 
<dd><i>Wasla</i> is introduced if there is a preceding long or short vowel, and the blank space is one newline, one tabulator, or up to four single spaces. Optionally, diacritical marks in between <i>laam</i> and <i>'alif</i> go after the latter letter, since most of the current systems rendering the Arabic script do not produce the desired ligatures if the two kinds of graphemes are not adjacent immediately.</dd>
</dl>
<p>There are modes and options in ArabTeX that have not been dealt with yet in Encode::Arabic::ArabTeX. Still, mutual consistency of the systems is very high. This new release does support <b>vowel quoting</b> and works in the ArabTeX's &quot;\vocalize&quot; mode by default. The other <b>conversion modes</b> are implemented, too, as described below within the &quot;enmode&quot; and &quot;demode&quot; methods.</p> <h3>EXPORTS, ENGINES &amp; MODES</h3>
<p>The module exports as if &quot;use Encode&quot; also appeared in the package. The &quot;import&quot; options, except for the first-place subsequence of &quot;:xml&quot;, &quot;:simple&quot; or &quot;:describe&quot;, are just delegated to Encode and imports performed properly.</p>
<p>If the first element in the list to &quot;use&quot; is &quot;:xml&quot;, all XML markup, or rather any <b>data enclosed in</b> the well-paired and non-nested <b>angle brackets</b> &quot;&lt;&quot; and &quot;&gt;&quot;, will be preserved. Properties of the Encode::Arabic::ArabTeX engines can be generally controlled through the Encode::Mapper API.</p>
<p>In case the next, possibly the first, element in this list is &quot;:simple&quot;, <b>rules</b> in the engines <b>get simplified</b> so that quotes be mapped to empty strings and infrequent or experimental notations of vowels not be interpreted in the extra manner of ArabTeX. Using &quot;:simple&quot; is recommended for simple every-day tasks where these nuances would have no impact and where full initialization would be bothering.</p>
<p>The &quot;:describe&quot; option calls the Encode::Mapper's &quot;describe&quot; method on the module's engines right after their compilation.</p>
<p>Initialization of the engines takes place the first time they are used, unless they have already been defined. There are two explicit methods for it:</p>
<dl> 
<dt>encoder</dt> 
<dd>Initialize or redefine the encoder engine. If no parameters are given, rules in the module are compiled into a list of Encode::Mapper objects. Currently, the &quot;--dump&quot; and &quot;--load&quot; options have some experimental meaning.</dd> 
<dt>decoder</dt> 
<dd>See the description of &quot;encoder&quot;.</dd>
</dl>
<p>There are five <b>conversion modes</b> currently recognized in this module, and their aliases are mapped according to the module's %modemap hash. Selection of the appropriate mode is done best through the &quot;enmode&quot; and &quot;demode&quot; functions of Encode::Arabic, or with a direct call of the namesake methods in Encode::Arabic::ArabTeX:</p>

<pre>    our %Encode::Arabic::ArabTeX::modemap = (           # the module provides these definitions
            'default'       =&gt; 3,                           'undef'         =&gt; 0,
            'fullvocalize'  =&gt; 4,   'full'          =&gt; 4,
            'vocalize'      =&gt; 3,   'nosukuun'      =&gt; 3,
            'novocalize'    =&gt; 2,   'novowels'      =&gt; 2,   'none'          =&gt; 2,
            'noshadda'      =&gt; 1,   'noneplus'      =&gt; 1,
        );
    # the function calls might be preferred as more comfortable
    Encode::Arabic::demode 'arabtex', 'full';           # like 'encode' and 'decode' of Encode
    Encode::Arabic::ArabTeX-&gt;demode('fullvocalize');    # like the Encode::Encoding interfaces
    # how modes can be set easily
    use Encode::Arabic ':modes';   enmode 'arabtex', 'undef';   demode 'arabtex', 'noneplus';
</pre>
<dl> 
<dt>enmode</dt> 
<dd>Currently in development. The mode is fixed to 'undef' internally.</dd> 
<dt>demode</dt> 
<dd>Enforces the proper version of the final, third level of the Encode::Mapper engines.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Encode::Arabic, Encode::Mapper, Encode::Encoding, Encode</p>
<p>ArabTeX system &lt;ftp://ftp.informatik.uni-stuttgart.de/pub/arabtex/arabtex.htm&gt;</p>
<p>Klaus Lagally &lt;http://www.informatik.uni-stuttgart.de/ifi/bs/people/lagall_e.htm&gt;</p>
<p>ArabTeX extensions &lt;http://sourceforge.net/projects/encode-arabic/&gt;</p>
<p>ArabXeTeX &lt;http://tug.ctan.org/info/?id=arabxetex&gt;</p>
<p>Encode Arabic: Exercise in Functional Parsing <br/> &lt;http://ufal.mff.cuni.cz/padt/online/2006/06/encode-arabic.html&gt;</p> <h2>AUTHOR</h2>
<p>Otakar Smrz &quot;&lt;otakar-smrz users.sf.net&gt;&quot;, &lt;http://otakar-smrz.users.sf.net/&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2003-2010 Otakar Smrz</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
