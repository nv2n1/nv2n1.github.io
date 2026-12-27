---
title: "Unicode::Collate::Locale(3)"
name: "unicode-collate-locale"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate-locale/"
description: "Unicode::Collate::Locale – Linguistic tailoring for DUCET via Unicode::Collate"
---

<p>Unicode::Collate::Locale – Linguistic tailoring for DUCET via Unicode::Collate</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unicode::Collate::Locale;
  #construct
  $Collator = Unicode::Collate::Locale-&gt;
      new(locale =&gt; $locale_name, %tailoring);
  #sort
  @sorted = $Collator-&gt;sort(@not_sorted);
  #compare
  $result = $Collator-&gt;cmp($a, $b); # returns 1, 0, or -1.</code></pre><p>Note: Strings in @not_sorted, $a and $b are interpreted according to Perl's Unicode support. See perlunicode, perluniintro, perlunitut, perlunifaq, utf8. Otherwise you can use "preprocess" (cf. "Unicode::Collate") or should decode them before.</p><h2>DESCRIPTION</h2>
<p>This module provides linguistic tailoring for it taking advantage of &quot;Unicode::Collate&quot;.</p> <h3>Constructor</h3>
<p>The &quot;new&quot; method returns a collator object.</p>
<p>A parameter list for the constructor is a hash, which can include a special key &quot;locale&quot; and its value (case-insensitive) standing for a Unicode base language code (two or three-letter). For example, &quot;Unicode::Collate::Locale-&gt;new(locale =&gt; 'ES')&quot; returns a collator tailored for Spanish.</p>
<p>$locale_name may be suffixed with a Unicode script code (four-letter), a Unicode region (territory) code, a Unicode language variant code. These codes are case-insensitive, and separated with '_' or '-'. E.g. &quot;en_US&quot; for English in USA, &quot;az_Cyrl&quot; for Azerbaijani in the Cyrillic script, &quot;es_ES_traditional&quot; for Spanish in Spain (Traditional).</p>
<p>If $locale_name is not available, fallback is selected in the following order:</p>

<pre>    1. language with a variant code
    2. language with a script code
    3. language with a region code
    4. language
    5. default
</pre>
<p>Tailoring tags provided by &quot;Unicode::Collate&quot; are allowed as long as they are not used for &quot;locale&quot; support. Esp. the &quot;table&quot; tag is always untailorable, since it is reserved for DUCET.</p>
<p>However &quot;entry&quot; is allowed, even if it is used for &quot;locale&quot; support, to add or override mappings.</p>
<p>E.g. a collator for Spanish, which ignores diacritics and case difference (i.e. level 1), with reversed case ordering and no normalization.</p>

<pre>    Unicode::Collate::Locale-&gt;new(
        level =&gt; 1,
        locale =&gt; 'es',
        upper_before_lower =&gt; 1,
        normalization =&gt; undef
    )
</pre>
<p>Overriding a behavior already tailored by &quot;locale&quot; is disallowed if such a tailoring is passed to new().</p>

<pre>    Unicode::Collate::Locale-&gt;new(
        locale =&gt; 'da',
        upper_before_lower =&gt; 0, # causes error as reserved by 'da'
    )
</pre>
<p>However change() inherited from &quot;Unicode::Collate&quot; allows such a tailoring that is reserved by &quot;locale&quot;. Examples:</p>

<pre>    new(locale =&gt; 'fr_ca')-&gt;change(backwards =&gt; undef)
    new(locale =&gt; 'da')-&gt;change(upper_before_lower =&gt; 0)
    new(locale =&gt; 'ja')-&gt;change(overrideCJK =&gt; undef)
</pre> <h3>Methods</h3>
<p>&quot;Unicode::Collate::Locale&quot; is a subclass of &quot;Unicode::Collate&quot; and methods other than &quot;new&quot; are inherited from &quot;Unicode::Collate&quot;.</p>
<p>Here is a list of additional methods:</p>
<dl> 
<dt>&quot;$Collator-&gt;getlocale&quot;</dt> 
<dd>Returns a language code accepted and used actually on collation. If linguistic tailoring is not provided for a language code you passed (intensionally for some languages, or due to the incomplete implementation), this method returns a string 'default' meaning no special tailoring.</dd> 
<dt>&quot;$Collator-&gt;locale_version&quot;</dt> 
<dd>(Since Unicode::Collate::Locale 0.87) Returns the version number (perhaps &quot;/\d\.\d\d/&quot;) of the locale, as that of <i>Locale/*.pl</i>. <p><b>Note:</b> <i>Locale/*.pl</i> that a collator uses should be identified by a combination of return values from &quot;getlocale&quot; and &quot;locale_version&quot;.</p> </dd>
</dl> <h3>A list of tailorable locales</h3>
<pre>      locale name       description
    --------------------------------------------------------------
      af                Afrikaans
      ar                Arabic
      as                Assamese
      az                Azerbaijani (Azeri)
      be                Belarusian
      bn                Bengali
      bs                Bosnian (tailored as Croatian)
      bs_Cyrl           Bosnian in Cyrillic (tailored as Serbian)
      ca                Catalan
      cs                Czech
      cu                Church Slavic
      cy                Welsh
      da                Danish
      de__phonebook     German (umlaut as 'ae', 'oe', 'ue')
      de_AT_phonebook   Austrian German (umlaut primary greater)
      dsb               Lower Sorbian
      ee                Ewe
      eo                Esperanto
      es                Spanish
      es__traditional   Spanish ('ch' and 'll' as a grapheme)
      et                Estonian
      fa                Persian
      fi                Finnish (v and w are primary equal)
      fi__phonebook     Finnish (v and w as separate characters)
      fil               Filipino
      fo                Faroese
      fr_CA             Canadian French
      gu                Gujarati
      ha                Hausa
      haw               Hawaiian
      he                Hebrew
      hi                Hindi
      hr                Croatian
      hu                Hungarian
      hy                Armenian
      ig                Igbo
      is                Icelandic
      ja                Japanese [1]
      kk                Kazakh
      kl                Kalaallisut
      kn                Kannada
      ko                Korean [2]
      kok               Konkani
      lkt               Lakota
      ln                Lingala
      lt                Lithuanian
      lv                Latvian
      mk                Macedonian
      ml                Malayalam
      mr                Marathi
      mt                Maltese
      nb                Norwegian Bokmal
      nn                Norwegian Nynorsk
      nso               Northern Sotho
      om                Oromo
      or                Oriya
      pa                Punjabi
      pl                Polish
      ro                Romanian
      sa                Sanskrit
      se                Northern Sami
      si                Sinhala
      si__dictionary    Sinhala (U+0DA5 = U+0DA2,0DCA,0DA4)
      sk                Slovak
      sl                Slovenian
      sq                Albanian
      sr                Serbian
      sr_Latn           Serbian in Latin (tailored as Croatian)
      sv                Swedish (v and w are primary equal)
      sv__reformed      Swedish (v and w as separate characters)
      ta                Tamil
      te                Telugu
      th                Thai
      tn                Tswana
      to                Tonga
      tr                Turkish
      ug_Cyrl           Uyghur in Cyrillic
      uk                Ukrainian
      ur                Urdu
      vi                Vietnamese
      vo                Volapu&quot;k
      wae               Walser
      wo                Wolof
      yo                Yoruba
      zh                Chinese
      zh__big5han       Chinese (ideographs: big5 order)
      zh__gb2312han     Chinese (ideographs: GB-2312 order)
      zh__pinyin        Chinese (ideographs: pinyin order) [3]
      zh__stroke        Chinese (ideographs: stroke order) [3]
      zh__zhuyin        Chinese (ideographs: zhuyin order) [3]
    --------------------------------------------------------------
</pre>
<p>Locales according to the default UCA rules include am (Amharic) without &quot;[reorder Ethi]&quot;, bg (Bulgarian) without &quot;[reorder Cyrl]&quot;, chr (Cherokee) without &quot;[reorder Cher]&quot;, de (German), en (English), fr (French), ga (Irish), id (Indonesian), it (Italian), ka (Georgian) without &quot;[reorder Geor]&quot;, mn (Mongolian) without &quot;[reorder Cyrl Mong]&quot;, ms (Malay), nl (Dutch), pt (Portuguese), ru (Russian) without &quot;[reorder Cyrl]&quot;, sw (Swahili), zu (Zulu).</p>
<p><b>Note</b></p>
<p>[1] ja: Ideographs are sorted in JIS X 0208 order. Fullwidth and halfwidth forms are identical to their regular form. The difference between hiragana and katakana is at the 4th level, the comparison also requires &quot;(variable =&gt; 'Non-ignorable')&quot;, and then &quot;katakana_before_hiragana&quot; has no effect.</p>
<p>[2] ko: Plenty of ideographs are sorted by their reading. Such an ideograph is primary (level 1) equal to, and secondary (level 2) greater than, the corresponding hangul syllable.</p>
<p>[3] zh__pinyin, zh__stroke and zh__zhuyin: implemented alt='short', where a smaller number of ideographs are tailored.</p> <h3>A list of variant codes and their aliases</h3>
<pre>      variant code       alias
    ------------------------------------------
      dictionary         dict
      phonebook          phone     phonebk
      reformed           reform
      traditional        trad
    ------------------------------------------
      big5han            big5
      gb2312han          gb2312
      pinyin
      stroke
      zhuyin
    ------------------------------------------
</pre>
<p>Note: 'pinyin' is Han in Latin, 'zhuyin' is Han in Bopomofo.</p> <h2>INSTALL</h2>
<p>Installation of &quot;Unicode::Collate::Locale&quot; requires <i>Collate/Locale.pm</i>, <i>Collate/Locale/*.pm</i>, <i>Collate/CJK/*.pm</i> and <i>Collate/allkeys.txt</i>. On building, &quot;Unicode::Collate::Locale&quot; doesn't require any of <i>data/*.txt</i>, <i>gendata/*</i>, and <i>mklocale</i>. Tests for &quot;Unicode::Collate::Locale&quot; are named <i>t/loc_*.t</i>.</p> <h2>CAVEAT</h2>
<dl> 
<dt>Tailoring is not maximum</dt> 
<dd>Even if a certain letter is tailored, its equivalent would not always tailored as well as it. For example, even though W is tailored, fullwidth W (&quot;U+FF37&quot;), W with acute (&quot;U+1E82&quot;), etc. are not tailored. The result may depend on whether source strings are normalized or not, and whether decomposed or composed. Thus &quot;(normalization =&gt; undef)&quot; is less preferred.</dd> 
<dt>Collation reordering is not supported</dt> 
<dd>The order of any groups including scripts is not changed.</dd>
</dl> <h3>Reference</h3>
<pre>      locale            based CLDR or other reference
    --------------------------------------------------------------------
      af                30 = 1.8.1
      ar                30 = 28 (&quot;compat&quot; wo [reorder Arab]) = 1.9.0
      as                30 = 28 (without [reorder Beng..]) = 23
      az                30 = 24 (&quot;standard&quot; wo [reorder Latn Cyrl])
      be                30 = 28 (without [reorder Cyrl])
      bn                30 = 28 (&quot;standard&quot; wo [reorder Beng..]) = 2.0.1
      bs                30 = 28 (type=&quot;standard&quot;: [import hr])
      bs_Cyrl           30 = 28 (type=&quot;standard&quot;: [import sr])
      ca                30 = 23 (alt=&quot;proposed&quot; type=&quot;standard&quot;)
      cs                30 = 1.8.1 (type=&quot;standard&quot;)
      cu                34 = 30 (without [reorder Cyrl])
      cy                30 = 1.8.1
      da                22.1 = 1.8.1 (type=&quot;standard&quot;)
      de__phonebook     30 = 2.0 (type=&quot;phonebook&quot;)
      de_AT_phonebook   30 = 27 (type=&quot;phonebook&quot;)
      dsb               30 = 26
      ee                30 = 21
      eo                30 = 1.8.1
      es                30 = 1.9.0 (type=&quot;standard&quot;)
      es__traditional   30 = 1.8.1 (type=&quot;traditional&quot;)
      et                30 = 26
      fa                22.1 = 1.8.1
      fi                22.1 = 1.8.1 (type=&quot;standard&quot; alt=&quot;proposed&quot;)
      fi__phonebook     22.1 = 1.8.1 (type=&quot;phonebook&quot;)
      fil               30 = 1.9.0 (type=&quot;standard&quot;) = 1.8.1
      fo                22.1 = 1.8.1 (alt=&quot;proposed&quot; type=&quot;standard&quot;)
      fr_CA             30 = 1.9.0
      gu                30 = 28 (&quot;standard&quot; wo [reorder Gujr..]) = 1.9.0
      ha                30 = 1.9.0
      haw               30 = 24
      he                30 = 28 (without [reorder Hebr]) = 23
      hi                30 = 28 (without [reorder Deva..]) = 1.9.0
      hr                30 = 28 (&quot;standard&quot; wo [reorder Latn Cyrl]) = 1.9.0
      hu                22.1 = 1.8.1 (alt=&quot;proposed&quot; type=&quot;standard&quot;)
      hy                30 = 28 (without [reorder Armn]) = 1.8.1
      ig                30 = 1.8.1
      is                22.1 = 1.8.1 (type=&quot;standard&quot;)
      ja                22.1 = 1.8.1 (type=&quot;standard&quot;)
      kk                30 = 28 (without [reorder Cyrl])
      kl                22.1 = 1.8.1 (type=&quot;standard&quot;)
      kn                30 = 28 (&quot;standard&quot; wo [reorder Knda..]) = 1.9.0
      ko                22.1 = 1.8.1 (type=&quot;standard&quot;)
      kok               30 = 28 (without [reorder Deva..]) = 1.8.1
      lkt               30 = 25
      ln                30 = 2.0 (type=&quot;standard&quot;) = 1.8.1
      lt                22.1 = 1.9.0
      lv                22.1 = 1.9.0 (type=&quot;standard&quot;) = 1.8.1
      mk                30 = 28 (without [reorder Cyrl])
      ml                22.1 = 1.9.0
      mr                30 = 28 (without [reorder Deva..]) = 1.8.1
      mt                22.1 = 1.9.0
      nb                22.1 = 2.0   (type=&quot;standard&quot;)
      nn                22.1 = 2.0   (type=&quot;standard&quot;)
      nso           [*] 26 = 1.8.1
      om                22.1 = 1.8.1
      or                30 = 28 (without [reorder Orya..]) = 1.9.0
      pa                22.1 = 1.8.1
      pl                30 = 1.8.1
      ro                30 = 1.9.0 (type=&quot;standard&quot;)
      sa            [*] 1.9.1 = 1.8.1 (type=&quot;standard&quot; alt=&quot;proposed&quot;)
      se                22.1 = 1.8.1 (type=&quot;standard&quot;)
      si                30 = 28 (&quot;standard&quot; wo [reorder Sinh..]) = 1.9.0
      si__dictionary    30 = 28 (&quot;dictionary&quot; wo [reorder Sinh..]) = 1.9.0
      sk                22.1 = 1.9.0 (type=&quot;standard&quot;)
      sl                22.1 = 1.8.1 (type=&quot;standard&quot; alt=&quot;proposed&quot;)
      sq                22.1 = 1.8.1 (alt=&quot;proposed&quot; type=&quot;standard&quot;)
      sr                30 = 28 (without [reorder Cyrl])
      sr_Latn           30 = 28 (type=&quot;standard&quot;: [import hr])
      sv                22.1 = 1.9.0 (type=&quot;standard&quot;)
      sv__reformed      22.1 = 1.8.1 (type=&quot;reformed&quot;)
      ta                22.1 = 1.9.0
      te                30 = 28 (without [reorder Telu..]) = 1.9.0
      th                22.1 = 22
      tn            [*] 26 = 1.8.1
      to                22.1 = 22
      tr                22.1 = 1.8.1 (type=&quot;standard&quot;)
      uk                30 = 28 (without [reorder Cyrl])
      ug_Cyrl           https://en.wikipedia.org/wiki/Uyghur_Cyrillic_alphabet
      ur                22.1 = 1.9.0
      vi                22.1 = 1.8.1
      vo                30 = 25
      wae               30 = 2.0
      wo            [*] 1.9.1 = 1.8.1
      yo                30 = 1.8.1
      zh                22.1 = 1.8.1 (type=&quot;standard&quot;)
      zh__big5han       22.1 = 1.8.1 (type=&quot;big5han&quot;)
      zh__gb2312han     22.1 = 1.8.1 (type=&quot;gb2312han&quot;)
      zh__pinyin        22.1 = 2.0   (type='pinyin' alt='short')
      zh__stroke        22.1 = 1.9.1 (type='stroke' alt='short')
      zh__zhuyin        22.1 = 22    (type='zhuyin' alt='short')
    --------------------------------------------------------------------
</pre>
<p>[*] http://www.unicode.org/repos/cldr/tags/latest/seed/collation/</p> <h2>AUTHOR</h2>
<p>The Unicode::Collate::Locale module for perl was written by SADAHIRO Tomoyuki, &lt;SADAHIRO@cpan.org&gt;. This module is Copyright(C) 2004-2020, SADAHIRO Tomoyuki. Japan. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Unicode Collation Algorithm - UTS #10</dt> 
<dd>&lt;http://www.unicode.org/reports/tr10/&gt;</dd> 
<dt>The Default Unicode Collation Element Table (DUCET)</dt> 
<dd>&lt;http://www.unicode.org/Public/UCA/latest/allkeys.txt&gt;</dd> 
<dt>Unicode Locale Data Markup Language (LDML) - UTS #35</dt> 
<dd>&lt;http://www.unicode.org/reports/tr35/&gt;</dd> 
<dt>CLDR - Unicode Common Locale Data Repository</dt> 
<dd>&lt;http://cldr.unicode.org/&gt;</dd> 
<dt>Unicode::Collate</dt> 
 
<dt>Unicode::Normalize</dt> 

</dl>
