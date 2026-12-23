---

title: "bibtexu(1)"
name: "bibtexu"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bibtexu/"
description: "bibtexu – UTF-8 Big BibTeX"
---

<p>bibtexu – UTF-8 Big BibTeX</p> <h2>SYNOPSIS</h2>
<pre><code>bibtexu [options] aux-file</code></pre><h2>DESCRIPTION</h2>
<p><b>BibTeXu</b> is the Unicode-compliant version of BibTeX. It is largely based on Niel Kempson's BibTeX8, and it provides a better support for UTF-8 by integrating ICU library. Therefore, <b>BibTeXu</b> no longer requires the Codepage and Sort order (&quot;CS&quot;) file; instead, the method of sorting and case-changing can be controlled via command-line options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b> <b>--help</b></dt> 
<dd>display some brief help text.</dd> 
<dt><b>-d</b> <b>--debug</b> TYPE</dt> 
<dd>report debugging information. TYPE is one or more of all, csf, io, mem, misc, search.</dd> 
<dt><b>-s</b> <b>--statistics</b></dt> 
<dd>report internal statistics.</dd> 
<dt><b>-t</b> <b>--trace</b></dt> 
<dd>report execution tracing.</dd> 
<dt><b>-v</b> <b>--version</b></dt> 
<dd>report BibTeX version.</dd> 
<dt><b>-l</b> <b>--language</b> LANG</dt> 
<dd>use language LANG to convert strings to low case. This argument is passed to ICU library.</dd> 
<dt><b>-o</b> <b>--location</b> LANG</dt> 
<dd>use language LANG for sorting. This argument is passed to ICU library.</dd> 
<dt><b>-B</b> <b>--big</b></dt> 
<dd>set large BibTeX capacity.</dd> 
<dt><b>-H</b> <b>--huge</b></dt> 
<dd>set huge BibTeX capacity.</dd> 
<dt><b>-W</b> <b>--wolfgang</b></dt> 
<dd>set really huge BibTeX capacity for Wolfgang.</dd> 
<dt><b>-M</b> <b>--min_crossrefs</b> ##</dt> 
<dd>set min_crossrefs to ##.</dd> 
<dt><b>--mstrings</b> ##</dt> 
<dd>allow ## unique strings.</dd>
</dl> <h2>UNICODE SUPPORT</h2>
<p><b>BibTeXu</b> supports extended features to handle Unicode characters. Several built-in functions in bibliography styles are enhanced as follows.</p>
<dl> 
<dt><b>&amp;</b></dt> 
<dd>Pops the top two (integer) literals and pushes their bitwise AND.</dd> 
<dt><b>|</b></dt> 
<dd>Pops the top two (integer) literals and pushes their bitwise OR.</dd> 
<dt><b>add.period$</b></dt> 
<dd>Pops the top (string) literal, adds a `.' to it if the last non`}' character isn't a `.', `?', `!' or a Unicode punctuation mark and pushes this resulting string. The mark may be U+203C, U+203D, U+2047, U+2048, U+2049, U+3002, U+FF01, U+FF0E or U+FF1F.</dd> 
<dt><b>chr.to.int$</b></dt> 
<dd>Pops the top (string) literal, makes sure it's a multibyte string of a single Unicode code point, converts it to the corresponding Unicode scalar value (integer), and pushes this integer.</dd> 
<dt><b>int.to.chr$</b></dt> 
<dd>Pops the top (integer) literal, interpreted as the Unicode scalar value of a single code point, converts it to the corresponding single character multibyte string, and pushes this string.</dd> 
<dt><b>num.names$</b>, <b>format.name$</b></dt> 
<dd>The function is the same as original BibTeX but an Ideographic/Fullwidth Comma (U+3001, U+FF0C) in addition to an &quot; and &quot; string is accepted as a separator between persons and Ideographic Space (U+3000) in addition to a space &quot; &quot; is accepted as a separator between a family name and a given name.</dd> 
<dt><b>substring$</b>, <b>text.length$</b>, <b>text.prefix$</b></dt> 
<dd>The function is the same as original BibTeX but the unit of operand numbers is Unicode code point.</dd> 
<dt><b>change.case$</b></dt> 
<dd>The function is the same as original BibTeX but letters of non-english Latin, Greek and Cyrillic are supported.</dd> 
<dt><b>width$</b></dt> 
<dd>The function is the same as original BibTeX but letters of Latin-1 and Latin Extended-A and CJK characters are supported.</dd> 
<dt><b>is.cjk.str$</b></dt> 
<dd>Pops the top (string) literal, set flag bits to an integer if CJK characters are found in the string, and pushes the resulting integer, otherwise pushes 0. Flags 0x001, 0x002, 0x004, 0x008 and 0x800 are corresponding to Hanzi (Kanji, Hanja), Kana, Hangul, Bopomofo and other CJK characters, respectively. For example, an integer 0x003 will be pushed if Hanzi and Kana characters are found in a poped string literal.</dd> 
<dt><b>is.kanji.str$</b></dt> 
<dd>Same as <b>is.cjk.str$</b> for compatibility with (u)pBibTeX.</dd>
</dl> <h2>SEE ALSO</h2>
<p>More detailed description of <b>BibTeXu</b> is available at $TEXMFDIST/doc/bibtexu/README.</p> <h2>AUTHORS</h2>
<p><b>BibTeXu</b> was written by Yannis Haralambous and his students. It is maintained as part of TeX Live.</p>
<p>This manpage was written for TeX Live.</p>
