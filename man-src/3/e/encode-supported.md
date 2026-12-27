---
title: "Encode::Supported(3)"
name: "encode-supported"
section: "3"
letter: "e"
url: "/docs/linux/man/3-encode-supported/"
description: "Encode::Supported – Encodings supported by Encode"
---

<p>Encode::Supported -- Encodings supported by Encode</p> <h2>DESCRIPTION</h2> <h3>Encoding Names</h3>
<p>Encoding names are case insensitive. White space in names is ignored. In addition, an encoding may have aliases. Each encoding has one &quot;canonical&quot; name. The &quot;canonical&quot; name is chosen from the names of the encoding by picking the first in the following sequence (with a few exceptions).</p>
<ul> <li>The name used by the Perl community. That includes 'utf8' and 'ascii'. Unlike aliases, canonical names directly reach the method so such frequently used words like 'utf8' don't need to do alias lookups.</li> <li>The MIME name as defined in IETF RFCs. This includes all &quot;iso-&quot;s.</li> <li>The name in the IANA registry.</li> <li>The name used by the organization that defined it.</li>
</ul>
<p>In case <i>de jure</i> canonical names differ from that of the Encode module, they are always aliased if it ever be implemented. So you can safely tell if a given encoding is implemented or not just by passing the canonical name.</p>
<p>Because of all the alias issues, and because in the general case encodings have state, &quot;Encode&quot; uses an encoding object internally once an operation is in progress.</p> <h2>Supported Encodings</h2>
<p>As of Perl 5.8.0, at least the following encodings are recognized. Note that unless otherwise specified, they are all case insensitive (via alias) and all occurrence of spaces are replaced with '-'. In other words, &quot;ISO 8859 1&quot; and &quot;iso-8859-1&quot; are identical.</p>
<p>Encodings are categorized and implemented in several different modules but you don't have to &quot;use Encode::XX&quot; to make them available for most cases. Encode.pm will automatically load those modules on demand.</p> <h3>Built-in Encodings</h3>
<p>The following encodings are always available.</p>

<pre>  Canonical     Aliases                      Comments &amp; References
  ----------------------------------------------------------------
  ascii         US-ascii ISO-646-US                         [ECMA]
  ascii-ctrl                                      Special Encoding
  iso-8859-1    latin1                                       [ISO]
  null                                            Special Encoding
  utf8          UTF-8                                    [RFC2279]
  ----------------------------------------------------------------
</pre>
<p><i>null</i> and <i>ascii-ctrl</i> are special. &quot;null&quot; fails for all character so when you set fallback mode to PERLQQ, HTMLCREF or XMLCREF, ALL CHARACTERS will fall back to character references. Ditto for &quot;ascii-ctrl&quot; except for control characters. For fallback modes, see Encode.</p> <h3>Encode::Unicode -- other Unicode encodings</h3>
<p>Unicode coding schemes other than native utf8 are supported by Encode::Unicode, which will be autoloaded on demand.</p>

<pre>  ----------------------------------------------------------------
  UCS-2BE       UCS-2, iso-10646-1                      [IANA, UC]
  UCS-2LE                                                     [UC]
  UTF-16                                                      [UC]
  UTF-16BE                                                    [UC]
  UTF-16LE                                                    [UC]
  UTF-32                                                      [UC]
  UTF-32BE      UCS-4                                         [UC]
  UTF-32LE                                                    [UC]
  UTF-7                                                  [RFC2152]
  ----------------------------------------------------------------
</pre>
<p>To find how (UCS-2|UTF-(16|32))(LE|BE)? differ from one another, see Encode::Unicode.</p>
<p>UTF-7 is a special encoding which &quot;re-encodes&quot; UTF-16BE into a 7-bit encoding. It is implemented separately by Encode::Unicode::UTF7.</p> <h3>Encode::Byte -- Extended ASCII</h3>
<p>Encode::Byte implements most single-byte encodings except for Symbols and EBCDIC. The following encodings are based on single-byte encodings implemented as extended ASCII. Most of them map \x80-\xff (upper half) to non-ASCII characters.</p>
<dl> 
<dt>ISO-8859 and corresponding vendor mappings</dt> 
<dd>Since there are so many, they are presented in table format with languages and corresponding encoding names by vendors. Note that the table is sorted in order of ISO-8859 and the corresponding vendor mappings are slightly different from that of ISO. See &lt;http://czyborra.com/charsets/iso8859.html&gt; for details.  <pre>  Lang/Regions  ISO/Other Std.  DOS     Windows Macintosh  Others
  ----------------------------------------------------------------
  N. America    (ASCII)         cp437        AdobeStandardEncoding
                                cp863 (DOSCanadaF)
  W. Europe     iso-8859-1      cp850   cp1252  MacRoman  nextstep
                                                         hp-roman8
                                cp860 (DOSPortuguese)
  Cntrl. Europe iso-8859-2      cp852   cp1250  MacCentralEurRoman
                                                MacCroatian
                                                MacRomanian
                                                MacRumanian
  Latin3[1]     iso-8859-3      
  Latin4[2]     iso-8859-4              
  Cyrillics     iso-8859-5      cp855   cp1251  MacCyrillic
    (See also next section)     cp866           MacUkrainian
  Arabic        iso-8859-6      cp864   cp1256  MacArabic
                                cp1006          MacFarsi
  Greek         iso-8859-7      cp737   cp1253  MacGreek
                                cp869 (DOSGreek2)
  Hebrew        iso-8859-8      cp862   cp1255  MacHebrew
  Turkish       iso-8859-9      cp857   cp1254  MacTurkish
  Nordics       iso-8859-10     cp865
                                cp861           MacIcelandic
                                                MacSami
  Thai          iso-8859-11[3]  cp874           MacThai
  (iso-8859-12 is nonexistent. Reserved for Indics?)
  Baltics       iso-8859-13     cp775           cp1257
  Celtics       iso-8859-14
  Latin9 [4]    iso-8859-15
  Latin10       iso-8859-16
  Vietnamese    viscii                  cp1258  MacVietnamese
  ----------------------------------------------------------------
  [1] Esperanto, Maltese, and Turkish. Turkish is now on 8859-9.
  [2] Baltics.  Now on 8859-10, except for Latvian.
  [3] TIS 620 +  Non-Breaking Space (0xA0 / U+00A0)
  [4] Nicknamed Latin0; the Euro sign as well as French and Finnish
      letters that are missing from 8859-1 were added.
    </pre> <p>All cp* are also available as ibm-*, ms-*, and windows-* . See also &lt;http://czyborra.com/charsets/codepages.html&gt;.</p> <p>Macintosh encodings don't seem to be registered in such entities as IANA. &quot;Canonical&quot; names in Encode are based upon Apple's Tech Note 1150. See &lt;http://developer.apple.com/technotes/tn/tn1150.html&gt; for details.</p> </dd> 
<dt>KOI8 - De Facto Standard for the Cyrillic world</dt> 
<dd>Though ISO-8859 does have ISO-8859-5, the KOI8 series is far more popular in the Net. Encode comes with the following KOI charsets. For gory details, see &lt;http://czyborra.com/charsets/cyrillic.html&gt;  <pre>  ----------------------------------------------------------------
  koi8-f                                        
  koi8-r cp878                                           [RFC1489]
  koi8-u                                                 [RFC2319]
  ----------------------------------------------------------------
    </pre> </dd>
</dl> <h3>gsm0338 - Hentai Latin 1</h3>
<p>GSM0338 is for GSM handsets. Though it shares alphanumerals with ASCII, control character ranges and other parts are mapped very differently, mainly to store Greek characters. There are also escape sequences (starting with 0x1B) to cover e.g. the Euro sign.</p>
<p>This was once handled by Encode::Bytes but because of all those unusual specifications, Encode 2.20 has relocated the support to Encode::GSM0338. See Encode::GSM0338 for details.</p>
<dl> 
<dt>gsm0338 support before 2.19</dt> 
<dd>Some special cases like a trailing 0x00 byte or a lone 0x1B byte are not well-defined and <b>decode()</b> will return an empty string for them. One possible workaround is  <pre>   $gsm =~ s/\x00\z/\x00\x00/;
   $uni = decode(&quot;gsm0338&quot;, $gsm);
   $uni .= &quot;\xA0&quot; if $gsm =~ /\x1B\z/;
    </pre> <p>Note that the Encode implementation of GSM0338 does not implement the reuse of Latin capital letters as Greek capital letters (for example, the 0x5A is U+005A (LATIN CAPITAL LETTER Z), not U+0396 (GREEK CAPITAL LETTER ZETA).</p> <p>The GSM0338 is also covered in Encode::Byte even though it is not an &quot;extended ASCII&quot; encoding.</p> </dd>
</dl> <h3>CJK: Chinese, Japanese, Korean (Multibyte)</h3>
<p>Note that Vietnamese is listed above. Also read &quot;Encoding vs Charset&quot; below. Also note that these are implemented in distinct modules by countries, due to the size concerns (simplified Chinese is mapped to 'CN', continental China, while traditional Chinese is mapped to 'TW', Taiwan). Please refer to their respective documentation pages.</p>
<dl> 
<dt>Encode::CN -- Continental China</dt> 
<dd> <pre>  Standard      DOS/Win Macintosh                Comment/Reference
  ----------------------------------------------------------------
  euc-cn [1]            MacChineseSimp
  (gbk)         cp936 [2]
  gb12345-raw                      { GB12345 without CES }
  gb2312-raw                       { GB2312  without CES }
  hz
  iso-ir-165
  ----------------------------------------------------------------
  [1] GB2312 is aliased to this.  See L&lt;Microsoft-related naming mess&gt;
  [2] gbk is aliased to this.  See L&lt;Microsoft-related naming mess&gt;
    </pre> </dd> 
<dt>Encode::JP -- Japan</dt> 
<dd> <pre>  Standard      DOS/Win Macintosh                Comment/Reference
  ----------------------------------------------------------------
  euc-jp
  shiftjis      cp932   macJapanese
  7bit-jis
  iso-2022-jp                                            [RFC1468]
  iso-2022-jp-1                                          [RFC2237]
  jis0201-raw  { JIS X 0201 (roman + halfwidth kana) without CES }
  jis0208-raw  { JIS X 0208 (Kanji + fullwidth kana) without CES }
  jis0212-raw  { JIS X 0212 (Extended Kanji)         without CES }
  ----------------------------------------------------------------
    </pre> </dd> 
<dt>Encode::KR -- Korea</dt> 
<dd> <pre>  Standard      DOS/Win Macintosh                Comment/Reference
  ----------------------------------------------------------------
  euc-kr                MacKorean                        [RFC1557]
                cp949 [1]                    
  iso-2022-kr                                            [RFC1557]
  johab                                  [KS X 1001:1998, Annex 3]
  ksc5601-raw                              { KSC5601 without CES }
  ----------------------------------------------------------------
  [1] ks_c_5601-1987, (x-)?windows-949, and uhc are aliased to this.
  See below.
    </pre> </dd> 
<dt>Encode::TW -- Taiwan</dt> 
<dd> <pre>  Standard      DOS/Win Macintosh                Comment/Reference
  ----------------------------------------------------------------
  big5-eten     cp950   MacChineseTrad {big5 aliased to big5-eten}
  big5-hkscs                              
  ----------------------------------------------------------------
    </pre> </dd> 
<dt>Encode::HanExtra -- More Chinese via CPAN</dt> 
<dd>Due to the size concerns, additional Chinese encodings below are distributed separately on CPAN, under the name Encode::HanExtra.  <pre>  Standard      DOS/Win Macintosh                Comment/Reference
  ----------------------------------------------------------------
  big5ext                                   CMEX's Big5e Extension
  big5plus                                  CMEX's Big5+ Extension
  cccii         Chinese Character Code for Information Interchange
  euc-tw                             EUC (Extended Unix Character)
  gb18030                          GBK with Traditional Characters
  ----------------------------------------------------------------
    </pre> </dd> 
<dt>Encode::JIS2K -- JIS X 0213 encodings via CPAN</dt> 
<dd>Due to size concerns, additional Japanese encodings below are distributed separately on CPAN, under the name Encode::JIS2K.  <pre>  Standard      DOS/Win Macintosh                Comment/Reference
  ----------------------------------------------------------------
  euc-jisx0213
  shiftjisx0123
  iso-2022-jp-3
  jis0213-1-raw
  jis0213-2-raw
  ----------------------------------------------------------------
    </pre> </dd>
</dl> <h3>Miscellaneous encodings</h3>
<dl> 
<dt>Encode::EBCDIC</dt> 
<dd>See perlebcdic for details.  <pre>  ----------------------------------------------------------------
  cp37
  cp500  
  cp875  
  cp1026  
  cp1047  
  posix-bc
  ----------------------------------------------------------------
    </pre> </dd> 
<dt>Encode::Symbol</dt> 
<dd>For symbols and dingbats.  <pre>  ----------------------------------------------------------------
  symbol
  dingbats
  MacDingbats
  AdobeZdingbat
  AdobeSymbol
  ----------------------------------------------------------------
    </pre> </dd> 
<dt>Encode::MIME::Header</dt> 
<dd>Strictly speaking, MIME header encoding documented in RFC 2047 is more of encapsulation than encoding. However, their support in modern world is imperative so they are supported.  <pre>  ----------------------------------------------------------------
  MIME-Header                                            [RFC2047]
  MIME-B                                                 [RFC2047]
  MIME-Q                                                 [RFC2047]
  ----------------------------------------------------------------
    </pre> </dd> 
<dt>Encode::Guess</dt> 
<dd>This one is not a name of encoding but a utility that lets you pick up the most appropriate encoding for a data out of given <i>suspects</i>. See Encode::Guess for details.</dd>
</dl> <h2>Unsupported encodings</h2>
<p>The following encodings are not supported as yet; some because they are rarely used, some because of technical difficulties. They may be supported by external modules via CPAN in the future, however.</p>
<dl> 
<dt>ISO-2022-JP-2 [RFC1554]</dt> 
<dd>Not very popular yet. Needs Unicode Database or equivalent to implement <b>encode()</b> (because it includes JIS X 0208/0212, KSC5601, and GB2312 simultaneously, whose code points in Unicode overlap. So you need to lookup the database to determine to what character set a given Unicode character should belong).</dd> 
<dt>ISO-2022-CN [RFC1922]</dt> 
<dd>Not very popular. Needs CNS 11643-1 and -2 which are not available in this module. CNS 11643 is supported (via euc-tw) in Encode::HanExtra. Audrey Tang may add support for this encoding in her module in future.</dd> 
<dt>Various HP-UX encodings</dt> 
<dd>The following are unsupported due to the lack of mapping data.  <pre>  '8'  - arabic8, greek8, hebrew8, kana8, thai8, and turkish8
  '15' - japanese15, korean15, and roi15
    </pre> </dd> 
<dt>Cyrillic encoding ISO-IR-111</dt> 
<dd>Anton Tagunov doubts its usefulness.</dd> 
<dt>ISO-8859-8-1 [Hebrew]</dt> 
<dd>None of the Encode team knows Hebrew enough (ISO-8859-8, cp1255 and MacHebrew are supported because and just because there were mappings available at &lt;http://www.unicode.org/&gt;). Contributions welcome.</dd> 
<dt>ISIRI 3342, Iran System, ISIRI 2900 [Farsi]</dt> 
<dd>Ditto.</dd> 
<dt>Thai encoding TCVN</dt> 
<dd>Ditto.</dd> 
<dt>Vietnamese encodings VPS</dt> 
<dd>Though Jungshik Shin has reported that Mozilla supports this encoding, it was too late before 5.8.0 for us to add it. In the future, it may be available via a separate module. See &lt;http://lxr.mozilla.org/seamonkey/source/intl/uconv/ucvlatin/vps.uf&gt; and &lt;http://lxr.mozilla.org/seamonkey/source/intl/uconv/ucvlatin/vps.ut&gt; if you are interested in helping us.</dd> 
<dt>Various Mac encodings</dt> 
<dd>The following are unsupported due to the lack of mapping data.  <pre>  MacArmenian,  MacBengali,   MacBurmese,   MacEthiopic
  MacExtArabic, MacGeorgian,  MacKannada,   MacKhmer
  MacLaotian,   MacMalayalam, MacMongolian, MacOriya
  MacSinhalese, MacTamil,     MacTelugu,    MacTibetan
  MacVietnamese
    </pre> <p>The rest which are already available are based upon the vendor mappings at &lt;http://www.unicode.org/Public/MAPPINGS/VENDORS/APPLE/&gt; .</p> </dd> 
<dt>(Mac) Indic encodings</dt> 
<dd>The maps for the following are available at &lt;http://www.unicode.org/&gt; but remain unsupported because those encodings need an algorithmical approach, currently unsupported by <i>enc2xs</i>:  <pre>  MacDevanagari
  MacGurmukhi
  MacGujarati
    </pre> <p>For details, please see &quot;Unicode mapping issues and notes:&quot; at &lt;http://www.unicode.org/Public/MAPPINGS/VENDORS/APPLE/DEVANAGA.TXT&gt; .</p> <p>I believe this issue is prevalent not only for Mac Indics but also in other Indic encodings, but the above were the only Indic encodings maps that I could find at &lt;http://www.unicode.org/&gt; .</p> </dd>
</dl> <h2>Encoding vs. Charset -- terminology</h2>
<p>We are used to using the term (character) <i>encoding</i> and <i>character</i> <i>set</i> interchangeably. But just as confusing the terms byte and character is dangerous and the terms should be differentiated when needed, we need to differentiate <i>encoding</i> and <i>character set</i>.</p>
<p>To understand that, here is a description of how we make computers grok our characters.</p>
<ul> <li>First we start with which characters to include. We call this collection of characters <i>character repertoire</i>.</li> <li>Then we have to give each character a unique ID so your computer can tell the difference between 'a' and 'A'. This itemized character repertoire is now a <i>character set</i>.</li> <li>If your computer can grow the character set without further processing, you can go ahead and use it. This is called a <i>coded</i> <i>character set</i> (CCS) or <i>raw character encoding</i>. ASCII is used this way for most cases.</li> <li>But in many cases, especially multi-byte CJK encodings, you have to tweak a little more. Your network connection may not accept any data with the Most Significant Bit set, and your computer may not be able to tell if a given byte is a whole character or just half of it. So you have to <i>encode</i> the character set to use it. <p>A <i>character encoding scheme</i> (CES) determines how to encode a given character set, or a set of multiple character sets. 7bit ISO-2022 is an example of a CES. You switch between character sets via <i>escape</i> <i>sequences</i>.</p> </li>
</ul>
<p>Technically, or mathematically, speaking, a character set encoded in such a CES that maps character by character may form a CCS. EUC is such an example. The CES of EUC is as follows:</p>
<ul> <li>Map ASCII unchanged.</li> <li>Map such a character set that consists of 94 or 96 powered by N members by adding 0x80 to each byte.</li> <li>You can also use 0x8e and 0x8f to indicate that the following sequence of characters belongs to yet another character set. To each following byte is added the value 0x80.</li>
</ul>
<p>By carefully looking at the encoded byte sequence, you can find that the byte sequence conforms a unique number. In that sense, EUC is a CCS generated by a CES above from up to four CCS (complicated?). UTF-8 falls into this category. See &quot;UTF-8&quot; in perlUnicode to find out how UTF-8 maps Unicode to a byte sequence.</p>
<p>You may also have found out by now why 7bit ISO-2022 cannot comprise a CCS. If you look at a byte sequence \x21\x21, you can't tell if it is two !'s or IDEOGRAPHIC SPACE. EUC maps the latter to \xA1\xA1 so you have no trouble differentiating between &quot;!!&quot;. and &quot;  &quot;.</p> <h2>Encoding Classification (by Anton Tagunov and Dan Kogai)</h2>
<p>This section tries to classify the supported encodings by their applicability for information exchange over the Internet and to choose the most suitable aliases to name them in the context of such communication.</p>
<dl> 
<dt>•</dt> 
<dd>To (en|de)code encodings marked by &quot;(**)&quot;, you need &quot;Encode::HanExtra&quot;, available from CPAN.</dd>
</dl>
<p>Encoding names</p>

<pre>  US-ASCII    UTF-8    ISO-8859-*  KOI8-R
  Shift_JIS   EUC-JP   ISO-2022-JP ISO-2022-JP-1
  EUC-KR      Big5     GB2312
</pre>
<p>are registered with IANA as preferred MIME names and may be used over the Internet.</p>
<p>&quot;Shift_JIS&quot; has been officialized by JIS X 0208:1997. &quot;Microsoft-related naming mess&quot; gives details.</p>
<p>&quot;GB2312&quot; is the IANA name for &quot;EUC-CN&quot;. See &quot;Microsoft-related naming mess&quot; for details.</p>
<p>&quot;GB_2312-80&quot; <i>raw</i> encoding is available as &quot;gb2312-raw&quot; with Encode. See Encode::CN for details.</p>

<pre>  EUC-CN
  KOI8-U        [RFC2319]
</pre>
<p>have not been registered with IANA (as of March 2002) but seem to be supported by major web browsers. The IANA name for &quot;EUC-CN&quot; is &quot;GB2312&quot;.</p>

<pre>  KS_C_5601-1987
</pre>
<p>is heavily misused. See &quot;Microsoft-related naming mess&quot; for details.</p>
<p>&quot;KS_C_5601-1987&quot; <i>raw</i> encoding is available as &quot;kcs5601-raw&quot; with Encode. See Encode::KR for details.</p>

<pre>  UTF-16 UTF-16BE UTF-16LE
</pre>
<p>are IANA-registered &quot;charset&quot;s. See [RFC 2781] for details. Jungshik Shin reports that UTF-16 with a BOM is well accepted by MS IE 5/6 and NS 4/6. Beware however that</p>
<ul> <li>&quot;UTF-16&quot; support in any software you're going to be using/interoperating with has probably been less tested then &quot;UTF-8&quot; support</li> <li>&quot;UTF-8&quot; coded data seamlessly passes traditional command piping (&quot;cat&quot;, &quot;more&quot;, etc.) while &quot;UTF-16&quot; coded data is likely to cause confusion (with its zero bytes, for example)</li> <li>it is beyond the power of words to describe the way HTML browsers encode non-&quot;ASCII&quot; form data. To get a general impression, visit &lt;http://www.alanflavell.org.uk/charset/form-i18n.html&gt;. While encoding of form data has stabilized for &quot;UTF-8&quot; encoded pages (at least IE 5/6, NS 6, and Opera 6 behave consistently), be sure to expect fun (and cross-browser discrepancies) with &quot;UTF-16&quot; encoded pages!</li>
</ul>
<p>The rule of thumb is to use &quot;UTF-8&quot; unless you know what you're doing and unless you really benefit from using &quot;UTF-16&quot;.</p>

<pre>  ISO-IR-165    [RFC1345]
  VISCII
  GB 12345
  GB 18030 (**)  (see links below)
  EUC-TW   (**)
</pre>
<p>are totally valid encodings but not registered at IANA. The names under which they are listed here are probably the most widely-known names for these encodings and are recommended names.</p>

<pre>  BIG5PLUS (**)
</pre>
<p>is a proprietary name.</p> <h3>Microsoft-related naming mess</h3>
<p>Microsoft products misuse the following names:</p>
<dl> 
<dt>KS_C_5601-1987</dt> 
<dd>Microsoft extension to &quot;EUC-KR&quot;. <p>Proper names: &quot;CP949&quot;, &quot;UHC&quot;, &quot;x-windows-949&quot; (as used by Mozilla).</p> <p>See &lt;http://lists.w3.org/Archives/Public/ietf-charsets/2001AprJun/0033.html&gt; for details.</p> <p>Encode aliases &quot;KS_C_5601-1987&quot; to &quot;cp949&quot; to reflect this common misusage. <i>Raw</i> &quot;KS_C_5601-1987&quot; encoding is available as &quot;kcs5601-raw&quot;.</p> <p>See Encode::KR for details.</p> </dd> 
<dt>GB2312</dt> 
<dd>Microsoft extension to &quot;EUC-CN&quot;. <p>Proper names: &quot;CP936&quot;, &quot;GBK&quot;.</p> <p>&quot;GB2312&quot; has been registered in the &quot;EUC-CN&quot; meaning at IANA. This has partially repaired the situation: Microsoft's &quot;GB2312&quot; has become a superset of the official &quot;GB2312&quot;.</p> <p>Encode aliases &quot;GB2312&quot; to &quot;euc-cn&quot; in full agreement with IANA registration. &quot;cp936&quot; is supported separately. <i>Raw</i> &quot;GB_2312-80&quot; encoding is available as &quot;gb2312-raw&quot;.</p> <p>See Encode::CN for details.</p> </dd> 
<dt>Big5</dt> 
<dd>Microsoft extension to &quot;Big5&quot;. <p>Proper name: &quot;CP950&quot;.</p> <p>Encode separately supports &quot;Big5&quot; and &quot;cp950&quot;.</p> </dd> 
<dt>Shift_JIS</dt> 
<dd>Microsoft's understanding of &quot;Shift_JIS&quot;. <p>JIS has not endorsed the full Microsoft standard however. The official &quot;Shift_JIS&quot; includes only JIS X 0201 and JIS X 0208 character sets, while Microsoft has always used &quot;Shift_JIS&quot; to encode a wider character repertoire. See &quot;IANA&quot; registration for &quot;Windows-31J&quot;.</p> <p>As a historical predecessor, Microsoft's variant probably has more rights for the name, though it may be objected that Microsoft shouldn't have used JIS as part of the name in the first place.</p> <p>Unambiguous name: &quot;CP932&quot;. &quot;IANA&quot; name (also used by Mozilla, and provided as an alias by Encode): &quot;Windows-31J&quot;.</p> <p>Encode separately supports &quot;Shift_JIS&quot; and &quot;cp932&quot;.</p> </dd>
</dl> <h2>Glossary</h2>
<dl> 
<dt>character repertoire</dt> 
<dd>A collection of unique characters. A <i>character</i> set in the strictest sense. At this stage, characters are not numbered.</dd> 
<dt>coded character set (CCS)</dt> 
<dd>A character set that is mapped in a way computers can use directly. Many character encodings, including EUC, fall in this category.</dd> 
<dt>character encoding scheme (CES)</dt> 
<dd>An algorithm to map a character set to a byte sequence. You don't have to be able to tell which character set a given byte sequence belongs. 7-bit ISO-2022 is a CES but it cannot be a CCS. EUC is an example of being both a CCS and CES.</dd> 
<dt>charset (in MIME context)</dt> 
<dd>has long been used in the meaning of &quot;encoding&quot;, CES. <p>While the word combination &quot;character set&quot; has lost this meaning in MIME context since [RFC 2130], the &quot;charset&quot; abbreviation has retained it. This is how [RFC 2277] and [RFC 2278] bless &quot;charset&quot;:</p>  <pre> This document uses the term &quot;charset&quot; to mean a set of rules for
 mapping from a sequence of octets to a sequence of characters, such
 as the combination of a coded character set and a character encoding
 scheme; this is also what is used as an identifier in MIME &quot;charset=&quot;
 parameters, and registered in the IANA charset registry ...  (Note
 that this is NOT a term used by other standards bodies, such as ISO).
 [RFC 2277]
    </pre> </dd> 
<dt>EUC</dt> 
<dd>Extended Unix Character. See ISO-2022.</dd> 
<dt>ISO-2022</dt> 
<dd>A CES that was carefully designed to coexist with ASCII. There are a 7 bit version and an 8 bit version. <p>The 7 bit version switches character set via escape sequence so it cannot form a CCS. Since this is more difficult to handle in programs than the 8 bit version, the 7 bit version is not very popular except for iso-2022-jp, the <i>de facto</i> standard CES for e-mails.</p> <p>The 8 bit version can form a CCS. EUC and ISO-8859 are two examples thereof. Pre-5.6 perl could use them as string literals.</p> </dd> 
<dt>UCS</dt> 
<dd>Short for <i>Universal Character Set</i>. When you say just UCS, it means <i>Unicode</i>.</dd> 
<dt>UCS-2</dt> 
<dd>ISO/IEC 10646 encoding form: Universal Character Set coded in two octets.</dd> 
<dt>Unicode</dt> 
<dd>A character set that aims to include all character repertoires of the world. Many character sets in various national as well as industrial standards have become, in a way, just subsets of Unicode.</dd> 
<dt>UTF</dt> 
<dd>Short for <i>Unicode Transformation Format</i>. Determines how to map a Unicode character into a byte sequence.</dd> 
<dt>UTF-16</dt> 
<dd>A UTF in 16-bit encoding. Can either be in big endian or little endian. The big endian version is called UTF-16BE (equal to UCS-2 + surrogate support) and the little endian version is called UTF-16LE.</dd>
</dl> <h2>See Also</h2>
<p>Encode, Encode::Byte, Encode::CN, Encode::JP, Encode::KR, Encode::TW, Encode::EBCDIC, Encode::Symbol Encode::MIME::Header, Encode::Guess</p> <h2>References</h2>
<dl> 
<dt>ECMA</dt> 
<dd>European Computer Manufacturers Association &lt;http://www.ecma.ch&gt;</dd>
</dl> <dl> 
<dt>ECMA-035 (eq &quot;ISO-2022&quot;)</dt> 
<dd>&lt;http://www.ecma.ch/ecma1/STAND/ECMA-035.HTM&gt; <p>The specification of ISO-2022 is available from the link above.</p> </dd>
</dl> 
<dl> 
<dt>IANA</dt> 
<dd>Internet Assigned Numbers Authority &lt;http://www.iana.org/&gt;</dd>
</dl> <dl> 
<dt>Assigned Charset Names by IANA</dt> 
<dd>&lt;http://www.iana.org/assignments/character-sets&gt; <p>Most of the &quot;canonical names&quot; in Encode derive from this list so you can directly apply the string you have extracted from MIME header of mails and web pages.</p> </dd>
</dl> 
<dl> 
<dt>ISO</dt> 
<dd>International Organization for Standardization &lt;http://www.iso.ch/&gt;</dd> 
<dt>RFC</dt> 
<dd>Request For Comments -- need I say more? &lt;http://www.rfc-editor.org/&gt;, &lt;http://www.ietf.org/rfc.html&gt;, &lt;http://www.faqs.org/rfcs/&gt;</dd> 
<dt>UC</dt> 
<dd>Unicode Consortium &lt;http://www.unicode.org/&gt;</dd>
</dl> <dl> 
<dt>Unicode Glossary</dt> 
<dd>&lt;http://www.unicode.org/glossary/&gt; <p>The glossary of this document is based upon this site.</p> </dd>
</dl>  <h3>Other Notable Sites</h3>
<dl> 
<dt>czyborra.com</dt> 
<dd>&lt;http://czyborra.com/&gt; <p>Contains a lot of useful information, especially gory details of ISO vs. vendor mappings.</p> </dd> 
<dt>CJK.inf</dt> 
<dd>&lt;http://examples.oreilly.com/cjkvinfo/doc/cjk.inf&gt; <p>Somewhat obsolete (last update in 1996), but still useful. Also try</p> <p>&lt;ftp://ftp.oreilly.com/pub/examples/nutshell/cjkv/pdf/GB18030_Summary.pdf&gt;</p> <p>You will find brief info on &quot;EUC-CN&quot;, &quot;GBK&quot; and mostly on &quot;GB 18030&quot;.</p> </dd> 
<dt>Jungshik Shin's Hangul FAQ</dt> 
<dd>&lt;http://jshin.net/faq&gt; <p>And especially its subject 8.</p> <p>&lt;http://jshin.net/faq/qa8.html&gt;</p> <p>A comprehensive overview of the Korean (&quot;KS *&quot;) standards.</p> </dd> 
<dt>debian.org: &quot;Introduction to i18n&quot;</dt> 
<dd>A brief description for most of the mentioned CJK encodings is contained in &lt;http://www.debian.org/doc/manuals/intro-i18n/ch-codes.en.html&gt;</dd>
</dl> <h3>Offline sources</h3>
<dl> 
<dt>&quot;CJKV Information Processing&quot; by Ken Lunde</dt> 
<dd>CJKV Information Processing 1999 O'Reilly &amp; Associates, ISBN : 1-56592-224-7 <p>The modern successor of &quot;CJK.inf&quot;.</p> <p>Features a comprehensive coverage of CJKV character sets and encodings along with many other issues faced by anyone trying to better support CJKV languages/scripts in all the areas of information processing.</p> <p>To purchase this book, visit &lt;http://oreilly.com/catalog/9780596514471/&gt; or your favourite bookstore.</p> </dd>
</dl>
