---
title: "pcresyntax(3)"
name: "pcresyntax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pcresyntax/"
description: "PCRE – Perl-compatible regular expressions"
---
<p>PCRE &#8211; Perl-compatible regular expressions </p>
<h2>PCRE REGULAR EXPRESSION SYNTAX SUMMARY</h2>
<p>The full syntax and semantics of the regular expressions that are supported by PCRE are described in the <code>pcrepattern</code> documentation. This document contains a quick-reference summary of the syntax.  </p>
<h2>QUOTING</h2>
<p> <br/>
&nbsp;&nbsp;\x&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;where x is non-alphanumeric is a literal x <br/>
&nbsp;&nbsp;\Q...\E&nbsp;&nbsp;&nbsp;&nbsp;treat enclosed characters as literal  </p>
<h2>CHARACTERS</h2>
<p> <br/>
&nbsp;&nbsp;\a&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;alarm, that is, the BEL character&nbsp;(hex 07) <br/>
&nbsp;&nbsp;\cx&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&quot;control-x&quot;, where x is any ASCII character <br/>
&nbsp;&nbsp;\e&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;escape&nbsp;(hex 1B) <br/>
&nbsp;&nbsp;\f&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;form feed&nbsp;(hex 0C) <br/>
&nbsp;&nbsp;\n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;newline&nbsp;(hex 0A) <br/>
&nbsp;&nbsp;\r&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;carriage return&nbsp;(hex 0D) <br/>
&nbsp;&nbsp;\t&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;tab&nbsp;(hex 09) <br/>
&nbsp;&nbsp;\0dd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with octal code 0dd <br/>
&nbsp;&nbsp;\ddd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with octal code ddd, or backreference <br/>
&nbsp;&nbsp;\o{ddd..}&nbsp;&nbsp;character with octal code ddd.. <br/>
&nbsp;&nbsp;\xhh&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;character with hex code hh <br/>
&nbsp;&nbsp;\x{hhh..}&nbsp;&nbsp;character with hex code hhh.. </p>
<p>Note that \0dd is always an octal code, and that \8 and \9 are the literal characters &quot;8&quot; and &quot;9&quot;.  </p>
<h2>CHARACTER TYPES</h2>
<p> <br/>
&nbsp;&nbsp;.&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;any character except newline; <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;in dotall mode, any character whatsoever <br/>
&nbsp;&nbsp;\C&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;one data unit, even in UTF mode&nbsp;(best avoided) <br/>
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
<p>By default, \d, \s, and \w match only ASCII characters, even in UTF-8 mode or in the 16- bit and 32-bit libraries. However, if locale-specific matching is happening, \s and \w may also match characters with code points in the range 128-255. If the PCRE_UCP option is set, the behaviour of these escape sequences is changed to use Unicode properties and they match many more characters.  </p>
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
<h2>PCRE SPECIAL CATEGORY PROPERTIES FOR \p and \P</h2>
<p> <br/>
&nbsp;&nbsp;Xan&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Alphanumeric: union of properties L and N <br/>
&nbsp;&nbsp;Xps&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;POSIX space: property Z or tab, NL, VT, FF, CR <br/>
&nbsp;&nbsp;Xsp&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perl space: property Z or tab, NL, VT, FF, CR <br/>
&nbsp;&nbsp;Xuc&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Univerally-named character: one that can be <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;represented by a Universal Character Name <br/>
&nbsp;&nbsp;Xwd&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Perl word: property Xan or underscore </p>
<p>Perl and POSIX space are now the same. Perl added VT to its space character set at release 5.18 and PCRE changed at release 8.34.  </p>
<h2>SCRIPT NAMES FOR \p AND \P</h2>
<p>Arabic, Armenian, Avestan, Balinese, Bamum, Bassa_Vah, Batak, Bengali, Bopomofo, Brahmi, Braille, Buginese, Buhid, Canadian_Aboriginal, Carian, Caucasian_Albanian, Chakma, Cham, Cherokee, Common, Coptic, Cuneiform, Cypriot, Cyrillic, Deseret, Devanagari, Duployan, Egyptian_Hieroglyphs, Elbasan, Ethiopic, Georgian, Glagolitic, Gothic, Grantha, Greek, Gujarati, Gurmukhi, Han, Hangul, Hanunoo, Hebrew, Hiragana, Imperial_Aramaic, Inherited, Inscriptional_Pahlavi, Inscriptional_Parthian, Javanese, Kaithi, Kannada, Katakana, Kayah_Li, Kharoshthi, Khmer, Khojki, Khudawadi, Lao, Latin, Lepcha, Limbu, Linear_A, Linear_B, Lisu, Lycian, Lydian, Mahajani, Malayalam, Mandaic, Manichaean, Meetei_Mayek, Mende_Kikakui, Meroitic_Cursive, Meroitic_Hieroglyphs, Miao, Modi, Mongolian, Mro, Myanmar, Nabataean, New_Tai_Lue, Nko, Ogham, Ol_Chiki, Old_Italic, Old_North_Arabian, Old_Permic, Old_Persian, Old_South_Arabian, Old_Turkic, Oriya, Osmanya, Pahawh_Hmong, Palmyrene, Pau_Cin_Hau, Phags_Pa, Phoenician, Psalter_Pahlavi, Rejang, Runic, Samaritan, Saurashtra, Sharada, Shavian, Siddham, Sinhala, Sora_Sompeng, Sundanese, Syloti_Nagri, Syriac, Tagalog, Tagbanwa, Tai_Le, Tai_Tham, Tai_Viet, Takri, Tamil, Telugu, Thaana, Thai, Tibetan, Tifinagh, Tirhuta, Ugaritic, Vai, Warang_Citi, Yi.  </p>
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
<p>In PCRE, POSIX character set names recognize only ASCII characters by default, but some of them use Unicode properties if PCRE_UCP is set. You can use \Q...\E inside a character class.  </p>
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
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also after internal newline in multiline mode <br/>
&nbsp;&nbsp;\A&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;start of subject <br/>
&nbsp;&nbsp;$&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;end of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also before newline at end of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also before internal newline in multiline mode <br/>
&nbsp;&nbsp;\Z&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;end of subject <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;also before newline at end of subject <br/>
&nbsp;&nbsp;\z&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;end of subject <br/>
&nbsp;&nbsp;\G&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;first matching position in subject  </p>
<h2>MATCH POINT RESET</h2>
<p> <br/>
&nbsp;&nbsp;\K&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reset start of match </p>
<p>\K is honoured in positive assertions, but ignored in negative ones.  </p>
<h2>ALTERNATION</h2>
<p> <br/>
&nbsp;&nbsp;expr|expr|expr...  </p>
<h2>CAPTURING</h2>
<p> <br/>
&nbsp;&nbsp;(...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;capturing group <br/>
&nbsp;&nbsp;(?&lt;name&gt;...)&nbsp;&nbsp;&nbsp;&nbsp;named capturing group&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?&#8216;name&#8217;...)&nbsp;&nbsp;&nbsp;&nbsp;named capturing group&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?P&lt;name&gt;...)&nbsp;&nbsp;&nbsp;named capturing group&nbsp;(Python) <br/>
&nbsp;&nbsp;(?:...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;non-capturing group <br/>
&nbsp;&nbsp;(?|...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;non-capturing group;&nbsp;reset group numbers for <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;capturing groups in each alternative  </p>
<h2>ATOMIC GROUPS</h2>
<p> <br/>
&nbsp;&nbsp;(?&gt;...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;atomic, non-capturing group  </p>
<h2>COMMENT</h2>
<p> <br/>
&nbsp;&nbsp;(?#....)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;comment&nbsp;(not nestable)  </p>
<h2>OPTION SETTING</h2>
<p> <br/>
&nbsp;&nbsp;(?i)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;caseless <br/>
&nbsp;&nbsp;(?J)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;allow duplicate names <br/>
&nbsp;&nbsp;(?m)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;multiline <br/>
&nbsp;&nbsp;(?s)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;single line&nbsp;(dotall) <br/>
&nbsp;&nbsp;(?U)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;default ungreedy&nbsp;(lazy) <br/>
&nbsp;&nbsp;(?x)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;extended&nbsp;(ignore white space) <br/>
&nbsp;&nbsp;(?-...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;unset option(s) </p>
<p>The following are recognized only at the very start of a pattern or after one of the newline or \R options with similar syntax. More than one of them may appear. </p>
<p> <br/>
&nbsp;&nbsp;(*LIMIT_MATCH=d)&nbsp;set the match limit to d&nbsp;(decimal number) <br/>
&nbsp;&nbsp;(*LIMIT_RECURSION=d)&nbsp;set the recursion limit to d&nbsp;(decimal number) <br/>
&nbsp;&nbsp;(*NO_AUTO_POSSESS)&nbsp;no auto-possessification&nbsp;(PCRE_NO_AUTO_POSSESS) <br/>
&nbsp;&nbsp;(*NO_START_OPT)&nbsp;no start-match optimization&nbsp;(PCRE_NO_START_OPTIMIZE) <br/>
&nbsp;&nbsp;(*UTF8)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set UTF-8 mode: 8-bit library&nbsp;(PCRE_UTF8) <br/>
&nbsp;&nbsp;(*UTF16)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set UTF-16 mode: 16-bit library&nbsp;(PCRE_UTF16) <br/>
&nbsp;&nbsp;(*UTF32)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set UTF-32 mode: 32-bit library&nbsp;(PCRE_UTF32) <br/>
&nbsp;&nbsp;(*UTF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set appropriate UTF mode for the library in use <br/>
&nbsp;&nbsp;(*UCP)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;set PCRE_UCP&nbsp;(use Unicode properties for&nbsp;\d etc) </p>
<p>Note that LIMIT_MATCH and LIMIT_RECURSION can only reduce the value of the limits set by the caller of pcre_exec(), not increase them.  </p>
<h2>NEWLINE CONVENTION</h2>
<p>These are recognized only at the very start of the pattern or after option settings with a similar syntax. </p>
<p> <br/>
&nbsp;&nbsp;(*CR)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;carriage return only <br/>
&nbsp;&nbsp;(*LF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;linefeed only <br/>
&nbsp;&nbsp;(*CRLF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;carriage return followed by linefeed <br/>
&nbsp;&nbsp;(*ANYCRLF)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;all three of the above <br/>
&nbsp;&nbsp;(*ANY)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;any Unicode newline sequence  </p>
<h2>WHAT \R MATCHES</h2>
<p>These are recognized only at the very start of the pattern or after option setting with a similar syntax. </p>
<p> <br/>
&nbsp;&nbsp;(*BSR_ANYCRLF)&nbsp;&nbsp;CR, LF, or CRLF <br/>
&nbsp;&nbsp;(*BSR_UNICODE)&nbsp;&nbsp;any Unicode newline sequence  </p>
<h2>LOOKAHEAD AND LOOKBEHIND ASSERTIONS</h2>
<p> <br/>
&nbsp;&nbsp;(?=...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;positive look ahead <br/>
&nbsp;&nbsp;(?!...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;negative look ahead <br/>
&nbsp;&nbsp;(?&lt;=...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;positive look behind <br/>
&nbsp;&nbsp;(?&lt;!...)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;negative look behind </p>
<p>Each top-level branch of a look behind must be of a fixed length.  </p>
<h2>BACKREFERENCES</h2>
<p> <br/>
&nbsp;&nbsp;\n&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by number&nbsp;(can be ambiguous) <br/>
&nbsp;&nbsp;\gn&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by number <br/>
&nbsp;&nbsp;\g{n}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by number <br/>
&nbsp;&nbsp;\g{-n}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference by number <br/>
&nbsp;&nbsp;\k&lt;name&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;\k&#8217;name&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;\g{name}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;\k{name}&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(.NET) <br/>
&nbsp;&nbsp;(?P=name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;reference by name&nbsp;(Python)  </p>
<h2>SUBROUTINE REFERENCES (POSSIBLY RECURSIVE)</h2>
<p> <br/>
&nbsp;&nbsp;(?R)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;recurse whole pattern <br/>
&nbsp;&nbsp;(?n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by absolute number <br/>
&nbsp;&nbsp;(?+n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by relative number <br/>
&nbsp;&nbsp;(?-n)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by relative number <br/>
&nbsp;&nbsp;(?&amp;name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by name&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?P&gt;name)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by name&nbsp;(Python) <br/>
&nbsp;&nbsp;\g&lt;name&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by name&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&#8217;name&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by name&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&lt;n&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by absolute number&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&#8217;n&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by absolute number&nbsp;(Oniguruma) <br/>
&nbsp;&nbsp;\g&lt;+n&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by relative number&nbsp;(PCRE extension) <br/>
&nbsp;&nbsp;\g&#8217;+n&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by relative number&nbsp;(PCRE extension) <br/>
&nbsp;&nbsp;\g&lt;-n&gt;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by relative number&nbsp;(PCRE extension) <br/>
&nbsp;&nbsp;\g&#8217;-n&#8217;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;call subpattern by relative number&nbsp;(PCRE extension)  </p>
<h2>CONDITIONAL PATTERNS</h2>
<p> <br/>
&nbsp;&nbsp;(?(condition)yes-pattern) <br/>
&nbsp;&nbsp;(?(condition)yes-pattern|no-pattern) </p>
<p> <br/>
&nbsp;&nbsp;(?(n)...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;absolute reference condition <br/>
&nbsp;&nbsp;(?(+n)...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference condition <br/>
&nbsp;&nbsp;(?(-n)...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;relative reference condition <br/>
&nbsp;&nbsp;(?(&lt;name&gt;)...&nbsp;&nbsp;&nbsp;named reference condition&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?(&#8216;name&#8217;)...&nbsp;&nbsp;&nbsp;named reference condition&nbsp;(Perl) <br/>
&nbsp;&nbsp;(?(name)...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;named reference condition&nbsp;(PCRE) <br/>
&nbsp;&nbsp;(?(R)...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overall recursion condition <br/>
&nbsp;&nbsp;(?(Rn)...&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;specific group recursion condition <br/>
&nbsp;&nbsp;(?(R&amp;name)...&nbsp;&nbsp;&nbsp;specific recursion condition <br/>
&nbsp;&nbsp;(?(DEFINE)...&nbsp;&nbsp;&nbsp;define subpattern for reference <br/>
&nbsp;&nbsp;(?(assert)...&nbsp;&nbsp;&nbsp;assertion condition  </p>
<h2>BACKTRACKING CONTROL</h2>
<p>The following act immediately they are reached: </p>
<p> <br/>
&nbsp;&nbsp;(*ACCEPT)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;force successful match <br/>
&nbsp;&nbsp;(*FAIL)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;force backtrack;&nbsp;synonym&nbsp;(*F) <br/>
&nbsp;&nbsp;(*MARK:NAME)&nbsp;&nbsp;&nbsp;&nbsp;set name to be passed back;&nbsp;synonym&nbsp;(*:NAME) </p>
<p>The following act only when a subsequent match failure causes a backtrack to reach them. They all force a match failure, but they differ in what happens afterwards. Those that advance the start-of-match point do so only if the pattern is not anchored. </p>
<p> <br/>
&nbsp;&nbsp;(*COMMIT)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;overall failure, no advance of starting point <br/>
&nbsp;&nbsp;(*PRUNE)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;advance to next starting character <br/>
&nbsp;&nbsp;(*PRUNE:NAME)&nbsp;&nbsp;&nbsp;equivalent to&nbsp;(*MARK:NAME)(*PRUNE) <br/>
&nbsp;&nbsp;(*SKIP)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;advance to current matching position <br/>
&nbsp;&nbsp;(*SKIP:NAME)&nbsp;&nbsp;&nbsp;&nbsp;advance to position corresponding to an earlier <br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(*MARK:NAME);&nbsp;if not found, the&nbsp;(*SKIP)&nbsp;is ignored <br/>
&nbsp;&nbsp;(*THEN)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;local failure, backtrack to next alternation <br/>
&nbsp;&nbsp;(*THEN:NAME)&nbsp;&nbsp;&nbsp;&nbsp;equivalent to&nbsp;(*MARK:NAME)(*THEN)  </p>
<h2>CALLOUTS</h2>
<p> <br/>
&nbsp;&nbsp;(?C)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;callout <br/>
&nbsp;&nbsp;(?Cn)&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;callout with data n  </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/3-pcrepattern/">pcrepattern</a></code>(3), <code><a href="/docs/linux/man/3-pcreapi/">pcreapi</a></code>(3), <code><a href="/docs/linux/man/3-pcrecallout/">pcrecallout</a></code>(3), <code><a href="/docs/linux/man/3-pcrematching/">pcrematching</a></code>(3), <code><a href="/docs/linux/man/3-pcre/">pcre</a></code>(3).  </p>
<h2>AUTHOR</h2>
<pre><code>Philip Hazel
University Computing Service
Cambridge CB2 3QH, England.
</code></pre>
<h2>REVISION</h2>
<pre><code>Last updated: 08 January 2014
Copyright (c) 1997-2014 University of Cambridge.
</code></pre>
