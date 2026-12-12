---
title: "pcre2syntax(3)"
name: "pcre2syntax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcre2syntax/"
description: "PCRE2 – Perl-compatible regular expressions (revised API)"
---
<p>PCRE2 &#8211; Perl-compatible regular expressions (revised API) </p>
<h2>PCRE2 REGULAR EXPRESSION SYNTAX SUMMARY</h2>
<p>The full syntax and semantics of the regular expressions that are supported by PCRE2 are described in the <code>pcre2pattern</code> documentation. This document contains a quick-reference summary of the syntax.  </p>
<h2>QUOTING</h2>
<p> <br/>
&nbsp;&nbsp;\x&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;where x is non-alphanumeric is a literal x <br/>
&nbsp;&nbsp;\Q...\E&nbsp;&nbsp;&nbsp;&nbsp;treat enclosed characters as literal  </p>
<h2>ESCAPED CHARACTERS</h2>
<p>This table applies to ASCII and Unicode environments. An unrecognized escape sequence causes an error. </p>
<p> <br/>
&nbsp;&nbsp;\a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alarm, that is, the BEL character&nbsp;(hex 07) <br/>
&nbsp;&nbsp;\cx&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;control-x&quot;, where x is any ASCII printing character <br/>
&nbsp;&nbsp;\e&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;escape&nbsp;(hex 1B) <br/>
&nbsp;&nbsp;\f&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;form feed&nbsp;(hex 0C) <br/>
&nbsp;&nbsp;\n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;newline&nbsp;(hex 0A) <br/>
&nbsp;&nbsp;\r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;carriage return&nbsp;(hex 0D) <br/>
&nbsp;&nbsp;\t&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tab&nbsp;(hex 09) <br/>
&nbsp;&nbsp;\0dd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with octal code 0dd <br/>
&nbsp;&nbsp;\ddd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with octal code ddd, or backreference <br/>
&nbsp;&nbsp;\o{ddd..}&nbsp;&nbsp;character with octal code ddd.. <br/>
&nbsp;&nbsp;\N{U+hh..}&nbsp;character with Unicode code point hh..&nbsp;(Unicode mode only) <br/>
&nbsp;&nbsp;\xhh&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with hex code hh <br/>
&nbsp;&nbsp;\x{hh..}&nbsp;&nbsp;&nbsp;character with hex code hh.. </p>
<p>If PCRE2_ALT_BSUX or PCRE2_EXTRA_ALT_BSUX is set (&quot;ALT_BSUX mode&quot;), the following are also recognized: </p>
<p> <br/>
&nbsp;&nbsp;\U&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the character&nbsp;&quot;U&quot; <br/>
&nbsp;&nbsp;\uhhhh&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with hex code hhhh <br/>
&nbsp;&nbsp;\u{hh..}&nbsp;&nbsp;&nbsp;character with hex code hh.. but only for EXTRA_ALT_BSUX </p>
<p>When \x is not followed by {, from zero to two hexadecimal digits are read, but in ALT_BSUX mode \x must be followed by two hexadecimal digits to be recognized as a hexadecimal escape; otherwise it matches a literal &quot;x&quot;. Likewise, if \u (in ALT_BSUX mode) is not followed by four hexadecimal digits or (in EXTRA_ALT_BSUX mode) a sequence of hex digits in curly brackets, it matches a literal &quot;u&quot;. </p>
<p>Note that \0dd is always an octal code. The treatment of backslash followed by a non-zero digit is complicated; for details see the section &quot;Non-printing characters&quot; in the <code>pcre2pattern</code> documentation, where details of escape processing in EBCDIC environments are also given. \N{U+hh..} is synonymous with \x{hh..} in PCRE2 but is not supported in EBCDIC environments. Note that \N not followed by an opening curly bracket has a different meaning (see below).  </p>
<h2>CHARACTER TYPES</h2>
<p> <br/>
&nbsp;&nbsp;.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;any character except newline; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;in dotall mode, any character whatsoever <br/>
&nbsp;&nbsp;\C&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;one code unit, even in UTF mode&nbsp;(best avoided) <br/>
&nbsp;&nbsp;\d&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a decimal digit <br/>
&nbsp;&nbsp;\D&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character that is not a decimal digit <br/>
&nbsp;&nbsp;\h&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a horizontal white space character <br/>
&nbsp;&nbsp;\H&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character that is not a horizontal white space character <br/>
&nbsp;&nbsp;\N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character that is not a newline <br/>
&nbsp;&nbsp;\p{<i>xx</i>}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character with the&nbsp;<i>xx</i>&nbsp;property <br/>
&nbsp;&nbsp;\P{<i>xx</i>}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character without the&nbsp;<i>xx</i>&nbsp;property <br/>
&nbsp;&nbsp;\R&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a newline sequence <br/>
&nbsp;&nbsp;\s&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a white space character <br/>
&nbsp;&nbsp;\S&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character that is not a white space character <br/>
&nbsp;&nbsp;\v&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a vertical white space character <br/>
&nbsp;&nbsp;\V&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a character that is not a vertical white space character <br/>
&nbsp;&nbsp;\w&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a&nbsp;&quot;word&quot;&nbsp;character <br/>
&nbsp;&nbsp;\W&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a&nbsp;&quot;non-word&quot;&nbsp;character <br/>
&nbsp;&nbsp;\X&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;a Unicode extended grapheme cluster </p>
<p>\C is dangerous because it may leave the current matching point in the middle of a UTF-8 or UTF-16 character. The application can lock out the use of \C by setting the PCRE2_NEVER_BACKSLASH_C option. It is also possible to build PCRE2 with the use of \C permanently disabled. </p>
<p>By default, \d, \s, and \w match only ASCII characters, even in UTF-8 mode or in the 16-bit and 32-bit libraries. However, if locale-specific matching is happening, \s and \w may also match characters with code points in the range 128-255. If the PCRE2_UCP option is set, the behaviour of these escape sequences is changed to use Unicode properties and they match many more characters.  </p>
<h2>GENERAL CATEGORY PROPERTIES FOR \p and \P</h2>
<p> <br/>
&nbsp;&nbsp;C&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Other <br/>
&nbsp;&nbsp;Cc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Control <br/>
&nbsp;&nbsp;Cf&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Format <br/>
&nbsp;&nbsp;Cn&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Unassigned <br/>
&nbsp;&nbsp;Co&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Private use <br/>
&nbsp;&nbsp;Cs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Surrogate </p>
<p> <br/>
&nbsp;&nbsp;L&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Letter <br/>
&nbsp;&nbsp;Ll&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Lower case letter <br/>
&nbsp;&nbsp;Lm&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Modifier letter <br/>
&nbsp;&nbsp;Lo&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Other letter <br/>
&nbsp;&nbsp;Lt&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Title case letter <br/>
&nbsp;&nbsp;Lu&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Upper case letter <br/>
&nbsp;&nbsp;L&amp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Ll, Lu, or Lt </p>
<p> <br/>
&nbsp;&nbsp;M&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Mark <br/>
&nbsp;&nbsp;Mc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Spacing mark <br/>
&nbsp;&nbsp;Me&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Enclosing mark <br/>
&nbsp;&nbsp;Mn&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Non-spacing mark </p>
<p> <br/>
&nbsp;&nbsp;N&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Number <br/>
&nbsp;&nbsp;Nd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Decimal number <br/>
&nbsp;&nbsp;Nl&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Letter number <br/>
&nbsp;&nbsp;No&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Other number </p>
<p> <br/>
&nbsp;&nbsp;P&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Punctuation <br/>
&nbsp;&nbsp;Pc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Connector punctuation <br/>
&nbsp;&nbsp;Pd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dash punctuation <br/>
&nbsp;&nbsp;Pe&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Close punctuation <br/>
&nbsp;&nbsp;Pf&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Final punctuation <br/>
&nbsp;&nbsp;Pi&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Initial punctuation <br/>
&nbsp;&nbsp;Po&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Other punctuation <br/>
&nbsp;&nbsp;Ps&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Open punctuation </p>
<p> <br/>
&nbsp;&nbsp;S&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Symbol <br/>
&nbsp;&nbsp;Sc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Currency symbol <br/>
&nbsp;&nbsp;Sk&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Modifier symbol <br/>
&nbsp;&nbsp;Sm&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Mathematical symbol <br/>
&nbsp;&nbsp;So&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Other symbol </p>
<p> <br/>
&nbsp;&nbsp;Z&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Separator <br/>
&nbsp;&nbsp;Zl&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Line separator <br/>
&nbsp;&nbsp;Zp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Paragraph separator <br/>
&nbsp;&nbsp;Zs&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Space separator  </p>
<h2>PCRE2 SPECIAL CATEGORY PROPERTIES FOR \p and \P</h2>
<p> <br/>
&nbsp;&nbsp;Xan&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Alphanumeric: union of properties L and N <br/>
&nbsp;&nbsp;Xps&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;POSIX space: property Z or tab, NL, VT, FF, CR <br/>
&nbsp;&nbsp;Xsp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perl space: property Z or tab, NL, VT, FF, CR <br/>
&nbsp;&nbsp;Xuc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Univerally-named character: one that can be <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;represented by a Universal Character Name <br/>
&nbsp;&nbsp;Xwd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perl word: property Xan or underscore </p>
<p>Perl and POSIX space are now the same. Perl added VT to its space character set at release 5.18.  </p>
<h2>SCRIPT NAMES FOR \p AND \P</h2>
<p>Adlam, Ahom, Anatolian_Hieroglyphs, Arabic, Armenian, Avestan, Balinese, Bamum, Bassa_Vah, Batak, Bengali, Bhaiksuki, Bopomofo, Brahmi, Braille, Buginese, Buhid, Canadian_Aboriginal, Carian, Caucasian_Albanian, Chakma, Cham, Cherokee, Common, Coptic, Cuneiform, Cypriot, Cyrillic, Deseret, Devanagari, Dogra, Duployan, Egyptian_Hieroglyphs, Elbasan, Elymaic, Ethiopic, Georgian, Glagolitic, Gothic, Grantha, Greek, Gujarati, Gunjala_Gondi, Gurmukhi, Han, Hangul, Hanifi_Rohingya, Hanunoo, Hatran, Hebrew, Hiragana, Imperial_Aramaic, Inherited, Inscriptional_Pahlavi, Inscriptional_Parthian, Javanese, Kaithi, Kannada, Katakana, Kayah_Li, Kharoshthi, Khmer, Khojki, Khudawadi, Lao, Latin, Lepcha, Limbu, Linear_A, Linear_B, Lisu, Lycian, Lydian, Mahajani, Makasar, Malayalam, Mandaic, Manichaean, Marchen, Masaram_Gondi, Medefaidrin, Meetei_Mayek, Mende_Kikakui, Meroitic_Cursive, Meroitic_Hieroglyphs, Miao, Modi, Mongolian, Mro, Multani, Myanmar, Nabataean, Nandinagari, New_Tai_Lue, Newa, Nko, Nushu, Nyakeng_Puachue_Hmong, Ogham, Ol_Chiki, Old_Hungarian, Old_Italic, Old_North_Arabian, Old_Permic, Old_Persian, Old_Sogdian, Old_South_Arabian, Old_Turkic, Oriya, Osage, Osmanya, Pahawh_Hmong, Palmyrene, Pau_Cin_Hau, Phags_Pa, Phoenician, Psalter_Pahlavi, Rejang, Runic, Samaritan, Saurashtra, Sharada, Shavian, Siddham, SignWriting, Sinhala, Sogdian, Sora_Sompeng, Soyombo, Sundanese, Syloti_Nagri, Syriac, Tagalog, Tagbanwa, Tai_Le, Tai_Tham, Tai_Viet, Takri, Tamil, Tangut, Telugu, Thaana, Thai, Tibetan, Tifinagh, Tirhuta, Ugaritic, Vai, Wancho, Warang_Citi, Yi, Zanabazar_Square.  </p>
<h2>CHARACTER CLASSES</h2>
<p> <br/>
&nbsp;&nbsp;[...]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;positive character class <br/>
&nbsp;&nbsp;[^...]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;negative character class <br/>
&nbsp;&nbsp;[x-y]&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;range&nbsp;(can be used for hex characters) <br/>
&nbsp;&nbsp;[[:xxx:]]&nbsp;&nbsp;&nbsp;positive POSIX named set <br/>
&nbsp;&nbsp;[[:^xxx:]]&nbsp;&nbsp;negative POSIX named set </p>
<p> <br/>
&nbsp;&nbsp;alnum&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alphanumeric <br/>
&nbsp;&nbsp;alpha&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alphabetic <br/>
&nbsp;&nbsp;ascii&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0-127 <br/>
&nbsp;&nbsp;blank&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;space or tab <br/>
&nbsp;&nbsp;cntrl&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;control character <br/>
&nbsp;&nbsp;digit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;decimal digit <br/>
&nbsp;&nbsp;graph&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;printing, excluding space <br/>
&nbsp;&nbsp;lower&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;lower case letter <br/>
&nbsp;&nbsp;print&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;printing, including space <br/>
&nbsp;&nbsp;punct&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;printing, excluding alphanumeric <br/>
&nbsp;&nbsp;space&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;white space <br/>
&nbsp;&nbsp;upper&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;upper case letter <br/>
&nbsp;&nbsp;word&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;same as&nbsp;\w <br/>
&nbsp;&nbsp;xdigit&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;hexadecimal digit </p>
<p>In PCRE2, POSIX character set names recognize only ASCII characters by default, but some of them use Unicode properties if PCRE2_UCP is set. You can use \Q...\E inside a character class.  </p>
<h2>QUANTIFIERS</h2>
<p> <br/>
&nbsp;&nbsp;?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 or 1, greedy <br/>
&nbsp;&nbsp;?+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 or 1, possessive <br/>
&nbsp;&nbsp;??&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 or 1, lazy <br/>
&nbsp;&nbsp;*&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 or more, greedy <br/>
&nbsp;&nbsp;*+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 or more, possessive <br/>
&nbsp;&nbsp;*?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;0 or more, lazy <br/>
&nbsp;&nbsp;+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 or more, greedy <br/>
&nbsp;&nbsp;++&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 or more, possessive <br/>
&nbsp;&nbsp;+?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;1 or more, lazy <br/>
&nbsp;&nbsp;{n}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;exactly n <br/>
&nbsp;&nbsp;{n,m}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;at least n, no more than m, greedy <br/>
&nbsp;&nbsp;{n,m}+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;at least n, no more than m, possessive <br/>
&nbsp;&nbsp;{n,m}?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;at least n, no more than m, lazy <br/>
&nbsp;&nbsp;{n,}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;n or more, greedy <br/>
&nbsp;&nbsp;{n,}+&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;n or more, possessive <br/>
&nbsp;&nbsp;{n,}?&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;n or more, lazy  </p>
<h2>ANCHORS AND SIMPLE ASSERTIONS</h2>
<p> <br/>
&nbsp;&nbsp;\b&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;word boundary <br/>
&nbsp;&nbsp;\B&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;not a word boundary <br/>
&nbsp;&nbsp;^&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;start of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also after an internal newline in multiline mode <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(after any newline if PCRE2_ALT_CIRCUMFLEX is set) <br/>
&nbsp;&nbsp;\A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;start of subject <br/>
&nbsp;&nbsp;$&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;end of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also before newline at end of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also before internal newline in multiline mode <br/>
&nbsp;&nbsp;\Z&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;end of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also before newline at end of subject <br/>
&nbsp;&nbsp;\z&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;end of subject <br/>
&nbsp;&nbsp;\G&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;first matching position in subject  </p>
<h2>REPORTED MATCH POINT SETTING</h2>
<p> <br/>
&nbsp;&nbsp;\K&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set reported start of match </p>
<p>\K is honoured in positive assertions, but ignored in negative ones.  </p>
<h2>ALTERNATION</h2>
<p> <br/>
&nbsp;&nbsp;expr|expr|expr...  </p>
<h2>CAPTURING</h2>
<p> <br/>
&nbsp;&nbsp;(...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;capture group <br/>
&nbsp;&nbsp;(?&lt;name&gt;...)&nbsp;&nbsp;&nbsp;&nbsp;named capture group&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?&#8216;name&#8217;...)&nbsp;&nbsp;&nbsp;&nbsp;named capture group&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?P&lt;name&gt;...)&nbsp;&nbsp;&nbsp;named capture group&nbsp;(Python) <br/>
&nbsp;&nbsp;(?:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;non-capture group <br/>
&nbsp;&nbsp;(?|...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;non-capture group;&nbsp;reset group numbers for <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;capture groups in each alternative </p>
<p>In non-UTF modes, names may contain underscores and ASCII letters and digits; in UTF modes, any Unicode letters and Unicode decimal digits are permitted. In both cases, a name must not start with a digit.  </p>
<h2>ATOMIC GROUPS</h2>
<p> <br/>
&nbsp;&nbsp;(?&gt;...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;atomic non-capture group <br/>
&nbsp;&nbsp;(*atomic:...)&nbsp;&nbsp;&nbsp;atomic non-capture group  </p>
<h2>COMMENT</h2>
<p> <br/>
&nbsp;&nbsp;(?#....)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;comment&nbsp;(not nestable)  </p>
<h2>OPTION SETTING</h2>
<p> Changes of these options within a group are automatically cancelled at the end of the group. </p>
<p> <br/>
&nbsp;&nbsp;(?i)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;caseless <br/>
&nbsp;&nbsp;(?J)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;allow duplicate names <br/>
&nbsp;&nbsp;(?m)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;multiline <br/>
&nbsp;&nbsp;(?n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;no auto capture <br/>
&nbsp;&nbsp;(?s)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;single line&nbsp;(dotall) <br/>
&nbsp;&nbsp;(?U)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default ungreedy&nbsp;(lazy) <br/>
&nbsp;&nbsp;(?x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;extended: ignore white space except in classes <br/>
&nbsp;&nbsp;(?xx)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;as&nbsp;(?x)&nbsp;but also ignore space and tab in classes <br/>
&nbsp;&nbsp;(?-...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unset option(s) <br/>
&nbsp;&nbsp;(?^)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unset imnsx options </p>
<p>Unsetting x or xx unsets both. Several options may be set at once, and a mixture of setting and unsetting such as (?i-x) is allowed, but there may be only one hyphen. Setting (but no unsetting) is allowed after (?^ for example (?^in). An option setting may appear at the start of a non-capture group, for example (?i:...). </p>
<p>The following are recognized only at the very start of a pattern or after one of the newline or \R options with similar syntax. More than one of them may appear. For the first three, d is a decimal number. </p>
<p> <br/>
&nbsp;&nbsp;(*LIMIT_DEPTH=d)&nbsp;set the backtracking limit to d <br/>
&nbsp;&nbsp;(*LIMIT_HEAP=d)&nbsp;&nbsp;set the heap size limit to d&nbsp;*&nbsp;1024 bytes <br/>
&nbsp;&nbsp;(*LIMIT_MATCH=d)&nbsp;set the match limit to d <br/>
&nbsp;&nbsp;(*NOTEMPTY)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set PCRE2_NOTEMPTY when matching <br/>
&nbsp;&nbsp;(*NOTEMPTY_ATSTART)&nbsp;set PCRE2_NOTEMPTY_ATSTART when matching <br/>
&nbsp;&nbsp;(*NO_AUTO_POSSESS)&nbsp;no auto-possessification&nbsp;(PCRE2_NO_AUTO_POSSESS) <br/>
&nbsp;&nbsp;(*NO_DOTSTAR_ANCHOR)&nbsp;no .*&nbsp;anchoring&nbsp;(PCRE2_NO_DOTSTAR_ANCHOR) <br/>
&nbsp;&nbsp;(*NO_JIT)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;disable JIT optimization <br/>
&nbsp;&nbsp;(*NO_START_OPT)&nbsp;no start-match optimization&nbsp;(PCRE2_NO_START_OPTIMIZE) <br/>
&nbsp;&nbsp;(*UTF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set appropriate UTF mode for the library in use <br/>
&nbsp;&nbsp;(*UCP)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set PCRE2_UCP&nbsp;(use Unicode properties for&nbsp;\d etc) </p>
<p>Note that LIMIT_DEPTH, LIMIT_HEAP, and LIMIT_MATCH can only reduce the value of the limits set by the caller of <code>pcre2_match()</code> or <code>pcre2_dfa_match()</code>, not increase them. LIMIT_RECURSION is an obsolete synonym for LIMIT_DEPTH. The application can lock out the use of (*UTF) and (*UCP) by setting the PCRE2_NEVER_UTF or PCRE2_NEVER_UCP options, respectively, at compile time.  </p>
<h2>NEWLINE CONVENTION</h2>
<p>These are recognized only at the very start of the pattern or after option settings with a similar syntax. </p>
<p> <br/>
&nbsp;&nbsp;(*CR)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;carriage return only <br/>
&nbsp;&nbsp;(*LF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;linefeed only <br/>
&nbsp;&nbsp;(*CRLF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;carriage return followed by linefeed <br/>
&nbsp;&nbsp;(*ANYCRLF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;all three of the above <br/>
&nbsp;&nbsp;(*ANY)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;any Unicode newline sequence <br/>
&nbsp;&nbsp;(*NUL)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;the NUL character&nbsp;(binary zero)  </p>
<h2>WHAT \R MATCHES</h2>
<p>These are recognized only at the very start of the pattern or after option setting with a similar syntax. </p>
<p> <br/>
&nbsp;&nbsp;(*BSR_ANYCRLF)&nbsp;&nbsp;CR, LF, or CRLF <br/>
&nbsp;&nbsp;(*BSR_UNICODE)&nbsp;&nbsp;any Unicode newline sequence  </p>
<h2>LOOKAHEAD AND LOOKBEHIND ASSERTIONS</h2>
<p> <br/>
&nbsp;&nbsp;(?=...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;) <br/>
&nbsp;&nbsp;(*pla:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;positive lookahead <br/>
&nbsp;&nbsp;(*positive_lookahead:...)&nbsp;&nbsp;&nbsp;) </p>
<p> <br/>
&nbsp;&nbsp;(?!...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;) <br/>
&nbsp;&nbsp;(*nla:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;negative lookahead <br/>
&nbsp;&nbsp;(*negative_lookahead:...)&nbsp;&nbsp;&nbsp;) </p>
<p> <br/>
&nbsp;&nbsp;(?&lt;=...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;) <br/>
&nbsp;&nbsp;(*plb:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;positive lookbehind <br/>
&nbsp;&nbsp;(*positive_lookbehind:...)&nbsp;&nbsp;) </p>
<p> <br/>
&nbsp;&nbsp;(?&lt;!...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;) <br/>
&nbsp;&nbsp;(*nlb:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;negative lookbehind <br/>
&nbsp;&nbsp;(*negative_lookbehind:...)&nbsp;&nbsp;) </p>
<p>Each top-level branch of a lookbehind must be of a fixed length.  </p>
<h2>NON-ATOMIC LOOKAROUND ASSERTIONS</h2>
<p>These assertions are specific to PCRE2 and are not Perl-compatible. </p>
<p> <br/>
&nbsp;&nbsp;(*napla:...) <br/>
&nbsp;&nbsp;(*non_atomic_positive_lookahead:...) </p>
<p> <br/>
&nbsp;&nbsp;(*naplb:...) <br/>
&nbsp;&nbsp;(*non_atomic_positive_lookbehind:...)  </p>
<h2>SCRIPT RUNS</h2>
<p> <br/>
&nbsp;&nbsp;(*script_run:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;script run, can be backtracked into <br/>
&nbsp;&nbsp;(*sr:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;) </p>
<p> <br/>
&nbsp;&nbsp;(*atomic_script_run:...)&nbsp;&nbsp;&nbsp;&nbsp;)&nbsp;atomic script run <br/>
&nbsp;&nbsp;(*asr:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)  </p>
<h2>BACKREFERENCES</h2>
<p> <br/>
&nbsp;&nbsp;\n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by number&nbsp;(can be ambiguous) <br/>
&nbsp;&nbsp;\gn&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by number <br/>
&nbsp;&nbsp;\g{n}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by number <br/>
&nbsp;&nbsp;\g+n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference by number&nbsp;(PCRE2 extension) <br/>
&nbsp;&nbsp;\g-n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference by number <br/>
&nbsp;&nbsp;\g{+n}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference by number&nbsp;(PCRE2 extension) <br/>
&nbsp;&nbsp;\g{-n}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference by number <br/>
&nbsp;&nbsp;\k&lt;name&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;\k&#8217;name&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;\g{name}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;\k{name}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(.NET) <br/>
&nbsp;&nbsp;(?P=name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Python)  </p>
<h2>SUBROUTINE REFERENCES (POSSIBLY RECURSIVE)</h2>
<p> <br/>
&nbsp;&nbsp;(?R)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;recurse whole pattern <br/>
&nbsp;&nbsp;(?n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by absolute number <br/>
&nbsp;&nbsp;(?+n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by relative number <br/>
&nbsp;&nbsp;(?-n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by relative number <br/>
&nbsp;&nbsp;(?&amp;name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?P&gt;name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by name&nbsp;(Python) <br/>
&nbsp;&nbsp;\g&lt;name&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by name&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&#8217;name&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by name&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&lt;n&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by absolute number&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&#8217;n&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by absolute number&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&lt;+n&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by relative number&nbsp;(PCRE2 extension) <br/>
&nbsp;&nbsp;\g&#8217;+n&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by relative number&nbsp;(PCRE2 extension) <br/>
&nbsp;&nbsp;\g&lt;-n&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by relative number&nbsp;(PCRE2 extension) <br/>
&nbsp;&nbsp;\g&#8217;-n&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subroutine by relative number&nbsp;(PCRE2 extension)  </p>
<h2>CONDITIONAL PATTERNS</h2>
<p> <br/>
&nbsp;&nbsp;(?(condition)yes-pattern) <br/>
&nbsp;&nbsp;(?(condition)yes-pattern|no-pattern) </p>
<p> <br/>
&nbsp;&nbsp;(?(n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;absolute reference condition <br/>
&nbsp;&nbsp;(?(+n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference condition <br/>
&nbsp;&nbsp;(?(-n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference condition <br/>
&nbsp;&nbsp;(?(&lt;name&gt;)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;named reference condition&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?(&#8216;name&#8217;)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;named reference condition&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?(name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;named reference condition&nbsp;(PCRE2, deprecated) <br/>
&nbsp;&nbsp;(?(R)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overall recursion condition <br/>
&nbsp;&nbsp;(?(Rn)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specific numbered group recursion condition <br/>
&nbsp;&nbsp;(?(R&amp;name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specific named group recursion condition <br/>
&nbsp;&nbsp;(?(DEFINE)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;define groups for reference <br/>
&nbsp;&nbsp;(?(VERSION[&gt;]=n.m)&nbsp;&nbsp;test PCRE2 version <br/>
&nbsp;&nbsp;(?(assert)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;assertion condition </p>
<p>Note the ambiguity of (?(R) and (?(Rn) which might be named reference conditions or recursion tests. Such a condition is interpreted as a reference condition if the relevant named group exists.  </p>
<h2>BACKTRACKING CONTROL</h2>
<p>All backtracking control verbs may be in the form (*VERB:NAME). For (*MARK) the name is mandatory, for the others it is optional. (*SKIP) changes its behaviour if :NAME is present. The others just set a name for passing back to the caller, but this is not a name that (*SKIP) can see. The following act immediately they are reached: </p>
<p> <br/>
&nbsp;&nbsp;(*ACCEPT)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;force successful match <br/>
&nbsp;&nbsp;(*FAIL)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;force backtrack;&nbsp;synonym&nbsp;(*F) <br/>
&nbsp;&nbsp;(*MARK:NAME)&nbsp;&nbsp;&nbsp;&nbsp;set name to be passed back;&nbsp;synonym&nbsp;(*:NAME) </p>
<p>The following act only when a subsequent match failure causes a backtrack to reach them. They all force a match failure, but they differ in what happens afterwards. Those that advance the start-of-match point do so only if the pattern is not anchored. </p>
<p> <br/>
&nbsp;&nbsp;(*COMMIT)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overall failure, no advance of starting point <br/>
&nbsp;&nbsp;(*PRUNE)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;advance to next starting character <br/>
&nbsp;&nbsp;(*SKIP)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;advance to current matching position <br/>
&nbsp;&nbsp;(*SKIP:NAME)&nbsp;&nbsp;&nbsp;&nbsp;advance to position corresponding to an earlier <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(*MARK:NAME);&nbsp;if not found, the&nbsp;(*SKIP)&nbsp;is ignored <br/>
&nbsp;&nbsp;(*THEN)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;local failure, backtrack to next alternation </p>
<p>The effect of one of these verbs in a group called as a subroutine is confined to the subroutine call.  </p>
<h2>CALLOUTS</h2>
<p> <br/>
&nbsp;&nbsp;(?C)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;callout&nbsp;(assumed number 0) <br/>
&nbsp;&nbsp;(?Cn)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;callout with numerical data n <br/>
&nbsp;&nbsp;(?C&quot;text&quot;)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;callout with string data </p>
<p>The allowed string delimiters are ` &#8216; &quot; ^ % # $ (which are the same for the start and the end), and the starting delimiter { matched with the ending delimiter }. To encode the ending delimiter within the string, double it.  </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></code>(3), <code><a href="/docs/linux/man/3-pcre2api/">pcre2api</a></code>(3), <code><a href="/docs/linux/man/3-pcre2callout/">pcre2callout</a></code>(3), <code><a href="/docs/linux/man/3-pcre2matching/">pcre2matching</a></code>(3), <code><a href="/docs/linux/man/3-pcre2/">pcre2</a></code>(3).  </p>
<h2>AUTHOR</h2>
<pre><code>Philip Hazel
University Computing Service
Cambridge, England.
</code></pre>
<h2>REVISION</h2>
<pre><code>Last updated: 29 July 2019
Copyright (c) 1997-2019 University of Cambridge.
</code></pre>
