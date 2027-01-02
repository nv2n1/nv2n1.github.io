---
title: "konwert(1)"
name: "konwert"
section: "1"
letter: "k"
url: "/docs/linux/man/1-konwert/"
description: "konwert – interface for various character encoding conversions"
---

<p>konwert – interface for various character encoding conversions</p> <h2>SYNOPSIS</h2>
<pre><code>konwert FILTER [FILE]... [-o DEST | -O]</code></pre><h2>DESCRIPTION</h2>
<p>Konwert allows filtering multiple files through multiple filters. It filters the specified <i>FILE</i>s, or stdin if none are given.</p>
<p>Simple <i>FILTER</i> is the name of an executable file from the directory <i>~/.konwert/filters</i> or the system-wide one, normally <i>/usr/share/konwert/filters</i>. Such program itself filters stdin to stdout.</p>
<p>The filtering rule can be more complex:</p>
<p><b>konwert</b> <i>FILTER1</i><b>+</b><i>FILTER2</i> means <b>konwert</b> <i>FILTER1</i> | <b>konwert</b> <i>FILTER2</i>.</p>
<p><b>konwert</b> <i>FORMAT1</i><b>-</b><i>FORMAT2,</i> unless such filter exists, tries to find a common <i>FORMAT3</i>, such that both filters <i>FORMAT1</i><b>-</b><i>FORMAT3</i> and <i>FORMAT3</i><b>-</b><i>FORMAT1</i> do exist.</p>
<p><b>konwert</b> <i>FILTER</i><b>/</b><i>ARG</i><b>/...</b> passes arguments to the filter. Arguments can also be specified here: <i>FORMAT1</i><b>/</b><i>ARGS</i><b>-</b><i>FORMAT2.</i> The meaning of arguments depends on the particular filter.</p>
<p><b>konwert</b> <b>'(</b><i>COMMAND ARGS...</i><b>)'</b> executes this arbitrary shell command. This is useful with <b>-o</b> or <b>-O</b> options. The command cannot contain the string <b>)+</b>, which will terminate this filter's specification.</p> <h3>OPTIONS</h3>
<dl> 
<dt><b>-o</b> <i>DEST</i></dt> 
<dd>output goes to this file/directory instead of stdout</dd> 
<dt><b>-O</b></dt> 
<dd>every input file is replaced with its translation</dd> 
<dt><b>--help</b></dt> 
<dd>display help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>Redirecting output to one of the source files with either <b>-o</b> or <b>&gt;</b> instead of <b>-O</b> will corrupt it! Option <b>-O</b> creates a temporary file in <i>/tmp</i> and later copies it back onto the source.</p> <h2>CHARACTER ENCODING CONVERSIONS</h2>
<p>You can convert text between any two charsets, for example <b>konwert</b> <b>cp437-iso2</b>.</p>
<p>Characters unavailable in the target charset will be substituted with approximations with available ones. The approximations need not be single characters.</p>
<p>The following character sets are currently supported:</p>
<dl> 
<dt><b>ascii</b></dt> 
<dd>7bit ASCII</dd> 
<dt><b>utf8 = unicode</b></dt> 
<dd>Unicode UTF-8</dd> 
<dt><b>iso1 = isolatin1</b></dt> 
<dd>ISO-8859-1 aka ISO Latin 1 (Western European)</dd> 
<dt><b>iso2 = isolatin2</b></dt> 
<dd>ISO-8859-2 aka ISO Latin 2 (Central European)</dd> 
<dt><b>iso3 = isolatin3</b></dt> 
<dd>ISO-8859-3 aka ISO Latin 3 (Esperanto)</dd> 
<dt><b>iso4 = isolatin4</b></dt> 
<dd>ISO-8859-4 aka ISO Latin 4 (Baltic)</dd> 
<dt><b>iso5 = isolatincyr</b></dt> 
<dd>ISO-8859-5 (Cyrillic)</dd> 
<dt><b>iso6 = isolatinarabic</b></dt> 
<dd>ISO-8859-6 (Arabic)</dd> 
<dt><b>iso7 = isolatingreek</b></dt> 
<dd>ISO-8859-7 (Greek)</dd> 
<dt><b>iso8 = isolatinhebrew</b></dt> 
<dd>ISO-8859-8 (Hebrew)</dd> 
<dt><b>iso9 = isolatin5 = isolatintur</b></dt> 
<dd>ISO-8859-9 aka ISO Latin 5 (Turkish)</dd> 
<dt><b>iso10 = isolatin6 = isolatinnordic</b></dt> 
<dd>ISO-8859-10 aka ISO Latin 6 (Nordic)</dd> 
<dt><b>iso12 = isolatin7 = isolatinceltic</b></dt> 
<dd>ISO-8859-12 aka ISO Latin 6 (Celtic) - Draft</dd> 
<dt><b>iso13 = isolatin8 = isolatinbaltic</b></dt> 
<dd>ISO-8859-13 aka ISO Latin 6 (Baltic) - Draft</dd> 
<dt><b>iso14 = isolatin9 = isolatinsami</b></dt> 
<dd>ISO-8859-14 aka ISO Latin 6 (Sámi) - Draft</dd> 
<dt><b>iso15</b></dt> 
<dd>ISO-8859-15 - Draft</dd> 
<dt><b>koi8r</b></dt> 
<dd>KOI8-R (Russian)</dd> 
<dt><b>koi8u</b></dt> 
<dd>KOI8-U (Ukrainian, Byelorussian)</dd> 
<dt><b>koi8uni</b></dt> 
<dd>KOI8-Uni (Cyrillic)</dd> 
<dt><b>cp1250 = wince = winlatin2</b></dt> 
<dd>Windows CP-1250 aka Win Latin 2 (Central European)</dd> 
<dt><b>cp1251 = wincyr</b></dt> 
<dd>Windows CP-1251 (Cyrillic)</dd> 
<dt><b>cp1252 = winwest = winlatin1</b></dt> 
<dd>Windows CP-1252 aka Win Latin 1 (Western European)</dd> 
<dt><b>cp1253 = wingr</b></dt> 
<dd>Windows CP-1253 (Greek)</dd> 
<dt><b>cp1254 = wintur</b></dt> 
<dd>Windows CP-1254 (Turkish)</dd> 
<dt><b>cp1255 = winhebrew</b></dt> 
<dd>Windows CP-1255 (Hebrew)</dd> 
<dt><b>cp1256 = winarabic</b></dt> 
<dd>Windows CP-1256 (Arabic)</dd> 
<dt><b>cp1257 = winbaltic</b></dt> 
<dd>Windows CP-1257 (Baltic)</dd> 
<dt><b>cp1258 = winviet</b></dt> 
<dd>Windows CP-1258 (Vietnamese)</dd> 
<dt><b>cp437 = icmeng</b></dt> 
<dd>DOS CP-437 (English)</dd> 
<dt><b>cp737 = dosgreek</b></dt> 
<dd>DOS CP-737 (Greek)</dd> 
<dt><b>cp775 = dosbaltic</b></dt> 
<dd>DOS CP-775 (Baltic)</dd> 
<dt><b>cp850 = doswest = doslatin1</b></dt> 
<dd>DOS CP-850 aka DOS Latin 1 (Western European)</dd> 
<dt><b>cp852 = dosce = doslatin2</b></dt> 
<dd>DOS CP-852 aka DOS Latin 2 (Central European)</dd> 
<dt><b>cp855 = doscyr</b></dt> 
<dd>DOS CP-855 (Cyrillic)</dd> 
<dt><b>cp857 = dostur</b></dt> 
<dd>DOS CP-857 (Turkish)</dd> 
<dt><b>cp860 = dosportugal</b></dt> 
<dd>DOS CP-860 (Portugal)</dd> 
<dt><b>cp861 = dosiceland</b></dt> 
<dd>DOS CP-861 (Icelandic)</dd> 
<dt><b>cp862 = doshebrew</b></dt> 
<dd>DOS CP-862 (Hebrew)</dd> 
<dt><b>cp863 = doscanadfr</b></dt> 
<dd>DOS CP-863 (Canadian French)</dd> 
<dt><b>cp864 = dosarabic</b></dt> 
<dd>DOS CP-864 (Arabic)</dd> 
<dt><b>cp865 = dosnordic</b></dt> 
<dd>DOS CP-865 (Nordic)</dd> 
<dt><b>cp866 = dosrussian</b></dt> 
<dd>DOS CP-866 (Russian)</dd> 
<dt><b>cp869 = dosgreek2</b></dt> 
<dd>DOS CP-869 (Greek2)</dd> 
<dt><b>cp874 = dosthai</b></dt> 
<dd>DOS CP-874 (Thai)</dd> 
<dt><b>mac</b></dt> 
<dd>Macintosh Roman (Western European)</dd> 
<dt><b>macce</b></dt> 
<dd>Macintosh Central European</dd> 
<dt><b>maccyr</b></dt> 
<dd>Macintosh Cyrillic</dd> 
<dt><b>macgreek</b></dt> 
<dd>Macintosh Greek</dd> 
<dt><b>maciceland</b></dt> 
<dd>Macintosh Icelandic</dd> 
<dt><b>mactur</b></dt> 
<dd>Macintosh Turkish</dd> 
<dt><b>csk</b>,</dt> 
 
<dt><b>cyfromat</b>,</dt> 
 
<dt><b>dhn</b>,</dt> 
 
<dt><b>fidomazovia</b>,</dt> 
 
<dt><b>iea</b>,</dt> 
 
<dt><b>logic</b>,</dt> 
 
<dt><b>mazovia</b>,</dt> 
 
<dt><b>microvex</b></dt> 
<dd>DOS charsets for Polish</dd> 
<dt><b>amigapl</b>,</dt> 
 
<dt><b>fat</b>,</dt> 
 
<dt><b>xjp</b></dt> 
<dd>Amiga charsets for Polish</dd> 
<dt><b>kamenicky</b></dt> 
<dd>DOS charset for Czech and Slovak</dd> 
<dt><b>wingreek</b></dt> 
<dd>WinGreek (Windows font-based encoding for ancient Greek)</dd> 
<dt><b>babelpl</b></dt> 
<dd>TeX [polish]{babel}: <i>&quot;a&quot;c&quot;e&quot;l&quot;n&quot;o&quot;s&quot;z&quot;r</i></dd> 
<dt><b>ciachy</b></dt> 
<dd>TeX \prefixing: <i>/a/c/e/l/n/o/s/x/z</i></dd> 
<dt><b>xmetodo</b></dt> 
<dd>Esperanto: <i>cx gx hx jx sx ux</i> (<i>vx w</i>)</dd> 
<dt><b>hmetodo</b></dt> 
<dd>Esperanto: <i>ch gh hh jh sh u</i></dd> 
<dt><b>antauxcxap</b></dt> 
<dd>Esperanto: <i>^c ^g ^h ^j ^s ^u</i> (<i>~u</i>)</dd> 
<dt><b>postcxap</b></dt> 
<dd>Esperanto: <i>c^ g^ h^ j^ s^ u^</i> (<i>u~</i>)</dd> 
<dt><b>apostrofoj</b></dt> 
<dd>Esperanto: <i>c' g' h' j' s' u'</i></dd> 
<dt><b>malapostrofoj</b></dt> 
<dd>Esperanto: <i>c` g` h` j` s` u`</i></dd> 
<dt><b>viscii</b></dt> 
<dd>VISCII (Vietnamese)</dd> 
<dt><b>viqri</b></dt> 
<dd>Vietnamese Quoted Readable Implicit</dd> 
<dt><b>htmldec</b></dt> 
<dd>SGML/HTML character references (decimal): <i>&amp;#198; &amp;#283; &amp;#8594;</i></dd> 
<dt><b>htmlhex</b></dt> 
<dd>SGML/HTML character references (hexadecimal): <i>&amp;#xC6; &amp;#x11B; &amp;#x2192;</i></dd> 
<dt><b>htmlent</b></dt> 
<dd>SGML/HTML character entities (names): <i>&amp;AElig; &amp;ecaron &amp;rarr;</i></dd> 
<dt><b>html</b></dt> 
<dd>All three above (only as input format)</dd> 
<dt><b>tex</b></dt> 
<dd>TeX with some LaTeX or AMS-TeX extensions. There is no distinction between normal and math mode - you will probably have to insert some <i>$</i>'s manually.</dd> 
<dt><b>mnemonic</b></dt> 
<dd>RFC 1345 mnemonics preceded by <i>&amp;</i></dd> 
<dt><b>mnemonic1</b></dt> 
<dd>RFC 1345 mnemonics preceded by <i>`</i></dd> 
<dt><b>any/</b><i>LANGUAGE</i> (e.g. <b>any/pl-iso2</b>)</dt> 
<dd>This special input format will detect the encoding automatically, basing on the frequencies of characters found in text. Every language is associated with a set of possible encodings used for it and average frequencies of its letters (excluding ASCII letters). The best fitting encoding is used for conversion. Currently supported languages are <b>cs</b> (Czech), <b>de</b> (German), <b>el</b> (Greek), <b>eo</b> (Esperanto), <b>es</b> (Spanish), <b>fr</b> (French), <b>he</b> (Hebrew), <b>it</b> (Italian), <b>pl</b> (Polish), <b>pt</b> (Portuguese), <b>ru</b> (Russian), and <b>sv</b> (Swedish).</dd> 
<dt><b>varpl</b></dt> 
<dd>Mixed Polish ISO-8859-2, CP-1250, and UTF-8. If you are reading Polish newsgroups I suggest putting it as a filter in your newsreader (for speed improvement it's better to call it directly, rather than through konwert).</dd> 
<dt><b>vareo</b></dt> 
<dd>Mixed various Esperanto encodings.</dd>
</dl> <h2>OPTIONS CONTROLLING THE ABOVE CONVERSIONS</h2>
<dl> 
<dt><b>/1</b> (e.g. <b>konwert iso2-ascii/1</b>)</dt> 
<dd>Each unavailable character will be replaced only with a single approximate char, not string. This is useful with the filterm program or with preformatted text. This option is automatically turned on when a filter is used as output for filterm.</dd> 
<dt><b>/html</b></dt> 
<dd>Text is assumed to be HTML. The characters <i>&quot; &amp; &lt; &gt;</i> resulting from other characters' approximations will be properly escaped as <i>&amp;quot; &amp;amp; &amp;lt;</i> <i>&amp;gt;</i>. The <i>&lt;META http-equiv=&quot;content-type&quot; content=&quot;text/html; charset=...&quot;&gt;</i> header will be fixed if present.</dd> 
<dt><b>/htmldec</b></dt> 
<dd>Convert META as above. Unavailable characters will be encoded in &amp;#Unicode;.</dd> 
<dt><b>/htmlhex</b></dt> 
<dd>Convert META as above. Unavailable characters will be encoded in hexadecimal &amp;#xUnicode;.</dd> 
<dt><b>/tex</b></dt> 
<dd>Unavailable characters will be described in TeX. Characters <i># $ % &amp; \ ^ _ { | } ~</i> resulting from some characters' approximations will be properly escaped into <i>\# \% \&amp; $\backslash$ \^{} \_ \{ $|$ \}</i> <i>\\~{}</i>.</dd> 
<dt><b>/asciichar</b></dt> 
<dd>Recognizes some ASCII representations of characters, e.g. <i>(c) ... 1/2</i> <i>&gt;=</i>.</dd> 
<dt><b>/rosyjski</b></dt> 
<dd>Russian text will be replaced with its Polish phonetic transcription.</dd>
</dl>
<p>Some output filters can use the language information for choosing better approximations of unavailable letters, for example <b>/de</b> (German): <i>ä</i> → <i>ae</i> instead of <i>a</i>.</p> <h2>OTHER FILTERS</h2>
<dl> 
<dt><b>any/<i>LANGUAGE</i>-test</b></dt> 
<dd>Detects the encoding, but instead of text conversion only shows the encoding's name. The additional option <b>/all</b> shows all possible encodings, sorted from better to worse ones.</dd> 
<dt><b>cr</b></dt> 
 
<dt><b>lf</b></dt> 
 
<dt><b>crlf</b></dt> 
<dd>Force specific end-of-line marker convention. <b>cr</b> = Macintosh, <b>lf</b> = Unix and Amiga, <b>crlf</b> = Windows and DOS. The input convention is detected automatically.</dd> 
<dt><b>expand</b></dt> 
<dd>Expands tabs into spaces (uses the textutils program expand).</dd> 
<dt><b>unexpand</b></dt> 
<dd>Compresses spaces into tabs (uses the textutils program unexpand).</dd> 
<dt><b>rmspacesateol</b></dt> 
<dd>Removes spaces and tabs at end of line.</dd> 
<dt><b>qp-8bit</b></dt> 
 
<dt><b>8bit-qp</b></dt> 
<dd>MIME Quoted Printable encoding: <i>=A3=F3d=BC</i>.</dd> 
<dt><b>rtf-8bit</b></dt> 
 
<dt><b>8bit-rtf</b></dt> 
<dd>Rich Text Format: <i>\\'a3\\'f3d\\'9f</i>.</dd> 
<dt><b>txt-htmlchar</b></dt> 
<dd>Escapes <i>&quot; &amp; &lt; &gt;</i> into SGML/HTML entities <i>&amp;quot; &amp;amp; &amp;lt;</i> <i>&amp;gt;</i>. Useful for including a text file inside HTML &lt;PRE&gt; &lt;/PRE&gt; tags.</dd> 
<dt><b>htmlchar-txt</b></dt> 
<dd>Reverse.</dd> 
<dt><b>rot13</b></dt> 
<dd>Guvf vf n qrzbafgengvba bs ebg13.</dd> 
<dt><b>toupper</b></dt> 
 
<dt><b>tolower</b></dt> 
<dd>Self-explanatory. Currently ASCII only.</dd> 
<dt><b>prn7pl</b></dt> 
<dd>Converts polish chars to control sequences for EPSON-compatible printer. Using only 7-bit chars, backspacing printer's head and vertical positioning chars ,.'` it creates pseudo-polish glyphs. You can specify options: <b>/nlq</b> (default) which optimizes output for better quality printers and <b>/draft</b> - useful for ex. for 9-nails printer.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/konwert/filters/*</i></dt> 
 
<dt><i>~/.konwert/filters/*</i></dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>trs</b>(1), <b>filterm</b>(1)</p> <h2>BUGS</h2>
<p>APPLE character in mac* charsets, and CH and ch characters in koi8cs are not preserved in conversion even when they are available. Also they don't respect the /1 option. Reason: they are not in Unicode.</p> <h2>COPYRIGHT</h2>
<p>Konwert is a package for conversion between various character encodings.</p>
<p>Copyright (c) 1998 Marcin 'Qrczak' Kowalczyk</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p> <h2>AUTHOR</h2>
<pre> __(&quot;&lt;   Marcin Kowalczyk * qrczak@knm.org.pl http://qrczak.home.ml.org/
 \__/       GCS/M d- s+:-- a21 C+++&gt;+++$ UL++&gt;++++$ P+++ L++&gt;++++$ E-&gt;++
  ^^                W++ N+++ o? K? w(---) O? M- V? PS-- PE++ Y? PGP-&gt;+ t
QRCZAK                  5? X- R tv-- b+&gt;++ DI D- G+ e&gt;++++ h! r--%&gt;++ y-</pre>
