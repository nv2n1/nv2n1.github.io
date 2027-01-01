---
title: "hunspell(5)"
name: "hunspell"
section: "5"
letter: "h"
url: "/docs/linux/man/5-hunspell/"
description: "hunspell – format of Hunspell dictionaries and affix files"
---

<p>hunspell – format of Hunspell dictionaries and affix files</p> <h2>DESCRIPTION</h2>
<p><i><a href="/docs/linux/man/1-hunspell/">Hunspell</a></i>(1) requires two files to define the way a language is being spell-checked: a dictionary file containing words and applicable flags, and an affix file that specifies how these flags control spell checking. The personal dictionary file is an optional third file.</p>
 <h2>Dictionary file</h2>
<p>A dictionary file (*.dic) contains a list of words, one per line. The first line of a dictionary (except personal dictionaries) contains the approximate word count (for optimal hash memory size). Each word may optionally be followed by a slash (&quot;/&quot;) and one or more flags, which represent the word's attributes (for example, affixes).</p>
<p>Note: Dictionary words can also contain slashes if escaped as &quot;\/&quot;.</p>
<p>It is worth adding not only individual words but also word pairs to the dictionary, to get correct suggestions for common misspellings that are missing a space, as in the following example for the bad &quot;alot&quot; and &quot;inspite&quot; (see also &quot;REP&quot; and the &quot;ph:&quot; field for correct suggestions for common misspellings):</p>

 <pre>3
word
a lot
in spite</pre> <h2>Personal dictionary file</h2>
<p>Personal dictionaries are simple word lists. An asterisk in the first character position marks the entry as forbidden. A second word separated by a slash sets the affixation.</p>

 <pre>foo
Foo/Simpson
*bar</pre> <p>In this example, &quot;foo&quot; and &quot;Foo&quot; are personal words, plus Foo will be recognized with affixes of Simpson (Foo's etc.) and bar is a forbidden word.</p>
 <h2>Short example</h2>
<p>Dictionary file:</p>
 <pre>3
hello
try/B
work/AB</pre> <p>The flags B and A specify attributes of these words.</p>
<p>Affix file:</p>

 <pre>SET UTF-8
TRY esianrtolcdugmphbyfvkwzESIANRTOLCDUGMPHBYFVKWZ'
REP 2
REP f ph
REP ph f
PFX A Y 1
PFX A 0 re .
SFX B Y 2
SFX B 0 ed [^y]
SFX B y ied y</pre> <p>In the affix file, prefix A and suffix B have been defined. Flag A defines a `re-' prefix. Class B defines two `-ed' suffixes. First B suffix can be added to a word if the last character of the word isn't `y'. Second suffix can be added to the words terminated with an `y'.</p>
<p>All accepted words with this dictionary and affix combination are: &quot;hello&quot;, &quot;try&quot;, &quot;tried&quot;, &quot;work&quot;, &quot;worked&quot;, &quot;rework&quot;, &quot;reworked&quot;.</p>
 <h2>AFFIX FILE GENERAL OPTIONS</h2>
<p>Hunspell source distribution contains more than 80 examples for option usage.</p>

<dl> 
<dt>SET encoding</dt> 
<dd>Set character encoding of words and morphemes in affix and dictionary files. Possible values: UTF-8, ISO8859-1 - ISO8859-10, ISO8859-13 - ISO8859-15, KOI8-R, KOI8-U, cp1251, ISCII-DEVANAGARI.</dd>
</dl>
 <pre>SET UTF-8</pre> <dl> 
<dt>FLAG value</dt> 
<dd>Set flag type. Default type is the extended ASCII (8-bit) character. `UTF-8' parameter sets UTF-8 encoded Unicode character flags. The `long' value sets the double extended ASCII character flag type; the `num' value sets the decimal number flag type. Decimal flags are numbered from 1 to 65000 and are separated by commas in flag fields.</dd>
</dl>
 <pre>FLAG long</pre> <dl> 
<dt>COMPLEXPREFIXES</dt> 
<dd>Set twofold prefix stripping (but single suffix stripping), e.g. for morphologically complex languages with a right-to-left writing system.  </dd> 
<dt>LANG langcode</dt> 
<dd>Set language code for language-specific functions of Hunspell. Use it to activate special casing of Azeri (LANG az), Turkish (LANG tr) and Crimean Tatar (LANG crh), and the non-generalized syllable-counting compounding rules of Hungarian (LANG hu).  </dd> 
<dt>IGNORE characters</dt> 
<dd>Set characters to ignore in dictionary words, affixes and input words. Useful for optional characters such as Arabic (harakat) or Hebrew (niqqud) diacritical marks (see the tests/ignore.* test dictionary in the Hunspell distribution).  </dd> 
<dt>AF number_of_flag_vector_aliases</dt> 
 
<dt>AF flag_vector</dt> 
<dd>Hunspell can substitute affix flag sets with ordinal numbers in affix rules (alias compression, see makealias tool). First example with alias compression:</dd>
</dl>
 <pre>3
hello
try/1
work/2</pre> <p>AF definitions in the affix file:</p>
 <pre>AF 2
AF A
AF AB</pre> <p>It is equivalent to the following dic file:</p>
 <pre>3
hello
try/A
work/AB</pre> <p>See also tests/alias* examples of the source distribution.</p>
<p>Note I: If the affix file contains the FLAG parameter, define it before the AF definitions.</p>
<p>Note II: Use the makealias utility in the Hunspell distribution to compress aff and dic files.</p>
<dl> 
<dt>AM number_of_morphological_aliases</dt> 
 
<dt>AM morphological_fields</dt> 
<dd>Hunspell can also substitute morphological data with ordinal numbers in affix rules (alias compression). See tests/alias* examples.</dd>
</dl> <h2>AFFIX FILE OPTIONS FOR SUGGESTION</h2>
<p>Suggestion parameters can optimize Hunspell's default n-gram (similarity search through the dictionary words based on common 1-, 2-, 3-, and 4-character sequences), character-swap and deletion suggestions. REP is recommended for fixing typical and especially bad language-specific spelling errors, because REP suggestions have the highest priority in the suggestion list. PHONE is for languages whose orthography is not pronunciation-based.</p>
<p>For short common misspellings, it's important to use the ph: field (see later) to give the best suggestions.</p>
<dl> 
<dt>KEY characters_separated_by_vertical_line_optionally</dt> 
<dd>Hunspell searches for and suggests words in which a single character has been replaced by a neighbouring KEY character. Non-neighbouring characters in the KEY string are separated by vertical line characters. Suggested KEY parameters for QWERTY and Dvorak keyboard layouts:</dd>
</dl>
 <pre>KEY qwertyuiop|asdfghjkl|zxcvbnm
KEY pyfgcrl|aeouidhtns|qjkxbmwvz</pre> <p>Using the first QWERTY layout, Hunspell suggests &quot;nude&quot; and &quot;node&quot; for &quot;*nide&quot;. A character may have more neighbors, too:</p>
 <pre>KEY qwertzuop|yxcvbnm|qaw|say|wse|dsx|sy|edr|fdc|dx|rft|gfv|fc|tgz|hgb|gv|zhu|jhn|hb|uji|kjm|jn|iko|lkm</pre> <dl> 
<dt>TRY characters</dt> 
<dd>Hunspell can suggest correct word forms when they differ from the bad input word by one TRY character. The parameter of TRY is case-sensitive.</dd> 
<dt>NOSUGGEST flag</dt> 
<dd>Words flagged with NOSUGGEST are not suggested (but are still accepted when typed correctly). Proposed for vulgar and obscene words (see also SUBSTANDARD).</dd> 
<dt>MAXCPDSUGS num</dt> 
<dd>Set the maximum number of suggested compound words generated by compound rules. The number of suggested compound words from the same 1-character-distance type may exceed this.</dd> 
<dt>MAXNGRAMSUGS num</dt> 
<dd>Set the maximum number of n-gram suggestions. A value of 0 switches off n-gram suggestions (see also MAXDIFF).</dd> 
<dt>MAXDIFF [0-10]</dt> 
<dd>Set the similarity factor for the n-gram based suggestions (5 = default value; 0 = fewer n-gram suggestions, but min. 1; 10 = MAXNGRAMSUGS n-gram suggestions).</dd> 
<dt>ONLYMAXDIFF</dt> 
<dd>Remove all bad n-gram suggestions (default mode keeps one, see MAXDIFF).</dd> 
<dt>NOSPLITSUGS</dt> 
<dd>Disable word suggestions with spaces.</dd> 
<dt>SUGSWITHDOTS</dt> 
<dd>Add dot(s) to suggestions, if input word terminates in dot(s). (Not for LibreOffice dictionaries, because LibreOffice has an automatic dot expansion mechanism.)</dd> 
<dt>REP number_of_replacement_definitions</dt> 
 
<dt>REP what replacement</dt> 
<dd>This table specifies modifications to try first. The first REP line is the header of the table, followed by one or more REP data lines. With this table, Hunspell can suggest correct forms for typical spelling mistakes where the incorrect form differs by more than one letter from the correct form (see also &quot;ph:&quot;). The search string supports the regex boundary anchors (^ and $). For example, a possible English replacement table definition to handle misspelled consonants:</dd>
</dl>
 <pre>REP 5
REP f ph
REP ph f
REP tion$ shun
REP ^cooccurr co-occurr
REP ^alot$ a_lot</pre> <p>Note I: It's very useful to define replacements for the most typical one-character mistakes, too: with REP you can add higher priority to a subset of the TRY suggestions (suggestion list begins with the REP suggestions).</p>
<p>Note II: To suggest separated words, specify spaces as underscores:</p>

 <pre>REP 1
REP onetwothree one_two_three</pre> <p>Note III: The replacement table can be used for stricter compound word checking with the CHECKCOMPOUNDREP option.</p>

<dl> 
<dt>MAP number_of_map_definitions</dt> 
 
<dt>MAP string_of_related_chars_or_parenthesized_character_sequences</dt> 
<dd>We can define language-dependent information on characters and character sequences that should be considered related (i.e. nearer than other chars not in the set) in the affix file (.aff) by a map table. With this table, Hunspell can suggest the right forms for words, which incorrectly choose the wrong letter or letter groups from a related set more than once in a word (see REP). <p>For example, a possible mapping could be for the German umlauted ü versus the regular u; the word Frühstück really should be written with umlauted u's and not regular ones.</p> </dd>
</dl>
 <pre>MAP 1
MAP uü</pre> <p>Use parenthesized groups for character sequences (eg. for composed Unicode characters):</p>
 <pre>MAP 3
MAP ß(ss)  (character sequence)
MAP ﬁ(fi)  (&quot;fi&quot; compatibility characters for Unicode fi ligature)
MAP (ọ́)o   (composed Unicode character: ó with bottom dot)</pre> <dl> 
<dt>PHONE number_of_phone_definitions</dt> 
 
<dt>PHONE what replacement</dt> 
<dd>PHONE uses a table-driven phonetic transcription algorithm borrowed from Aspell. It is useful for languages whose orthography is not pronunciation-based. You can add a full alphabet conversion and other rules for converting special letter sequences. For detailed documentation see http://aspell.net/man-html/Phonetic-Code.html. Note: Multibyte UTF-8 characters do not yet work with bracket expressions. Dash range expressions still operate on single bytes, not UTF-8 characters.</dd> 
<dt>WARN flag</dt> 
<dd>This flag is for rare words, which are also often spelling mistakes, see option -r of command line Hunspell and FORBIDWARN.</dd> 
<dt>FORBIDWARN</dt> 
<dd>Words with flag WARN aren't accepted by the spell checker using this parameter.</dd>
</dl> <h2>OPTIONS FOR COMPOUNDING</h2>
<dl> 
<dt>BREAK number_of_break_definitions</dt> 
 
<dt>BREAK character_or_character_sequence</dt> 
<dd>Define new break points for splitting words and checking word parts separately. Use ^ and $ to delete characters at the start and end of the word. Rationale: useful for compounding with joining characters or strings (for example, the hyphen in English and German or the hyphen and n-dash in Hungarian). Dashes are often bad break points for tokenization, because compounds with dashes may also contain invalid parts. With BREAK, Hunspell can check both sides of these compounds, breaking the words at dashes and n-dashes:</dd>
</dl>
 <pre>BREAK 2
BREAK -
BREAK <b>--</b>    # n-dash</pre> <p>Breaks are recursive, so foo-bar, bar-foo and foo-foo<b>--</b>bar-bar would all be valid compounds. Note: The default word break of Hunspell is equivalent to the following BREAK definition:</p>
 <pre>BREAK 3
BREAK -
BREAK ^-
BREAK -$</pre> <p>With this BREAK definition, Hunspell doesn't accept the &quot;-word&quot; and &quot;word-&quot; forms:</p>
 <pre>BREAK 1
BREAK -</pre> <p>Switching off the default values:</p>
 <pre>BREAK 0</pre> <p>Note II: COMPOUNDRULE is better for handling dashes and other compound joining characters or character strings. Use BREAK if you want to check words with dashes or other joining characters and there is no time or ability to describe precise compound rules with COMPOUNDRULE (COMPOUNDRULE only handles the suffixation of the last word part of a compound word).</p>
<p>Note III: For command-line spell checking of words with extra characters, set the WORDCHARS parameter: WORDCHARS -<b>--</b> (see the tests/break.* example).</p>
<dl> 
<dt>COMPOUNDRULE number_of_compound_definitions</dt> 
 
<dt>COMPOUNDRULE compound_pattern</dt> 
<dd>Define custom compound patterns with a regex-like syntax. The first COMPOUNDRULE line is a header containing the number of following COMPOUNDRULE definitions. Compound patterns consist of compound flags, parentheses, and `*' or `?' meta-characters. A flag followed by `*' matches a word sequence of 0 or more words flagged with this compound flag. A flag followed by `?' matches 0 or 1 words flagged with this compound flag. See the tests/compound*.* examples. <p>Note: the en_US dictionary of OpenOffice.org uses COMPOUNDRULE for ordinal number recognition (1st, 2nd, 11th, 12th, 22nd, 112th, 1000122nd, etc.).</p> <p>Note II: With long and numerical flag types, use only parenthesized flags: (1500)*(2000)?</p> <p>Note III: COMPOUNDRULE flags work completely independently of the compounding mechanisms using COMPOUNDFLAG, COMPOUNDBEGIN, etc. (Use these flags on different word entries.)</p>  </dd> 
<dt>COMPOUNDMIN num</dt> 
<dd>Minimum length of words used for compounding. Default value is 3 letters.  </dd> 
<dt>MAXCPDSUGS num</dt> 
<dd>Max Compound Suggestions. Use 0 to disable suggesting from compounds. Default value is unlimited.  </dd> 
<dt>COMPOUNDFLAG flag</dt> 
<dd>Words flagged with COMPOUNDFLAG may appear in compound words (except when the word is shorter than COMPOUNDMIN). Affixes with COMPOUNDFLAG also permit compounding of affixed words.</dd> 
<dt>COMPOUNDBEGIN flag</dt> 
<dd>Words flagged with COMPOUNDBEGIN (or with a flagged affix) may be first elements in compound words.</dd> 
<dt>COMPOUNDLAST flag</dt> 
<dd>Words flagged with COMPOUNDLAST (or with a flagged affix) may be last elements in compound words.</dd> 
<dt>COMPOUNDMIDDLE flag</dt> 
<dd>Words flagged with COMPOUNDMIDDLE (or with a flagged affix) may be middle elements in compound words.</dd> 
<dt>ONLYINCOMPOUND flag</dt> 
<dd>Suffixes flagged with ONLYINCOMPOUND may only appear inside compounds (Fuge-elements in German, fogemorphemes in Swedish). The ONLYINCOMPOUND flag also works on words (see tests/onlyincompound.*). Note: also useful to flag compounding parts which are not correct as a word on their own.</dd> 
<dt>COMPOUNDPERMITFLAG flag</dt> 
<dd>Prefixes are allowed at the beginning of compounds, suffixes are allowed at the end of compounds by default. Affixes with COMPOUNDPERMITFLAG may be inside of compounds.</dd> 
<dt>COMPOUNDFORBIDFLAG flag</dt> 
<dd>Suffixes with this flag forbid compounding of the affixed word. Dictionary words with this flag are removed from the beginning and middle of compound words, overriding the effect of COMPOUNDPERMITFLAG.</dd> 
<dt>COMPOUNDMORESUFFIXES</dt> 
<dd>Allow twofold suffixes within compounds.</dd> 
<dt>COMPOUNDROOT flag</dt> 
<dd>The COMPOUNDROOT flag marks compounds in the dictionary (currently only used in the Hungarian language-specific code).</dd> 
<dt>COMPOUNDWORDMAX number</dt> 
<dd>Set maximum word count in a compound word. (Default is unlimited.)</dd> 
<dt>CHECKCOMPOUNDDUP</dt> 
<dd>Forbid word duplication in compounds (e.g. foofoo).</dd> 
<dt>CHECKCOMPOUNDREP</dt> 
<dd>Forbid compounding, if the (usually bad) compound word may be a non-compound word with a REP fault. Useful for languages with `compound friendly' orthography.</dd> 
<dt>CHECKCOMPOUNDCASE</dt> 
<dd>Forbid upper case characters at word boundaries in compounds.</dd> 
<dt>CHECKCOMPOUNDTRIPLE</dt> 
<dd>Forbid compounding, if compound word contains triple repeating letters (e.g. foo|ox or xo|oof). Bug: missing multi-byte character support in UTF-8 encoding (works only for 7-bit ASCII characters).</dd> 
<dt>SIMPLIFIEDTRIPLE</dt> 
<dd>Allow simplified 2-letter forms of the compounds forbidden by CHECKCOMPOUNDTRIPLE. It's useful for Swedish and Norwegian (and for the old German orthography: Schiff|fahrt -&gt; Schiffahrt).</dd> 
<dt>CHECKCOMPOUNDPATTERN number_of_checkcompoundpattern_definitions</dt> 
 
<dt>CHECKCOMPOUNDPATTERN endchars[/flag] beginchars[/flag] [replacement]</dt> 
<dd>Forbid compounding, if the first word in the compound ends with endchars, and next word begins with beginchars and (optionally) they have the requested flags. The optional replacement parameter allows simplified compound form. <p>The special &quot;endchars&quot; pattern 0 (zero) limits the rule to the unmodified stems (stems and stems with zero affixes):</p> </dd>
</dl>
 <pre>CHECKCOMPOUNDPATTERN 0/x /y</pre> <p>Note: COMPOUNDMIN doesn't work correctly with the compound word alternation, so it may need to set COMPOUNDMIN to lower value.</p>
<dl> 
<dt>FORCEUCASE flag</dt> 
<dd>If the last word part of a compound has the FORCEUCASE flag, it forces capitalization of the whole compound word. E.g. the Dutch word &quot;straat&quot; (street) with the FORCEUCASE flag will be allowed only in capitalized compound forms, according to the Dutch spelling rules for proper names.</dd> 
<dt>COMPOUNDSYLLABLE max_syllable vowels</dt> 
<dd>Needed for special compounding rules in Hungarian. The first parameter is the maximum syllable count permitted in a compound when the number of words in the compound exceeds COMPOUNDWORDMAX. The second parameter is the list of vowels (used for counting syllables).</dd> 
<dt>SYLLABLENUM flags</dt> 
<dd>Needed for special compounding rules in Hungarian.</dd>
</dl> <h2>AFFIX FILE OPTIONS FOR AFFIX CREATION</h2>
<dl> 
<dt>PFX flag cross_product number</dt> 
 
<dt>PFX flag stripping prefix [condition [morphological_fields...]]</dt> 
 
<dt>SFX flag cross_product number</dt> 
 
<dt>SFX flag stripping suffix [condition [morphological_fields...]]</dt> 
<dd>An affix is either a prefix or a suffix attached to root words to form other words. Affix classes can be defined with an arbitrary number of affix rules. Affix classes are identified by affix flags. The first line of an affix class definition is the header. The fields of an affix class header: <p>(0) Option name (PFX or SFX)</p> <p>(1) Flag (name of the affix class)</p> <p>(2) Cross product (permission to combine prefixes and suffixes). Possible values: Y (yes) or N (no)</p> <p>(3) Line count of the following rules.</p> <p>Fields of an affix rules:</p> <p>(0) Option name</p> <p>(1) Flag</p> <p>(2) stripping characters from beginning (at prefix rules) or end (at suffix rules) of the word</p> <p>(3) affix (optionally with flags of continuation classes, separated by a slash)</p> <p>(4) condition.</p> <p>Zero stripping or affix is indicated by zero. A zero condition is indicated by a dot. The condition is a simplified, regular-expression-like pattern that must be met before the affix can be applied. (A dot matches an arbitrary character. Characters in brackets match any character from the bracketed subset. A dash has no special meaning, but a circumflex (^) immediately after the opening bracket inverts the character set.)</p> <p>(5) Optional morphological fields separated by spaces or tabs.</p>  </dd>
</dl> <h2>AFFIX FILE OTHER OPTIONS</h2>
<dl> 
<dt>CIRCUMFIX flag</dt> 
<dd>An affix flagged with CIRCUMFIX may be applied to a word only when the word also has a prefix with CIRCUMFIX, and vice versa (see the circumfix.* test files in the source distribution).</dd> 
<dt>FORBIDDENWORD flag</dt> 
<dd>This flag marks a forbidden word form. Because affixed forms are also forbidden, we can subtract a subset from the set of accepted affixed and compound words. Note: useful for forbidding erroneous words generated by the compounding mechanism.</dd> 
<dt>FULLSTRIP</dt> 
<dd>With FULLSTRIP, affix rules can strip the full word, not only all but one character, before adding the affixes (see the fullstrip.* test files in the source distribution). Note: even without FULLSTRIP, conditions may match the full word length.</dd> 
<dt>KEEPCASE flag</dt> 
<dd>Forbid uppercased and capitalized forms of words flagged with KEEPCASE. Useful for special orthographies (measurements and currency often keep their case even in uppercased texts) and writing systems (e.g. keeping the lower case of IPA characters). Also useful for words that would otherwise be erroneously written in the wrong case. <p>Note: With CHECKSHARPS declaration, words with sharp s and KEEPCASE flag may be capitalized and uppercased, but uppercased forms of these words may not contain sharp s, only SS. See germancompounding example in the tests directory of the Hunspell distribution.</p>  </dd> 
<dt>ICONV number_of_ICONV_definitions</dt> 
 
<dt>ICONV pattern pattern2</dt> 
<dd>Define input conversion table. Use underscore '_' to represent the last character of the string. For e.g. if you need to change &lt;200D&gt; to &lt;FFF0&gt; only if it appears at the end of the word, then ... <p>ICONV &lt;200D&gt;_ &lt;FFF0&gt;</p> <p>Note: useful to convert one type of quote to another one, or change ligature.</p> </dd> 
<dt>OCONV number_of_OCONV_definitions</dt> 
 
<dt>OCONV pattern pattern2</dt> 
<dd>Define output conversion table.</dd> 
<dt>LEMMA_PRESENT flag</dt> 
<dd>Deprecated. Use &quot;st:&quot; field instead of LEMMA_PRESENT.</dd> 
<dt>NEEDAFFIX flag</dt> 
<dd>This flag marks virtual stems in the dictionary: words only valid when affixed (except when the dictionary word has a homonym or a zero affix). NEEDAFFIX also works with prefixes and prefix + suffix combinations (see tests/needaffix5.*).</dd> 
<dt>PSEUDOROOT flag</dt> 
<dd>Deprecated. (Former name of the NEEDAFFIX option.)</dd> 
<dt>SUBSTANDARD flag</dt> 
<dd>The SUBSTANDARD flag marks affix rules and dictionary words (allomorphs) that are not used in morphological generation, and root words to be removed from suggestions. See also NOSUGGEST.</dd> 
<dt>WORDCHARS characters</dt> 
<dd>WORDCHARS extends the tokenizer of the Hunspell command-line interface with additional word characters. For example, the dot, dash, n-dash, digits, and percent sign are word characters in Hungarian.</dd> 
<dt>CHECKSHARPS</dt> 
<dd>SS letter pair in uppercased (German) words may be upper case sharp s (ß). Hunspell can handle this special casing with the CHECKSHARPS declaration (see also KEEPCASE flag and tests/germancompounding example) in both spelling and suggestion.  </dd>
</dl> <h2>Morphological analysis</h2>
<p>Hunspell's dictionary items and affix rules may have optional space or tabulator separated morphological description fields, started with 3-character (two letters and a colon) field IDs:</p>

 <pre> word/flags po:noun is:nom</pre> <p>Example: We define a simple resource with morphological informations, a derivative suffix (ds:) and a part of speech category (po:):</p>
<p>Affix file:</p>

 <pre> SFX X Y 1
 SFX X 0 able . ds:able</pre> <p>Dictionary file:</p>

 <pre> drink/X po:verb</pre> <p>Test file:</p>

 <pre> drink
 drinkable</pre> <p>Test:</p>

 <pre> $ analyze test.aff test.dic test.txt
 &gt; drink
 analyze(drink) = po:verb
 stem(drink) = po:verb
 &gt; drinkable
 analyze(drinkable) = po:verb ds:able
 stem(drinkable) = drinkable</pre> <p>You can see in the example, that the analyzer concatenates the morphological fields in <i>item and arrangement</i> style.</p>
 <h2>Optional data fields</h2>
<p>Default morphological and other IDs (used in suggestion, stemming and morphological generation):</p>
<dl> 
<dt>ph:</dt> 
<dd>Alternative transliteration for better suggestions, i.e. for misspellings related to the special orthography and pronunciation of the word. This is the best way to handle common misspellings, so it is worth adding a ph: field to the most affected few thousand dictionary words (or word pairs etc.) to get correct suggestions for their misspellings.  <p>For example:</p>  </dd>
</dl>
 <pre>Wednesday ph:wendsay ph:wensday
Marseille ph:maarsayl</pre> <p>Hunspell adds all ph: transliterations to the inner REP table, so it will always suggest the correct word for the specified misspellings with the highest priority.</p>
<p>The previous example is equivalent to the following REP definition:</p>

 <pre>REP 6
REP wendsay Wednesday
REP Wendsay Wednesday
REP wensday Wednesday
REP Wensday Wednesday
REP maarsayl Marseille
REP Maarsayl Marseille</pre> <p>The asterisk at the end of the ph: pattern means stripping the terminating character both from the pattern and the word in the associated REP rule:</p>

 <pre>pretty ph:prity*</pre> <p>will result</p>

 <pre>REP 1
REP prit prett</pre> <p>REP rule, resulting in the following correct suggestions:</p>

 <pre>*prity -&gt; pretty
*pritier -&gt; prettier
*pritiest -&gt; prettiest</pre> <p>Moreover, ph: fields can handle suggestions with more than two words, also different suggestions for the same misspelling:</p>
 <pre>do not know ph:dunno
don't know ph:dunno</pre> <p>results</p>

 <pre>*dunno -&gt; do not know, don't know</pre> <p>Note: if available, ph: is used in n-gram similarity, too.</p>
<p>The ASCII arrow &quot;-&gt;&quot; in a ph: pattern means a REP rule (see REP), creating an arbitrary replacement rule associated with the dictionary item:</p>
 <pre>happy/B ph:hepy ph:hepi-&gt;happi</pre> <p>results</p>

 <pre>*hepy -&gt; happy
*hepiest -&gt; happiest</pre> <dl> 
<dt>st:</dt> 
<dd>Stem. Optional: the default stem is the dictionary item in morphological analysis. The stem field is useful for virtual stems (dictionary words with the NEEDAFFIX flag) and for morphological exceptions, in place of new single-use morphological rules.</dd>
</dl>
 <pre>feet  st:foot  is:plural
mice  st:mouse is:plural
teeth st:tooth is:plural</pre> <p>Word forms with multiple stems need multiple dictionary items:</p>

 <pre>lay po:verb st:lie is:past_2
lay po:verb is:present
lay po:noun</pre> <dl> 
<dt>al:</dt> 
<dd>Allomorph(s). A dictionary item is the stem of its allomorphs. Morphological generation needs stem, allomorph and affix fields.</dd>
</dl>
 <pre>sing al:sang al:sung
sang st:sing
sung st:sing</pre> <dl> 
<dt>po:</dt> 
<dd>Part of speech category.</dd> 
<dt>ds:</dt> 
<dd>Derivational suffix(es). Stemming doesn't remove derivational suffixes. Morphological generation depends on the order of the suffix fields. <p>In affix rules:</p>  </dd>
</dl>
 <pre>SFX Y Y 1
SFX Y 0 ly . ds:ly_adj</pre> <p>In the dictionary:</p>

 <pre>ably st:able ds:ly_adj
able al:ably</pre> <dl> 
<dt>is:</dt> 
<dd>Inflectional suffix(es). All inflectional suffixes are removed by stemming. Morphological generation depends on the order of the suffix fields.  </dd>
</dl>
 <pre>feet st:foot is:plural</pre> <dl> 
<dt>ts:</dt> 
<dd>Terminal suffix(es). Terminal suffix fields are inflectional suffix fields &quot;removed&quot; by additional (not terminal) suffixes. <p>Useful for zero morphemes and affixes removed by splitting rules.</p>  </dd>
</dl>
 <pre>work/D ts:present</pre> 

 <pre>SFX D Y 2
SFX D   0 ed . is:past_1
SFX D   0 ed . is:past_2</pre> <p>Typical example of the terminal suffix is the zero morpheme of the nominative case.</p>

<dl> 
<dt>sp:</dt> 
<dd>Surface prefix. Temporary solution for adding prefixes to the stems and generated word forms. See tests/morph.* example.  </dd> 
<dt>pa:</dt> 
<dd>Parts of the compound words. Output fields of morphological analysis for stemming.</dd> 
<dt>dp:</dt> 
<dd>Planned: derivational prefix.</dd> 
<dt>ip:</dt> 
<dd>Planned: inflectional prefix.</dd> 
<dt>tp:</dt> 
<dd>Planned: terminal prefix.  </dd>
</dl> <h2>Twofold suffix stripping</h2>
<p>Ispell's original algorithm strips only one suffix. Hunspell can strip an additional one (or an extra prefix in COMPLEXPREFIXES mode).</p>
<p>Twofold suffix stripping is a significant improvement in handling the immense number of suffixes that characterize agglutinative languages.</p>
<p>A second `s' suffix (affix class Y) will be the continuation class of the suffix `able' in the following example:</p>

 <pre> SFX Y Y 1
 SFX Y 0 s .
 SFX X Y 1
 SFX X 0 able/Y .</pre> <p>Dictionary file:</p>

 <pre> drink/X</pre> <p>Test file:</p>

 <pre> drink
 drinkable
 drinkables</pre> <p>Test:</p>

 <pre> $ hunspell -m -d test &lt;test.txt
 drink st:drink
 drinkable st:drink fl:X
 drinkables st:drink fl:X fl:Y</pre> <p>In theory, twofold suffix stripping requires only the square root of the number of suffix rules compared with a one-level Hunspell implementation. In practice, this is what made it possible to elaborate the Hungarian inflectional morphology with twofold suffix stripping.</p>
 <h2>Extended affix classes</h2>
<p>Hunspell can handle more than 65000 affix classes. There are three new syntaxes for specifying flags in affix and dictionary files.</p>
<p><i>FLAG long</i> command sets 2-character flags:</p>

 <pre>  FLAG long
  SFX Y1 Y 1
  SFX Y1 0 s 1</pre> <p>Dictionary record with the Y1, Z3, F? flags:</p>

 <pre>  foo/Y1Z3F?</pre> <p><i>FLAG num</i> command sets numerical flags separated by comma:</p>

 <pre>  FLAG num
  SFX 65000 Y 1
  SFX 65000 0 s 1</pre> <p>Dictionary example:</p>

 <pre>  foo/65000,12,2756</pre> <p>The third one is the Unicode character flags.</p>
 <h2>Homonyms</h2>
<p>Hunspell's dictionary can contain repeating elements that are homonyms:</p>

 <pre> work/A    po:verb
 work/B    po:noun</pre> <p>An affix file:</p>

 <pre> SFX A Y 1
 SFX A 0 s . sf:sg3
 SFX B Y 1
 SFX B 0 s . is:plur</pre> <p>Test file:</p>

 <pre> works</pre> <p>Test:</p>

 <pre> $ hunspell -d test -m &lt;testwords
 work st:work po:verb is:sg3
 work st:work po:noun is:plur</pre> <p>This feature also gives a way to forbid illegal prefix/suffix combinations.</p>
 <h2>Prefix--suffix dependencies</h2>
<p>An interesting side-effect of multi-step stripping is that the appropriate treatment of circumfixes now comes for free. For instance, in Hungarian, superlatives are formed by simultaneous prefixation of <i>leg-</i> and suffixation of <i>-bb</i> to the adjective base. A problem with the one-level architecture is that there is no way to render lexical licensing of particular prefixes and suffixes interdependent, and therefore incorrect forms are recognized as valid, i.e. *<i>legvén</i> = <i>leg</i> + <i>vén</i> `old'. Until the introduction of clusters, a special treatment of the superlative had to be hardwired in the earlier <b>HunSpell</b> code. This may have been legitimate for a single case, but in fact prefix--suffix dependences are ubiquitous in category-changing derivational patterns (cf. English <i>payable</i>, <i>non-payable</i> but <i>*non-pay</i> or <i>drinkable</i>, <i>undrinkable</i> but <i>*undrink</i>). In simple words, here, the prefix <i>un-</i> is legitimate only if the base <i>drink</i> is suffixed with <i>-able</i>. If both these patters are handled by on-line affix rules and affix rules are checked against the base only, there is no way to express this dependency and the system will necessarily over- or undergenerate.</p>
<p>In the next example, suffix class R has a prefix `continuation' class (class P).</p>

 <pre>PFX P Y 1
PFX P   0 un . [prefix_un]+
SFX S Y 1
SFX S   0 s . +PL
SFX Q Y 1
SFX Q   0 s . +3SGV
SFX R Y 1
SFX R   0 able/PS . +DER_V_ADJ_ABLE</pre> <p>Dictionary:</p>

 <pre>2
drink/RQ	[verb]
drink/S	[noun]</pre> <p>Morphological analysis:</p>

 <pre>&gt; drink
drink[verb]
drink[noun]
&gt; drinks
drink[verb]+3SGV
drink[noun]+PL
&gt; drinkable
drink[verb]+DER_V_ADJ_ABLE
&gt; drinkables
drink[verb]+DER_V_ADJ_ABLE+PL
&gt; undrinkable
[prefix_un]+drink[verb]+DER_V_ADJ_ABLE
&gt; undrinkables
[prefix_un]+drink[verb]+DER_V_ADJ_ABLE+PL
&gt; undrink
Unknown word.
&gt; undrinks
Unknown word.</pre> <h2>Circumfix</h2>
<p>Conditional affixes implemented by a continuation class are not enough for circumfixes, because a circumfix is one affix in morphology. We also need CIRCUMFIX option for correct morphological analysis.</p>

 <pre># circumfixes: ~ obligate prefix/suffix combinations
# superlative in Hungarian: leg- (prefix) AND -bb (suffix)
# nagy, nagyobb, legnagyobb, legeslegnagyobb
# (great, greater, greatest, most greatest)
CIRCUMFIX X
PFX A Y 1
PFX A 0 leg/X .
PFX B Y 1
PFX B 0 legesleg/X .
SFX C Y 3
SFX C 0 obb . +COMPARATIVE
SFX C 0 obb/AX . +SUPERLATIVE
SFX C 0 obb/BX . +SUPERSUPERLATIVE</pre> <p>Dictionary:</p>

 <pre>1
nagy/C	[MN]</pre> <p>Analysis:</p>

 <pre>&gt; nagy
nagy[MN]
&gt; nagyobb
nagy[MN]+COMPARATIVE
&gt; legnagyobb
nagy[MN]+SUPERLATIVE
&gt; legeslegnagyobb
nagy[MN]+SUPERSUPERLATIVE</pre> <h2>Compounds</h2>
<p>Allowing free compounding yields a decrease in the precision of recognition, not to mention stemming and morphological analysis. Although <b>Ispell</b> introduces lexical switches to license the compounding of bases, this proves not to be restrictive enough. For example:</p>

 <pre># affix file
COMPOUNDFLAG X</pre>  <pre>2
foo/X
bar/X</pre> <p>With this resource, <i>foobar</i> and <i>barfoo</i> also are accepted words.</p>
<p>This has been improved upon with the introduction of direction-sensitive compounding, i.e., lexical features can specify separately whether a base can occur as leftmost or rightmost constituent in compounds. This, however, is still insufficient to handle the intricate patterns of compounding, not to mention idiosyncratic (and language specific) norms of hyphenation.</p>
<p>The <b>Hunspell</b> algorithm currently allows any affixed form of words that are lexically marked as potential members of compounds. <b>Hunspell</b> improved on this, and its recursive compound-checking rules make it possible to implement the intricate spelling conventions of Hungarian compounds. For example, the COMPOUNDWORDMAX, COMPOUNDSYLLABLE, COMPOUNDROOT, and SYLLABLENUM options can be used to encode the noteworthy Hungarian `6-3' rule. As a further example, in Hungarian derivative suffixes often modify compounding properties. Hunspell allows compounding flags on affixes, and provides two special flags (COMPOUNDPERMITFLAG and COMPOUNDFORBIDFLAG) to permit or prohibit compounding of the derived forms.</p>
<p>Several Hunspell features are needed to handle German compounding:</p>

 <pre># German compounding
# set language to handle special casing of German sharp s
LANG de_DE
# compound flags
COMPOUNDBEGIN U
COMPOUNDMIDDLE V
COMPOUNDEND W
# Prefixes are allowed at the beginning of compounds,
# suffixes are allowed at the end of compounds by default:
# (prefix)?(root)+(affix)?
# Affixes with COMPOUNDPERMITFLAG may be inside of compounds.
COMPOUNDPERMITFLAG P
# for German fogemorphemes (Fuge-element)
# Hint: ONLYINCOMPOUND is not required everywhere, but the
# checking will be a little faster with it.
ONLYINCOMPOUND X
# forbid uppercase characters at compound word bounds
CHECKCOMPOUNDCASE
# for handling Fuge-elements with dashes (Arbeits-) 
# dash will be a special word
COMPOUNDMIN 1
WORDCHARS -
# compound settings and fogemorpheme for `Arbeit'
SFX A Y 3
SFX A 0 s/UPX .
SFX A 0 s/VPDX .
SFX A 0 0/WXD .
SFX B Y 2
SFX B 0 0/UPX .
SFX B 0 0/VWXDP .
# a suffix for `Computer'
SFX C Y 1
SFX C 0 n/WD .
# for forbid exceptions (*Arbeitsnehmer)
FORBIDDENWORD Z
# dash prefix for compounds with dash (Arbeits-Computer)
PFX - Y 1
PFX - 0 -/P .
# decapitalizing prefix
# circumfix for positioning in compounds
PFX D Y 29
PFX D A a/PX A
PFX D Ä ä/PX Ä
 .
 .
PFX D Y y/PX Y
PFX D Z z/PX Z</pre> <p>Example dictionary:</p>

 <pre>4
Arbeit/A-
Computer/BC-
-/W
Arbeitsnehmer/Z</pre> <p>Accepted compound words with the previous resource:</p>

 <pre>Computer
Computern
Arbeit
Arbeits-
Computerarbeit
Computerarbeits-
Arbeitscomputer
Arbeitscomputern
Computerarbeitscomputer
Computerarbeitscomputern
Arbeitscomputerarbeit
Computerarbeits-Computer
Computerarbeits-Computern</pre> <p>Not accepted compounds:</p>

 <pre>computer
arbeit
Arbeits
arbeits
ComputerArbeit
ComputerArbeits
Arbeitcomputer
ArbeitsComputer
Computerarbeitcomputer
ComputerArbeitcomputer
ComputerArbeitscomputer
Arbeitscomputerarbeits
Computerarbeits-computer
Arbeitsnehmer</pre> <p>This solution is still not ideal, however, and will be replaced by a pattern-based compound-checking algorithm which is closely integrated with input buffer tokenization. Patterns describing compounds come as a separate input resource that can refer to high-level properties of constituent parts (e.g. the number of syllables, affix flags, and containment of hyphens). The patterns are matched against potential segmentations of compounds to assess wellformedness.</p>
 <h2>Unicode character encoding</h2>
<p>Both <b>Ispell</b> and <b>Myspell</b> use 8-bit character encodings, which is a major deficiency when it comes to scalability. Although a language like Hungarian has a standard 8-bit character set (ISO 8859-2), that set does not allow a full implementation of Hungarian orthographic conventions. For instance, the '--' symbol (n-dash) is missing from this character set, despite being not only the official symbol for delimiting parenthetic clauses in the language but also occurring in compound words as a special `big' hyphen.</p>
<p>MySpell has some 8-bit encoding tables, but there are also languages without a standard 8-bit encoding. For example, a lot of African languages have non-Latin or extended-Latin characters.</p>
<p>Similarly, using the original spelling of certain foreign names like <i>Ångström</i> or <i>Molière</i> is encouraged by the Hungarian spelling norm, and, since characters 'Å' and 'è' are not part of ISO 8859-2, when they combine with inflections containing characters only in ISO 8859-2 (like elative <i>-ből</i>, allative <i>-től</i> or delative <i>-ről</i> with double acute), these result in words (like <i>Ångströmről</i> or <i>Molière-től.</i>) that can not be encoded using any single ASCII encoding scheme.</p>
<p>The problems raised by 8-bit encodings have long been recognized by proponents of Unicode. It is clear that trading efficiency for encoding-independence has its advantages when it comes to a truly multilingual application. Hunspell implements memory- and time-efficient Unicode handling. With non-UTF-8 character encodings, Hunspell works with the original 8-bit strings. With UTF-8, affixes and words are stored in UTF-8 and handled mostly in UTF-8 during analysis; for condition checking and suggestion they are converted to UTF-16. Unicode text analysis and spell checking have a minimal (0-20%) time overhead, and a minimal or reasonable memory overhead that depends on the language (its UTF-8 encoding and affixation).</p>
 <h2>Conversion of aspell dictionaries</h2>
<p>Aspell dictionaries can be easily converted to Hunspell format. Conversion steps:</p>
<p><b>dictionary (xx.cwl -&gt; xx.wl):</b></p>

<pre>preunzip xx.cwl
wc -l &lt; xx.wl &gt; xx.dic
cat xx.wl &gt;&gt; xx.dic</pre>
<p><b>affix file</b></p>
<p>If the affix file exists, copy it:</p>
<pre>cp xx_affix.dat xx.aff</pre><p>If not, create it with the suitable character encoding (see xx.dat)</p><pre>echo &quot;SET ISO8859-x&quot; &gt; xx.aff</pre><p>or</p><pre>echo &quot;SET UTF-8&quot; &gt; xx.aff</pre>
<p>It is useful to add a TRY option listing the characters of the dictionary in order of frequency, to drive edit-distance suggestions:</p>
<pre>echo &quot;TRY qwertzuiopasdfghjklyxcvbnmQWERTZUIOPASDFGHJKLYXCVBNM&quot; &gt;&gt;xx.aff</pre>
 <h2>SEE ALSO</h2>
<p><b>hunspell (1),</b> <b>ispell (1),</b> <b>ispell (4)</b></p>
