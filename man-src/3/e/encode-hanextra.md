---
title: "Encode::HanExtra(3)"
name: "encode-hanextra"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-hanextra/"
description: "Encode::HanExtra – Extra sets of Chinese encodings"
---

<p>Encode::HanExtra – Extra sets of Chinese encodings</p> <h2>VERSION</h2>
<p>This document describes version 0.23 of Encode::HanExtra, released November 10, 2007.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Encode;
    # Traditional Chinese
    $euc_tw = encode("euc-tw", $utf8);   # loads Encode::HanExtra implicitly
    $utf8   = decode("euc-tw", $euc_tw); # ditto
    # Simplified Chinese
    $gb18030 = encode("gb18030", $utf8);    # loads Encode::HanExtra implicitly
    $utf8    = decode("gb18030", $gb18030); # ditto</code></pre><h2>DESCRIPTION</h2>
<p>Perl 5.7.3 and later ships with an adequate set of Chinese encodings, including the commonly used &quot;CP950&quot;, &quot;CP936&quot; (also known as &quot;GBK&quot;), &quot;Big5&quot; (alias for &quot;Big5-Eten&quot;), &quot;Big5-HKSCS&quot;, &quot;EUC-CN&quot;, &quot;HZ&quot;, and &quot;ISO-IR-165&quot;.</p>
<p>However, the numbers of Chinese encodings are staggering, and a complete coverage will easily increase the size of perl distribution by several megabytes; hence, this CPAN module tries to provide the rest of them.</p>
<p>If you are using Perl 5.8 or later, Encode::CN and Encode::TW will automatically load the extra encodings for you, so there's no need to explicitly write &quot;use Encode::HanExtra&quot; if you are using one of them already.</p> <h2>ENCODINGS</h2>
<p>This version includes the following encoding tables:</p>

<pre>  Canonical   Alias                             Description
  -----------------------------------------------------------------------------
  big5-1984   /\b(tca-)?big5-?(19)?84$/i        TCA's original Big5-1984
  big5-2003   /\b(cmex-)?big5-?(20)?03$/i       Big5-2003 (national standard)
  big5ext     /\b(cmex-)?big5-?e(xt)?$/i        CMEX's Big5e Extension
  big5plus    /\b(cmex-)?big5-?p(lus)?$/i       CMEX's Big5+ Extension
              /\b(cmex-)?big5\+$/i
  cccii       /\b(ccag-)?cccii$/i               Chinese Character Code for
                                                Information Interchange
  cns11643-1  /\bCNS[-_ ]?11643[-_]1$/i         Taiwan's CNS map, plane 1
  cns11643-2  /\bCNS[-_ ]?11643[-_]2$/i         Taiwan's CNS map, plane 2
  cns11643-3  /\bCNS[-_ ]?11643[-_]3$/i         Taiwan's CNS map, plane 3
  cns11643-4  /\bCNS[-_ ]?11643[-_]4$/i         Taiwan's CNS map, plane 4
  cns11643-5  /\bCNS[-_ ]?11643[-_]5$/i         Taiwan's CNS map, plane 5
  cns11643-6  /\bCNS[-_ ]?11643[-_]6$/i         Taiwan's CNS map, plane 6
  cns11643-7  /\bCNS[-_ ]?11643[-_]7$/i         Taiwan's CNS map, plane 7
  cns11643-f  /\bCNS[-_ ]?11643[-_]f$/i         Taiwan's CNS map, plane F
  euc-tw      /\beuc.*tw$/i                     EUC (Extended Unix Character)
              /\btw.*euc$/i
  gb18030     /\bGB[-_ ]?18030$/i               GBK with Traditional Characters
  unisys      /\bunisys$/i                      Unisys Traditional Chinese
  unisys-sosi1                                  Unisys SOSI1 transport encoding
  unisys-sosi2                                  Unisys SOSI2 transport encoding
</pre>
<p>Detailed descriptions are as follows:</p>
<dl> 
<dt>BIG5-1984</dt> 
<dd>This is the original Big5 encoding made by TCA Taiwan.</dd> 
<dt>BIG5-2003</dt> 
<dd>This revised encoding is now national standard, as an appendix of CNS11643.</dd> 
<dt>BIG5PLUS</dt> 
<dd>This encoding, while not heavily used, is an attempt to bring all Taiwan's conflicting internal-use encodings together, and fit it as an extension to the widely-deployed Big5 range, by CMEX Taiwan.</dd> 
<dt>BIG5EXT</dt> 
<dd>The CMEX's second (and less ambitious) try at unifying the most commonly used characters not covered by Big5, while not polluting out of the 94x94 arragement like BIG5PLUS did.</dd> 
<dt>CCCII</dt> 
<dd>The earliest (and most sophisticated) Traditional Chinese encoding, with a three-byte raw character map, made in 1980 by the Chinese Character Analysis Group (CCAG), used mostly in library systems.</dd> 
<dt>EUC-TW</dt> 
<dd>The EUC transport version of &quot;CNS11643&quot; (planes 1-7), the comprehensive character set used by the Taiwan government.</dd> 
<dt>CNS11643-*</dt> 
<dd>The raw character map extracted from the Unihan database, including the plane F which wasn't included in &quot;EUC-TW&quot;.</dd> 
<dt>GB18030</dt> 
<dd>An extension to GBK, this encoding lists most Han characters (both simplified and traditional), as well as some other encodings used by other peoples in China.</dd> 
<dt>UNISYS</dt> 
<dd>Unisys System's internal Chinese mapping.</dd>
</dl> <h2>NOTES</h2>
<p>If you are looking for ways to transliterate between Simplified and Traditional Chinese, please take a look at Encode::HanConvert. Note that the direct mapping via Unicode is lossy, and usually doesn't work at all.</p>
<p>Please send me suggestions if you want to see more encoding added, such as &quot;BIG5-GCCS&quot; (superseded by &quot;BIG5-HKSCS&quot;). Other suggestions are welcome, too.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::HanConvert</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some of the maps here are generated from GNU libiconv's test files, with kind permission from Bruno Haible.</p>
<p>Map for &quot;BIG5PLUS&quot; is generated from the <i>BIG52UCS.TXT</i> file, courtesy of CMEX Taiwan (Chinese Microcomputer Extended Foundation, &lt;http://www.cmex.org.tw/&gt;).</p>
<p>Map for &quot;BIG5-1984&quot; is supplied by imacat.</p>
<p>Map for &quot;CCCII&quot; is supplied by the Koha Taiwan project.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;audreyt@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2007 by Audrey Tang &lt;audreyt@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
