---
title: "Unicode::Collate(3)"
name: "unicode-collate"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-collate/"
description: "Unicode::Collate – Unicode Collation Algorithm"
---

<p>Unicode::Collate – Unicode Collation Algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>  use Unicode::Collate;
  #construct
  $Collator = Unicode::Collate-&gt;new(%tailoring);
  #sort
  @sorted = $Collator-&gt;sort(@not_sorted);
  #compare
  $result = $Collator-&gt;cmp($a, $b); # returns 1, 0, or -1.</code></pre><p>Note: Strings in @not_sorted, $a and $b are interpreted according to Perl's Unicode support. See perlunicode, perluniintro, perlunitut, perlunifaq, utf8. Otherwise you can use "preprocess" or should decode them before.</p><h2>DESCRIPTION</h2>
<p>This module is an implementation of Unicode Technical Standard #10 (a.k.a. UTS #10) - Unicode Collation Algorithm (a.k.a. UCA).</p> <h3>Constructor and Tailoring</h3>
<p>The &quot;new&quot; method returns a collator object. If <b>new()</b> is called with no parameters, the collator should do the default collation.</p>

<pre>   $Collator = Unicode::Collate-&gt;new(
      UCA_Version =&gt; $UCA_Version,
      alternate =&gt; $alternate, # alias for 'variable'
      backwards =&gt; $levelNumber, # or \@levelNumbers
      entry =&gt; $element,
      hangul_terminator =&gt; $term_primary_weight,
      highestFFFF =&gt; $bool,
      identical =&gt; $bool,
      ignoreName =&gt; qr/$ignoreName/,
      ignoreChar =&gt; qr/$ignoreChar/,
      ignore_level2 =&gt; $bool,
      katakana_before_hiragana =&gt; $bool,
      level =&gt; $collationLevel,
      long_contraction =&gt; $bool,
      minimalFFFE =&gt; $bool,
      normalization  =&gt; $normalization_form,
      overrideCJK =&gt; \&amp;overrideCJK,
      overrideHangul =&gt; \&amp;overrideHangul,
      preprocess =&gt; \&amp;preprocess,
      rearrange =&gt; \@charList,
      rewrite =&gt; \&amp;rewrite,
      suppress =&gt; \@charList,
      table =&gt; $filename,
      undefName =&gt; qr/$undefName/,
      undefChar =&gt; qr/$undefChar/,
      upper_before_lower =&gt; $bool,
      variable =&gt; $variable,
   );
</pre>
<dl> 
<dt>UCA_Version</dt> 
<dd>If the revision (previously &quot;tracking version&quot;) number of UCA is given, behavior of that revision is emulated on collating. If omitted, the return value of UCA_Version() is used. <p>The following revisions are supported. The default is 43.</p>  <pre>     UCA       Unicode Standard         DUCET (@version)
   -------------------------------------------------------
      8              3.1                3.0.1 (3.0.1d9)
      9     3.1 with Corrigendum 3      3.1.1
     11             4.0.0
     14             4.1.0
     16             5.0.0
     18             5.1.0
     20             5.2.0
     22             6.0.0
     24             6.1.0
     26             6.2.0
     28             6.3.0
     30             7.0.0
     32             8.0.0
     34             9.0.0
     36            10.0.0
     38            11.0.0
     40            12.0.0
     41            12.1.0
     43            13.0.0
    </pre> <p>* See below for &quot;long_contraction&quot; with &quot;UCA_Version&quot; 22 and 24.</p> <p>* Noncharacters (e.g. U+FFFF) are not ignored, and can be overridden since &quot;UCA_Version&quot; 22.</p> <p>* Out-of-range codepoints (greater than U+10FFFF) are not ignored, and can be overridden since &quot;UCA_Version&quot; 22.</p> <p>* Fully ignorable characters were ignored, and would not interrupt contractions with &quot;UCA_Version&quot; 9 and 11.</p> <p>* Treatment of ignorables after variables and some behaviors were changed at &quot;UCA_Version&quot; 9.</p> <p>* Characters regarded as CJK unified ideographs (cf. &quot;overrideCJK&quot;) depend on &quot;UCA_Version&quot;.</p> <p>* Many hangul jamo are assigned at &quot;UCA_Version&quot; 20, that will affect &quot;hangul_terminator&quot;.</p> </dd> 
<dt>alternate</dt> 
<dd>-- see 3.2.2 Alternate Weighting, version 8 of UTS #10 <p>For backward compatibility, &quot;alternate&quot; (old name) can be used as an alias for &quot;variable&quot;.</p> </dd> 
<dt>backwards</dt> 
<dd>-- see 3.4 Backward Accents, UTS #10.  <pre>     backwards =&gt; $levelNumber or \@levelNumbers
    </pre> <p>Weights in reverse order; ex. level 2 (diacritic ordering) in French. If omitted (or $levelNumber is &quot;undef&quot; or &quot;\@levelNumbers&quot; is &quot;[]&quot;), forwards at all the levels.</p> </dd> 
<dt>entry</dt> 
<dd>-- see 5 Tailoring; 9.1 Allkeys File Format, UTS #10. <p>If the same character (or a sequence of characters) exists in the collation element table through &quot;table&quot;, mapping to collation elements is overridden. If it does not exist, the mapping is defined additionally.</p>  <pre>    entry =&gt; &lt;&lt;'ENTRY', # for DUCET v4.0.0 (allkeys-4.0.0.txt)
0063 0068 ; [.0E6A.0020.0002.0063] # ch
0043 0068 ; [.0E6A.0020.0007.0043] # Ch
0043 0048 ; [.0E6A.0020.0008.0043] # CH
006C 006C ; [.0F4C.0020.0002.006C] # ll
004C 006C ; [.0F4C.0020.0007.004C] # Ll
004C 004C ; [.0F4C.0020.0008.004C] # LL
00F1      ; [.0F7B.0020.0002.00F1] # n-tilde
006E 0303 ; [.0F7B.0020.0002.00F1] # n-tilde
00D1      ; [.0F7B.0020.0008.00D1] # N-tilde
004E 0303 ; [.0F7B.0020.0008.00D1] # N-tilde
ENTRY
    entry =&gt; &lt;&lt;'ENTRY', # for DUCET v4.0.0 (allkeys-4.0.0.txt)
00E6 ; [.0E33.0020.0002.00E6][.0E8B.0020.0002.00E6] # ae ligature as &lt;a&gt;&lt;e&gt;
00C6 ; [.0E33.0020.0008.00C6][.0E8B.0020.0008.00C6] # AE ligature as &lt;A&gt;&lt;E&gt;
ENTRY
    </pre> <p><b>NOTE:</b> The code point in the UCA file format (before ';') <b>must</b> be a Unicode code point (defined as hexadecimal), but not a native code point. So 0063 must always denote &quot;U+0063&quot;, but not a character of &quot;\x63&quot;.</p> <p>Weighting may vary depending on collation element table. So ensure the weights defined in &quot;entry&quot; will be consistent with those in the collation element table loaded via &quot;table&quot;.</p> <p>In DUCET v4.0.0, primary weight of &quot;C&quot; is 0E60 and that of &quot;D&quot; is &quot;0E6D&quot;. So setting primary weight of &quot;CH&quot; to &quot;0E6A&quot; (as a value between 0E60 and &quot;0E6D&quot;) makes ordering as &quot;C &lt; CH &lt; D&quot;. Exactly speaking DUCET already has some characters between &quot;C&quot; and &quot;D&quot;: &quot;small capital C&quot; (&quot;U+1D04&quot;) with primary weight 0E64, &quot;c-hook/C-hook&quot; (&quot;U+0188/U+0187&quot;) with 0E65, and &quot;c-curl&quot; (&quot;U+0255&quot;) with 0E69. Then primary weight &quot;0E6A&quot; for &quot;CH&quot; makes &quot;CH&quot; ordered between &quot;c-curl&quot; and &quot;D&quot;.</p> </dd> 
<dt>hangul_terminator</dt> 
<dd>-- see 7.1.4 Trailing Weights, UTS #10. <p>If a true value is given (non-zero but should be positive), it will be added as a terminator primary weight to the end of every standard Hangul syllable. Secondary and any higher weights for terminator are set to zero. If the value is false or &quot;hangul_terminator&quot; key does not exist, insertion of terminator weights will not be performed.</p> <p>Boundaries of Hangul syllables are determined according to conjoining Jamo behavior in <i>the Unicode Standard</i> and <i>HangulSyllableType.txt</i>.</p> <p><b>Implementation Note:</b> (1) For expansion mapping (Unicode character mapped to a sequence of collation elements), a terminator will not be added between collation elements, even if Hangul syllable boundary exists there. Addition of terminator is restricted to the next position to the last collation element.</p> <p>(2) Non-conjoining Hangul letters (Compatibility Jamo, halfwidth Jamo, and enclosed letters) are not automatically terminated with a terminator primary weight. These characters may need terminator included in a collation element table beforehand.</p> </dd> 
<dt>highestFFFF</dt> 
<dd>-- see 2.4 Tailored noncharacter weights, UTS #35 (LDML) Part 5: Collation. <p>If the parameter is made true, &quot;U+FFFF&quot; has a highest primary weight. When a boolean of &quot;$coll-&gt;ge($str, &quot;abc&quot;)&quot; and &quot;$coll-&gt;le($str, &quot;abc\x{FFFF}&quot;)&quot; is true, it is expected that $str begins with &quot;abc&quot;, or another primary equivalent. $str may be &quot;abcd&quot;, &quot;abc012&quot;, but should not include &quot;U+FFFF&quot; such as &quot;abc\x{FFFF}xyz&quot;.</p> <p>&quot;$coll-&gt;le($str, &quot;abc\x{FFFF}&quot;)&quot; works like &quot;$coll-&gt;lt($str, &quot;abd&quot;)&quot; almost, but the latter has a problem that you should know which letter is next to &quot;c&quot;. For a certain language where &quot;ch&quot; as the next letter, &quot;abch&quot; is greater than &quot;abc\x{FFFF}&quot;, but less than &quot;abd&quot;.</p> <p>Note: This is equivalent to &quot;(entry =&gt; 'FFFF ; [.FFFE.0020.0005.FFFF]')&quot;. Any other character than &quot;U+FFFF&quot; can be tailored by &quot;entry&quot;.</p> </dd> 
<dt>identical</dt> 
<dd>-- see A.3 Deterministic Comparison, UTS #10. <p>By default, strings whose weights are equal should be equal, even though their code points are not equal. Completely ignorable characters are ignored.</p> <p>If the parameter is made true, a final, tie-breaking level is used. If no difference of weights is found after the comparison through all the level specified by &quot;level&quot;, the comparison with code points will be performed. For the tie-breaking comparison, the sort key has code points of the original string appended. Completely ignorable characters are not ignored.</p> <p>If &quot;preprocess&quot; and/or &quot;normalization&quot; is applied, the code points of the string after them (in NFD by default) are used.</p> </dd> 
<dt>ignoreChar</dt> 
 
<dt>ignoreName</dt> 
<dd>-- see 3.6 Variable Weighting, UTS #10. <p>Makes the entry in the table completely ignorable; i.e. as if the weights were zero at all level.</p> <p>Through &quot;ignoreChar&quot;, any character matching &quot;qr/$ignoreChar/&quot; will be ignored. Through &quot;ignoreName&quot;, any character whose name (given in the &quot;table&quot; file as a comment) matches &quot;qr/$ignoreName/&quot; will be ignored.</p> <p>E.g. when 'a' and 'e' are ignorable, 'element' is equal to 'lament' (or 'lmnt').</p> </dd> 
<dt>ignore_level2</dt> 
<dd>-- see 5.1 Parametric Tailoring, UTS #10. <p>By default, case-sensitive comparison (that is level 3 difference) won't ignore accents (that is level 2 difference).</p> <p>If the parameter is made true, accents (and other primary ignorable characters) are ignored, even though cases are taken into account.</p> <p><b>NOTE</b>: &quot;level&quot; should be 3 or greater.</p> </dd> 
<dt>katakana_before_hiragana</dt> 
<dd>-- see 7.2 Tertiary Weight Table, UTS #10. <p>By default, hiragana is before katakana. If the parameter is made true, this is reversed.</p> <p><b>NOTE</b>: This parameter simplemindedly assumes that any hiragana/katakana distinctions must occur in level 3, and their weights at level 3 must be same as those mentioned in 7.3.1, UTS #10. If you define your collation elements which violate this requirement, this parameter does not work validly.</p> </dd> 
<dt>level</dt> 
<dd>-- see 4.3 Form Sort Key, UTS #10. <p>Set the maximum level. Any higher levels than the specified one are ignored.</p>  <pre>  Level 1: alphabetic ordering
  Level 2: diacritic ordering
  Level 3: case ordering
  Level 4: tie-breaking (e.g. in the case when variable is 'shifted')
  ex.level =&gt; 2,
    </pre> <p>If omitted, the maximum is the 4th.</p> <p><b>NOTE:</b> The DUCET includes weights over 0xFFFF at the 4th level. But this module only uses weights within 0xFFFF. When &quot;variable&quot; is 'blanked' or 'non-ignorable' (other than 'shifted' and 'shift-trimmed'), the level 4 may be unreliable.</p> <p>See also &quot;identical&quot;.</p> </dd> 
<dt>long_contraction</dt> 
<dd>-- see 3.8.2 Well-Formedness of the DUCET, 4.2 Produce Array, UTS #10. <p>If the parameter is made true, for a contraction with three or more characters (here nicknamed &quot;long contraction&quot;), initial substrings will be handled. For example, a contraction ABC, where A is a starter, and B and C are non-starters (character with non-zero combining character class), will be detected even if there is not AB as a contraction.</p> <p><b>Default:</b> Usually false. If &quot;UCA_Version&quot; is 22 or 24, and the value of &quot;long_contraction&quot; is not specified in new(), a true value is set implicitly. This is a workaround to pass Conformance Tests for Unicode 6.0.0 and 6.1.0.</p> <p>change() handles &quot;long_contraction&quot; explicitly only. If &quot;long_contraction&quot; is not specified in change(), even though &quot;UCA_Version&quot; is changed, &quot;long_contraction&quot; will not be changed.</p> <p><b>Limitation:</b> Scanning non-starters is one-way (no back tracking). If AB is found but not ABC is not found, other long contraction where the first character is A and the second is not B may not be found.</p> <p>Under &quot;(normalization =&gt; undef)&quot;, detection step of discontiguous contractions will be skipped.</p> <p><b>Note:</b> The following contractions in DUCET are not considered in steps S2.1.1 to S2.1.3, where they are discontiguous.</p>  <pre>    0FB2 0F71 0F80 (TIBETAN VOWEL SIGN VOCALIC RR)
    0FB3 0F71 0F80 (TIBETAN VOWEL SIGN VOCALIC LL)
    </pre> <p>For example &quot;TIBETAN VOWEL SIGN VOCALIC RR&quot; with &quot;COMBINING TILDE OVERLAY&quot; (&quot;U+0344&quot;) is &quot;0FB2 0344 0F71 0F80&quot; in NFD. In this case &quot;0FB2 0F80&quot; (&quot;TIBETAN VOWEL SIGN VOCALIC R&quot;) is detected, instead of &quot;0FB2 0F71 0F80&quot;. Inserted 0344 makes &quot;0FB2 0F71 0F80&quot; discontiguous and lack of contraction &quot;0FB2 0F71&quot; prohibits &quot;0FB2 0F71 0F80&quot; from being detected.</p> </dd> 
<dt>minimalFFFE</dt> 
<dd>-- see 1.1.1 U+FFFE, UTS #35 (LDML) Part 5: Collation. <p>If the parameter is made true, &quot;U+FFFE&quot; has a minimal primary weight. The comparison between &quot;$a1\x{FFFE}$a2&quot; and &quot;$b1\x{FFFE}$b2&quot; first compares $a1 and $b1 at level 1, and then $a2 and $b2 at level 1, as followed.</p>  <pre>        &quot;ab\x{FFFE}a&quot;
        &quot;Ab\x{FFFE}a&quot;
        &quot;ab\x{FFFE}c&quot;
        &quot;Ab\x{FFFE}c&quot;
        &quot;ab\x{FFFE}xyz&quot;
        &quot;abc\x{FFFE}def&quot;
        &quot;abc\x{FFFE}xYz&quot;
        &quot;aBc\x{FFFE}xyz&quot;
        &quot;abcX\x{FFFE}def&quot;
        &quot;abcx\x{FFFE}xyz&quot;
        &quot;b\x{FFFE}aaa&quot;
        &quot;bbb\x{FFFE}a&quot;
    </pre> <p>Note: This is equivalent to &quot;(entry =&gt; 'FFFE ; [.0001.0020.0005.FFFE]')&quot;. Any other character than &quot;U+FFFE&quot; can be tailored by &quot;entry&quot;.</p> </dd> 
<dt>normalization</dt> 
<dd>-- see 4.1 Normalize, UTS #10. <p>If specified, strings are normalized before preparation of sort keys (the normalization is executed after preprocess).</p> <p>A form name Unicode::Normalize::normalize() accepts will be applied as $normalization_form. Acceptable names include 'NFD', 'NFC', 'NFKD', and 'NFKC'. See Unicode::Normalize::normalize() for detail. If omitted, 'NFD' is used.</p> <p>&quot;normalization&quot; is performed after &quot;preprocess&quot; (if defined).</p> <p>Furthermore, special values, &quot;undef&quot; and &quot;prenormalized&quot;, can be used, though they are not concerned with Unicode::Normalize::normalize().</p> <p>If &quot;undef&quot; (not a string &quot;undef&quot;) is passed explicitly as the value for this key, any normalization is not carried out (this may make tailoring easier if any normalization is not desired). Under &quot;(normalization =&gt; undef)&quot;, only contiguous contractions are resolved; e.g. even if &quot;A-ring&quot; (and &quot;A-ring-cedilla&quot;) is ordered after &quot;Z&quot;, &quot;A-cedilla-ring&quot; would be primary equal to &quot;A&quot;. In this point, &quot;(normalization =&gt; undef, preprocess =&gt; sub { NFD(shift) })&quot; <b>is not</b> equivalent to &quot;(normalization =&gt; 'NFD')&quot;.</p> <p>In the case of &quot;(normalization =&gt; &quot;prenormalized&quot;)&quot;, any normalization is not performed, but discontiguous contractions with combining characters are performed. Therefore &quot;(normalization =&gt; 'prenormalized', preprocess =&gt; sub { NFD(shift) })&quot; <b>is</b> equivalent to &quot;(normalization =&gt; 'NFD')&quot;. If source strings are finely prenormalized, &quot;(normalization =&gt; 'prenormalized')&quot; may save time for normalization.</p> <p>Except &quot;(normalization =&gt; undef)&quot;, <b>Unicode::Normalize</b> is required (see also <b>CAVEAT</b>).</p> </dd> 
<dt>overrideCJK</dt> 
<dd>-- see 7.1 Derived Collation Elements, UTS #10. <p>By default, CJK unified ideographs are ordered in Unicode codepoint order, but those in the CJK Unified Ideographs block are less than those in the CJK Unified Ideographs Extension A etc.</p>  <pre>    In the CJK Unified Ideographs block:
    U+4E00..U+9FA5 if UCA_Version is 8, 9 or 11.
    U+4E00..U+9FBB if UCA_Version is 14 or 16.
    U+4E00..U+9FC3 if UCA_Version is 18.
    U+4E00..U+9FCB if UCA_Version is 20 or 22.
    U+4E00..U+9FCC if UCA_Version is 24 to 30.
    U+4E00..U+9FD5 if UCA_Version is 32 or 34.
    U+4E00..U+9FEA if UCA_Version is 36.
    U+4E00..U+9FEF if UCA_Version is 38, 40 or 41.
    U+4E00..U+9FFC if UCA_Version is 43.
    In the CJK Unified Ideographs Extension blocks:
    Ext.A (U+3400..U+4DB5)   if UCA_Version is  8 to 41.
    Ext.A (U+3400..U+4DBF)   if UCA_Version is 43.
    Ext.B (U+20000..U+2A6D6) if UCA_Version is  8 to 41.
    Ext.B (U+20000..U+2A6DD) if UCA_Version is 43.
    Ext.C (U+2A700..U+2B734) if UCA_Version is 20 or later.
    Ext.D (U+2B740..U+2B81D) if UCA_Version is 22 or later.
    Ext.E (U+2B820..U+2CEA1) if UCA_Version is 32 or later.
    Ext.F (U+2CEB0..U+2EBE0) if UCA_Version is 36 or later.
    Ext.G (U+30000..U+3134A) if UCA_Version is 43.
    </pre> <p>Through &quot;overrideCJK&quot;, ordering of CJK unified ideographs (including extensions) can be overridden.</p> <p>ex. CJK unified ideographs in the JIS code point order.</p>  <pre>  overrideCJK =&gt; sub {
      my $u = shift;             # get a Unicode codepoint
      my $b = pack('n', $u);     # to UTF-16BE
      my $s = your_unicode_to_sjis_converter($b); # convert
      my $n = unpack('n', $s);   # convert sjis to short
      [ $n, 0x20, 0x2, $u ];     # return the collation element
  },
    </pre> <p>The return value may be an arrayref of 1st to 4th weights as shown above. The return value may be an integer as the primary weight as shown below. If &quot;undef&quot; is returned, the default derived collation element will be used.</p>  <pre>  overrideCJK =&gt; sub {
      my $u = shift;             # get a Unicode codepoint
      my $b = pack('n', $u);     # to UTF-16BE
      my $s = your_unicode_to_sjis_converter($b); # convert
      my $n = unpack('n', $s);   # convert sjis to short
      return $n;                 # return the primary weight
  },
    </pre> <p>The return value may be a list containing zero or more of an arrayref, an integer, or &quot;undef&quot;.</p> <p>ex. ignores all CJK unified ideographs.</p>  <pre>  overrideCJK =&gt; sub {()}, # CODEREF returning empty list
   # where -&gt;eq(&quot;Pe\x{4E00}rl&quot;, &quot;Perl&quot;) is true
   # as U+4E00 is a CJK unified ideograph and to be ignorable.
    </pre> <p>If a false value (including &quot;undef&quot;) is passed, &quot;overrideCJK&quot; has no effect. &quot;$Collator-&gt;change(overrideCJK =&gt; 0)&quot; resets the old one.</p> <p>But assignment of weight for CJK unified ideographs in &quot;table&quot; or &quot;entry&quot; is still valid. If &quot;undef&quot; is passed explicitly as the value for this key, weights for CJK unified ideographs are treated as undefined. However when &quot;UCA_Version&quot; &gt; 8, &quot;(overrideCJK =&gt; undef)&quot; has no special meaning.</p> <p><b>Note:</b> In addition to them, 12 CJK compatibility ideographs (&quot;U+FA0E&quot;, &quot;U+FA0F&quot;, &quot;U+FA11&quot;, &quot;U+FA13&quot;, &quot;U+FA14&quot;, &quot;U+FA1F&quot;, &quot;U+FA21&quot;, &quot;U+FA23&quot;, &quot;U+FA24&quot;, &quot;U+FA27&quot;, &quot;U+FA28&quot;, &quot;U+FA29&quot;) are also treated as CJK unified ideographs. But they can't be overridden via &quot;overrideCJK&quot; when you use DUCET, as the table includes weights for them. &quot;table&quot; or &quot;entry&quot; has priority over &quot;overrideCJK&quot;.</p> </dd> 
<dt>overrideHangul</dt> 
<dd>-- see 7.1 Derived Collation Elements, UTS #10. <p>By default, Hangul syllables are decomposed into Hangul Jamo, even if &quot;(normalization =&gt; undef)&quot;. But the mapping of Hangul syllables may be overridden.</p> <p>This parameter works like &quot;overrideCJK&quot;, so see there for examples.</p> <p>If you want to override the mapping of Hangul syllables, NFD and NFKD are not appropriate, since NFD and NFKD will decompose Hangul syllables before overriding. FCD may decompose Hangul syllables as the case may be.</p> <p>If a false value (but not &quot;undef&quot;) is passed, &quot;overrideHangul&quot; has no effect. &quot;$Collator-&gt;change(overrideHangul =&gt; 0)&quot; resets the old one.</p> <p>If &quot;undef&quot; is passed explicitly as the value for this key, weight for Hangul syllables is treated as undefined without decomposition into Hangul Jamo. But definition of weight for Hangul syllables in &quot;table&quot; or &quot;entry&quot; is still valid.</p> </dd> 
<dt>overrideOut</dt> 
<dd>-- see 7.1.1 Handling Ill-Formed Code Unit Sequences, UTS #10. <p>Perl seems to allow out-of-range values (greater than 0x10FFFF). By default, out-of-range values are replaced with &quot;U+FFFD&quot; (REPLACEMENT CHARACTER) when &quot;UCA_Version&quot; &gt;= 22, or ignored when &quot;UCA_Version&quot; &lt;= 20.</p> <p>When &quot;UCA_Version&quot; &gt;= 22, the weights of out-of-range values can be overridden. Though &quot;table&quot; or &quot;entry&quot; are available for them, out-of-range values are too many.</p> <p>&quot;overrideOut&quot; can perform it algorithmically. This parameter works like &quot;overrideCJK&quot;, so see there for examples.</p> <p>ex. ignores all out-of-range values.</p>  <pre>  overrideOut =&gt; sub {()}, # CODEREF returning empty list
    </pre> <p>If a false value (including &quot;undef&quot;) is passed, &quot;overrideOut&quot; has no effect. &quot;$Collator-&gt;change(overrideOut =&gt; 0)&quot; resets the old one.</p> <p><b>NOTE ABOUT U+FFFD:</b></p> <p>UCA recommends that out-of-range values should not be ignored for security reasons. Say, &quot;pe\x{110000}rl&quot; should not be equal to &quot;perl&quot;. However, &quot;U+FFFD&quot; is wrongly mapped to a variable collation element in DUCET for Unicode 6.0.0 to 6.2.0, that means out-of-range values will be ignored when &quot;variable&quot; isn't &quot;Non-ignorable&quot;.</p> <p>The mapping of &quot;U+FFFD&quot; is corrected in Unicode 6.3.0. see &lt;http://www.unicode.org/reports/tr10/tr10-28.html#Trailing_Weights&gt; (7.1.4 Trailing Weights). Such a correction is reproduced by this.</p>  <pre>  overrideOut =&gt; sub { 0xFFFD }, # CODEREF returning a very large integer
    </pre> <p>This workaround is unnecessary since Unicode 6.3.0.</p> </dd> 
<dt>preprocess</dt> 
<dd>-- see 5.4 Preprocessing, UTS #10. <p>If specified, the coderef is used to preprocess each string before the formation of sort keys.</p> <p>ex. dropping English articles, such as &quot;a&quot; or &quot;the&quot;. Then, &quot;the pen&quot; is before &quot;a pencil&quot;.</p>  <pre>     preprocess =&gt; sub {
           my $str = shift;
           $str =~ s/\b(?:an?|the)\s+//gi;
           return $str;
        },
    </pre> <p>&quot;preprocess&quot; is performed before &quot;normalization&quot; (if defined).</p> <p>ex. decoding strings in a legacy encoding such as shift-jis:</p>  <pre>    $sjis_collator = Unicode::Collate-&gt;new(
        preprocess =&gt; \&amp;your_shiftjis_to_unicode_decoder,
    );
    @result = $sjis_collator-&gt;sort(@shiftjis_strings);
    </pre> <p><b>Note:</b> Strings returned from the coderef will be interpreted according to Perl's Unicode support. See perlunicode, perluniintro, perlunitut, perlunifaq, utf8.</p> </dd> 
<dt>rearrange</dt> 
<dd>-- see 3.5 Rearrangement, UTS #10. <p>Characters that are not coded in logical order and to be rearranged. If &quot;UCA_Version&quot; is equal to or less than 11, default is:</p>  <pre>    rearrange =&gt; [ 0x0E40..0x0E44, 0x0EC0..0x0EC4 ],
    </pre> <p>If you want to disallow any rearrangement, pass &quot;undef&quot; or &quot;[]&quot; (a reference to empty list) as the value for this key.</p> <p>If &quot;UCA_Version&quot; is equal to or greater than 14, default is &quot;[]&quot; (i.e. no rearrangement).</p> <p><b>According to the version 9 of UCA, this parameter shall not be used;</b> <b>but it is not warned at present.</b></p> </dd> 
<dt>rewrite</dt> 
<dd>If specified, the coderef is used to rewrite lines in &quot;table&quot; or &quot;entry&quot;. The coderef will get each line, and then should return a rewritten line according to the UCA file format. If the coderef returns an empty line, the line will be skipped. <p>e.g. any primary ignorable characters into tertiary ignorable:</p>  <pre>    rewrite =&gt; sub {
        my $line = shift;
        $line =~ s/\[\.0000\..{4}\..{4}\./[.0000.0000.0000./g;
        return $line;
    },
    </pre> <p>This example shows rewriting weights. &quot;rewrite&quot; is allowed to affect code points, weights, and the name.</p> <p><b>NOTE</b>: &quot;table&quot; is available to use another table file; preparing a modified table once would be more efficient than rewriting lines on reading an unmodified table every time.</p> </dd> 
<dt>suppress</dt> 
<dd>-- see 3.12 Special-Purpose Commands, UTS #35 (LDML) Part 5: Collation. <p>Contractions beginning with the specified characters are suppressed, even if those contractions are defined in &quot;table&quot;.</p> <p>An example for Russian and some languages using the Cyrillic script:</p>  <pre>    suppress =&gt; [0x0400..0x0417, 0x041A..0x0437, 0x043A..0x045F],
    </pre> <p>where 0x0400 stands for &quot;U+0400&quot;, CYRILLIC CAPITAL LETTER IE WITH GRAVE.</p> <p><b>NOTE</b>: Contractions via &quot;entry&quot; will not be suppressed.</p> </dd> 
<dt>table</dt> 
<dd>-- see 3.8 Default Unicode Collation Element Table, UTS #10. <p>You can use another collation element table if desired.</p> <p>The table file should locate in the <i>Unicode/Collate</i> directory on @INC. Say, if the filename is <i>Foo.txt</i>, the table file is searched as <i>Unicode/Collate/Foo.txt</i> in @INC.</p> <p>By default, <i>allkeys.txt</i> (as the filename of DUCET) is used. If you will prepare your own table file, any name other than <i>allkeys.txt</i> may be better to avoid namespace conflict.</p> <p><b>NOTE</b>: When XSUB is used, the DUCET is compiled on building this module, and it may save time at the run time. Explicit saying &quot;(table =&gt; 'allkeys.txt')&quot;, or using another table, or using &quot;ignoreChar&quot;, &quot;ignoreName&quot;, &quot;undefChar&quot;, &quot;undefName&quot; or &quot;rewrite&quot; will prevent this module from using the compiled DUCET.</p> <p>If &quot;undef&quot; is passed explicitly as the value for this key, no file is read (but you can define collation elements via &quot;entry&quot;).</p> <p>A typical way to define a collation element table without any file of table:</p>  <pre>   $onlyABC = Unicode::Collate-&gt;new(
       table =&gt; undef,
       entry =&gt; &lt;&lt; 'ENTRIES',
0061 ; [.0101.0020.0002.0061] # LATIN SMALL LETTER A
0041 ; [.0101.0020.0008.0041] # LATIN CAPITAL LETTER A
0062 ; [.0102.0020.0002.0062] # LATIN SMALL LETTER B
0042 ; [.0102.0020.0008.0042] # LATIN CAPITAL LETTER B
0063 ; [.0103.0020.0002.0063] # LATIN SMALL LETTER C
0043 ; [.0103.0020.0008.0043] # LATIN CAPITAL LETTER C
ENTRIES
    );
    </pre> <p>If &quot;ignoreName&quot; or &quot;undefName&quot; is used, character names should be specified as a comment (following &quot;#&quot;) on each line.</p> </dd> 
<dt>undefChar</dt> 
 
<dt>undefName</dt> 
<dd>-- see 6.3.3 Reducing the Repertoire, UTS #10. <p>Undefines the collation element as if it were unassigned in the &quot;table&quot;. This reduces the size of the table. If an unassigned character appears in the string to be collated, the sort key is made from its codepoint as a single-character collation element, as it is greater than any other assigned collation elements (in the codepoint order among the unassigned characters). But, it'd be better to ignore characters unfamiliar to you and maybe never used.</p> <p>Through &quot;undefChar&quot;, any character matching &quot;qr/$undefChar/&quot; will be undefined. Through &quot;undefName&quot;, any character whose name (given in the &quot;table&quot; file as a comment) matches &quot;qr/$undefName/&quot; will be undefined.</p> <p>ex. Collation weights for beyond-BMP characters are not stored in object:</p>  <pre>    undefChar =&gt; qr/[^\0-\x{fffd}]/,
    </pre> </dd> 
<dt>upper_before_lower</dt> 
<dd>-- see 6.6 Case Comparisons, UTS #10. <p>By default, lowercase is before uppercase. If the parameter is made true, this is reversed.</p> <p><b>NOTE</b>: This parameter simplemindedly assumes that any lowercase/uppercase distinctions must occur in level 3, and their weights at level 3 must be same as those mentioned in 7.3.1, UTS #10. If you define your collation elements which differs from this requirement, this parameter doesn't work validly.</p> </dd> 
<dt>variable</dt> 
<dd>-- see 3.6 Variable Weighting, UTS #10. <p>This key allows for variable weighting of variable collation elements, which are marked with an ASTERISK in the table (NOTE: Many punctuation marks and symbols are variable in <i>allkeys.txt</i>).</p>  <pre>   variable =&gt; 'blanked', 'non-ignorable', 'shifted', or 'shift-trimmed'.
    </pre> <p>These names are case-insensitive. By default (if specification is omitted), 'shifted' is adopted.</p>  <pre>   'Blanked'        Variable elements are made ignorable at levels 1 through 3;
                    considered at the 4th level.
   'Non-Ignorable'  Variable elements are not reset to ignorable.
   'Shifted'        Variable elements are made ignorable at levels 1 through 3
                    their level 4 weight is replaced by the old level 1 weight.
                    Level 4 weight for Non-Variable elements is 0xFFFF.
   'Shift-Trimmed'  Same as 'shifted', but all FFFF's at the 4th level
                    are trimmed.
    </pre> </dd>
</dl> <h3>Methods for Collation</h3>
<dl> 
<dt>&quot;@sorted = $Collator-&gt;sort(@not_sorted)&quot;</dt> 
<dd>Sorts a list of strings.</dd> 
<dt>&quot;$result = $Collator-&gt;cmp($a, $b)&quot;</dt> 
<dd>Returns 1 (when $a is greater than $b) or 0 (when $a is equal to $b) or -1 (when $a is less than $b).</dd> 
<dt>&quot;$result = $Collator-&gt;eq($a, $b)&quot;</dt> 
 
<dt>&quot;$result = $Collator-&gt;ne($a, $b)&quot;</dt> 
 
<dt>&quot;$result = $Collator-&gt;lt($a, $b)&quot;</dt> 
 
<dt>&quot;$result = $Collator-&gt;le($a, $b)&quot;</dt> 
 
<dt>&quot;$result = $Collator-&gt;gt($a, $b)&quot;</dt> 
 
<dt>&quot;$result = $Collator-&gt;ge($a, $b)&quot;</dt> 
<dd>They works like the same name operators as theirs.  <pre>   eq : whether $a is equal to $b.
   ne : whether $a is not equal to $b.
   lt : whether $a is less than $b.
   le : whether $a is less than $b or equal to $b.
   gt : whether $a is greater than $b.
   ge : whether $a is greater than $b or equal to $b.
    </pre> </dd> 
<dt>&quot;$sortKey = $Collator-&gt;getSortKey($string)&quot;</dt> 
<dd>-- see 4.3 Form Sort Key, UTS #10. <p>Returns a sort key.</p> <p>You compare the sort keys using a binary comparison and get the result of the comparison of the strings using UCA.</p>  <pre>   $Collator-&gt;getSortKey($a) cmp $Collator-&gt;getSortKey($b)
      is equivalent to
   $Collator-&gt;cmp($a, $b)
    </pre> </dd> 
<dt>&quot;$sortKeyForm = $Collator-&gt;viewSortKey($string)&quot;</dt> 
<dd>Converts a sorting key into its representation form. If &quot;UCA_Version&quot; is 8, the output is slightly different.  <pre>   use Unicode::Collate;
   my $c = Unicode::Collate-&gt;new();
   print $c-&gt;viewSortKey(&quot;Perl&quot;),&quot;\n&quot;;
   # output:
   # [0B67 0A65 0B7F 0B03 | 0020 0020 0020 0020 | 0008 0002 0002 0002 | FFFF FFFF FFFF FFFF]
   #  Level 1               Level 2               Level 3               Level 4
    </pre> </dd>
</dl> <h3>Methods for Searching</h3>
<p>The &quot;match&quot;, &quot;gmatch&quot;, &quot;subst&quot;, &quot;gsubst&quot; methods work like &quot;m//&quot;, &quot;m//g&quot;, &quot;s///&quot;, &quot;s///g&quot;, respectively, but they are not aware of any pattern, but only a literal substring.</p>
<p><b>DISCLAIMER:</b> If &quot;preprocess&quot; or &quot;normalization&quot; parameter is true for $Collator, calling these methods (&quot;index&quot;, &quot;match&quot;, &quot;gmatch&quot;, &quot;subst&quot;, &quot;gsubst&quot;) is croaked, as the position and the length might differ from those on the specified string.</p>
<p>&quot;rearrange&quot; and &quot;hangul_terminator&quot; parameters are neglected. &quot;katakana_before_hiragana&quot; and &quot;upper_before_lower&quot; don't affect matching and searching, as it doesn't matter whether greater or less.</p>
<dl> 
<dt>&quot;$position = $Collator-&gt;index($string, $substring[, $position])&quot;</dt> 
 
<dt>&quot;($position, $length) = $Collator-&gt;index($string, $substring[, $position])&quot;</dt> 
<dd>If $substring matches a part of $string, returns the position of the first occurrence of the matching part in scalar context; in list context, returns a two-element list of the position and the length of the matching part. <p>If $substring does not match any part of $string, returns -1 in scalar context and an empty list in list context.</p> <p>e.g. when the content of $str is &quot;&quot;Ich mu&quot;ß&quot; studieren Perl.&quot;&quot;, you say the following where $sub is &quot;&quot;M&quot;ü&quot;SS&quot;&quot;,</p>  <pre>  my $Collator = Unicode::Collate-&gt;new( normalization =&gt; undef, level =&gt; 1 );
                                     # (normalization =&gt; undef) is REQUIRED.
  my $match;
  if (my($pos,$len) = $Collator-&gt;index($str, $sub)) {
      $match = substr($str, $pos, $len);
  }
    </pre> <p>and get &quot;&quot;mu&quot;ß&quot;&quot;&quot; in $match, since &quot;&quot;mu&quot;ß&quot;&quot;&quot; is primary equal to &quot;&quot;M&quot;ü&quot;SS&quot;&quot;.</p> </dd> 
<dt>&quot;$match_ref = $Collator-&gt;match($string, $substring)&quot;</dt> 
 
<dt>&quot;($match) = $Collator-&gt;match($string, $substring)&quot;</dt> 
<dd>If $substring matches a part of $string, in scalar context, returns <b>a reference to</b> the first occurrence of the matching part ($match_ref is always true if matches, since every reference is <b>true</b>); in list context, returns the first occurrence of the matching part. <p>If $substring does not match any part of $string, returns &quot;undef&quot; in scalar context and an empty list in list context.</p> <p>e.g.</p>  <pre>    if ($match_ref = $Collator-&gt;match($str, $sub)) { # scalar context
        print &quot;matches [$$match_ref].\n&quot;;
    } else {
        print &quot;doesn't match.\n&quot;;
    }
     or
    if (($match) = $Collator-&gt;match($str, $sub)) { # list context
        print &quot;matches [$match].\n&quot;;
    } else {
        print &quot;doesn't match.\n&quot;;
    }
    </pre> </dd> 
<dt>&quot;@match = $Collator-&gt;gmatch($string, $substring)&quot;</dt> 
<dd>If $substring matches a part of $string, returns all the matching parts (or matching count in scalar context). <p>If $substring does not match any part of $string, returns an empty list.</p> </dd> 
<dt>&quot;$count = $Collator-&gt;subst($string, $substring, $replacement)&quot;</dt> 
<dd>If $substring matches a part of $string, the first occurrence of the matching part is replaced by $replacement ($string is modified) and $count (always equals to 1) is returned. <p>$replacement can be a &quot;CODEREF&quot;, taking the matching part as an argument, and returning a string to replace the matching part (a bit similar to &quot;s/(..)/$coderef-&gt;($1)/e&quot;).</p> </dd> 
<dt>&quot;$count = $Collator-&gt;gsubst($string, $substring, $replacement)&quot;</dt> 
<dd>If $substring matches a part of $string, all the occurrences of the matching part are replaced by $replacement ($string is modified) and $count is returned. <p>$replacement can be a &quot;CODEREF&quot;, taking the matching part as an argument, and returning a string to replace the matching part (a bit similar to &quot;s/(..)/$coderef-&gt;($1)/eg&quot;).</p> <p>e.g.</p>  <pre>  my $Collator = Unicode::Collate-&gt;new( normalization =&gt; undef, level =&gt; 1 );
                                     # (normalization =&gt; undef) is REQUIRED.
  my $str = &quot;Camel donkey zebra came\x{301}l CAMEL horse cam\0e\0l...&quot;;
  $Collator-&gt;gsubst($str, &quot;camel&quot;, sub { &quot;&lt;b&gt;$_[0]&lt;/b&gt;&quot; });
  # now $str is &quot;&lt;b&gt;Camel&lt;/b&gt; donkey zebra &lt;b&gt;came\x{301}l&lt;/b&gt; &lt;b&gt;CAMEL&lt;/b&gt; horse &lt;b&gt;cam\0e\0l&lt;/b&gt;...&quot;;
  # i.e., all the camels are made bold-faced.
   Examples: levels and ignore_level2 - what does camel match?
  ---------------------------------------------------------------------------
   level  ignore_level2  |  camel  Camel  came\x{301}l  c-a-m-e-l  cam\0e\0l
  -----------------------|---------------------------------------------------
     1        false      |   yes    yes      yes          yes        yes
     2        false      |   yes    yes      no           yes        yes
     3        false      |   yes    no       no           yes        yes
     4        false      |   yes    no       no           no         yes
  -----------------------|---------------------------------------------------
     1        true       |   yes    yes      yes          yes        yes
     2        true       |   yes    yes      yes          yes        yes
     3        true       |   yes    no       yes          yes        yes
     4        true       |   yes    no       yes          no         yes
  ---------------------------------------------------------------------------
   note: if variable =&gt; non-ignorable, camel doesn't match c-a-m-e-l
         at any level.
    </pre> </dd>
</dl> <h3>Other Methods</h3>
<dl> 
<dt>&quot;%old_tailoring = $Collator-&gt;change(%new_tailoring)&quot;</dt> 
 
<dt>&quot;$modified_collator = $Collator-&gt;change(%new_tailoring)&quot;</dt> 
<dd>Changes the value of specified keys and returns the changed part.  <pre>    $Collator = Unicode::Collate-&gt;new(level =&gt; 4);
    $Collator-&gt;eq(&quot;perl&quot;, &quot;PERL&quot;); # false
    %old = $Collator-&gt;change(level =&gt; 2); # returns (level =&gt; 4).
    $Collator-&gt;eq(&quot;perl&quot;, &quot;PERL&quot;); # true
    $Collator-&gt;change(%old); # returns (level =&gt; 2).
    $Collator-&gt;eq(&quot;perl&quot;, &quot;PERL&quot;); # false
    </pre> <p>Not all &quot;(key,value)&quot;s are allowed to be changed. See also @Unicode::Collate::ChangeOK and @Unicode::Collate::ChangeNG.</p> <p>In the scalar context, returns the modified collator (but it is <b>not</b> a clone from the original).</p>  <pre>    $Collator-&gt;change(level =&gt; 2)-&gt;eq(&quot;perl&quot;, &quot;PERL&quot;); # true
    $Collator-&gt;eq(&quot;perl&quot;, &quot;PERL&quot;); # true; now max level is 2nd.
    $Collator-&gt;change(level =&gt; 4)-&gt;eq(&quot;perl&quot;, &quot;PERL&quot;); # false
    </pre> </dd> 
<dt>&quot;$version = $Collator-&gt;version()&quot;</dt> 
<dd>Returns the version number (a string) of the Unicode Standard which the &quot;table&quot; file used by the collator object is based on. If the table does not include a version line (starting with @version), returns &quot;unknown&quot;.</dd> 
<dt>UCA_Version()</dt> 
<dd>Returns the revision number of UTS #10 this module consults, that should correspond with the DUCET incorporated.</dd> 
<dt>Base_Unicode_Version()</dt> 
<dd>Returns the version number of UTS #10 this module consults, that should correspond with the DUCET incorporated.</dd>
</dl> <h2>EXPORT</h2>
<p>No method will be exported.</p> <h2>INSTALL</h2>
<p>Though this module can be used without any &quot;table&quot; file, to use this module easily, it is recommended to install a table file in the UCA format, by copying it under the directory &lt;a place in @INC&gt;/Unicode/Collate.</p>
<p>The most preferable one is &quot;The Default Unicode Collation Element Table&quot; (aka DUCET), available from the Unicode Consortium's website:</p>

<pre>   http://www.unicode.org/Public/UCA/
   http://www.unicode.org/Public/UCA/latest/allkeys.txt
   (latest version)
</pre>
<p>If DUCET is not installed, it is recommended to copy the file from http://www.unicode.org/Public/UCA/latest/allkeys.txt to &lt;a place in @INC&gt;/Unicode/Collate/allkeys.txt manually.</p> <h2>CAVEATS</h2>
<dl> 
<dt>Normalization</dt> 
<dd>Use of the &quot;normalization&quot; parameter requires the <b>Unicode::Normalize</b> module (see Unicode::Normalize). <p>If you need not it (say, in the case when you need not handle any combining characters), assign &quot;(normalization =&gt; undef)&quot; explicitly.</p> <p>-- see 6.5 Avoiding Normalization, UTS #10.</p> </dd> 
<dt>Conformance Test</dt> 
<dd>The Conformance Test for the UCA is available under &lt;http://www.unicode.org/Public/UCA/&gt;. <p>For <i>CollationTest_SHIFTED.txt</i>, a collator via &quot;Unicode::Collate-&gt;new( )&quot; should be used; for <i>CollationTest_NON_IGNORABLE.txt</i>, a collator via &quot;Unicode::Collate-&gt;new(variable =&gt; &quot;non-ignorable&quot;, level =&gt; 3)&quot;.</p> <p>If &quot;UCA_Version&quot; is 26 or later, the &quot;identical&quot; level is preferred; &quot;Unicode::Collate-&gt;new(identical =&gt; 1)&quot; and &quot;Unicode::Collate-&gt;new(identical =&gt; 1,&quot; &quot;variable =&gt; &quot;non-ignorable&quot;, level =&gt; 3)&quot; should be used.</p> <p><b>Unicode::Normalize is required to try The Conformance Test.</b></p> <p><b>EBCDIC-SUPPORT IS EXPERIMENTAL.</b></p> </dd>
</dl> <h2>AUTHOR, COPYRIGHT AND LICENSE</h2>
<p>The Unicode::Collate module for perl was written by SADAHIRO Tomoyuki, &lt;SADAHIRO@cpan.org&gt;. This module is Copyright(C) 2001-2021, SADAHIRO Tomoyuki. Japan. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The file Unicode/Collate/allkeys.txt was copied verbatim from &lt;http://www.unicode.org/Public/UCA/13.0.0/allkeys.txt&gt;. For this file, Copyright (c) 2020 Unicode, Inc.; distributed under the Terms of Use in &lt;http://www.unicode.org/terms_of_use.html&gt;</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Unicode Collation Algorithm - UTS #10</dt> 
<dd>&lt;http://www.unicode.org/reports/tr10/&gt;</dd> 
<dt>The Default Unicode Collation Element Table (DUCET)</dt> 
<dd>&lt;http://www.unicode.org/Public/UCA/latest/allkeys.txt&gt;</dd> 
<dt>The conformance test for the UCA</dt> 
<dd>&lt;http://www.unicode.org/Public/UCA/latest/CollationTest.html&gt; <p>&lt;http://www.unicode.org/Public/UCA/latest/CollationTest.zip&gt;</p> </dd> 
<dt>Hangul Syllable Type</dt> 
<dd>&lt;http://www.unicode.org/Public/UNIDATA/HangulSyllableType.txt&gt;</dd> 
<dt>Unicode Normalization Forms - UAX #15</dt> 
<dd>&lt;http://www.unicode.org/reports/tr15/&gt;</dd> 
<dt>Unicode Locale Data Markup Language (LDML) - UTS #35</dt> 
<dd>&lt;http://www.unicode.org/reports/tr35/&gt;</dd>
</dl>
