---
title: "Unicode::LineBreak(3)"
name: "unicode-linebreak"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-linebreak/"
description: "Unicode::LineBreak – UAX #14 Unicode Line Breaking Algorithm"
---

<p>Unicode::LineBreak – UAX #14 Unicode Line Breaking Algorithm</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::LineBreak;
    $lb = Unicode::LineBreak-&gt;new();
    $broken = $lb-&gt;break($string);</code></pre><h2>DESCRIPTION</h2>
<p>Unicode::LineBreak performs Line Breaking Algorithm described in Unicode Standard Annex #14 [UAX #14]. East_Asian_Width informative property defined by Annex #11 [UAX #11] will be concerned to determine breaking positions.</p> <h3>Terminology</h3>
<p>Following terms are used for convenience.</p>
<p><b>Mandatory break</b> is obligatory line breaking behavior defined by core rules and performed regardless of surrounding characters. <b>Arbitrary break</b> is line breaking behavior allowed by core rules and chosen by user to perform it. Arbitrary break includes <b>direct break</b> and <b>indirect break</b> defined by [UAX #14].</p>
<p><b>Alphabetic characters</b> are characters usually no line breaks are allowed between pairs of them, except that other characters provide break oppotunities. <b>Ideographic characters</b> are characters that usually allow line breaks both before and after themselves. [UAX #14] classifies most of alphabetic to AL and most of ideographic to ID (These terms are inaccurate from the point of view by grammatology). On several scripts, breaking positions are not obvious by each characters therefore heuristic based on dictionary is used.</p>
<p><b>Number of columns</b> of a string is not always equal to the number of characters it contains: Each of characters is either <b>wide</b>, <b>narrow</b> or nonspacing; they occupy 2, 1 or 0 columns, respectively. Several characters may be both wide and narrow by the contexts they are used. Characters may have more various widths by customization.</p> <h2>PUBLIC INTERFACE</h2> <h3>Line Breaking</h3>
<dl> 
<dt>new ([KEY =&gt; VALUE, ...])</dt> 
<dd><i>Constructor</i>. About KEY =&gt; VALUE pairs see &quot;Options&quot;.</dd> 
<dt>break (STRING)</dt> 
<dd><i>Instance method</i>. Break Unicode string STRING and returns it. In array context, returns array of lines contained in the result.</dd> 
<dt>break_partial (STRING)</dt> 
<dd><i>Instance method</i>. Same as <b>break()</b> but accepts incremental inputs. Give &quot;undef&quot; as STRING argument to specify that input was completed.</dd> 
<dt>config (KEY)</dt> 
 
<dt>config (KEY =&gt; VALUE, ...)</dt> 
<dd><i>Instance method</i>. Get or update configuration. About KEY =&gt; VALUE pairs see &quot;Options&quot;.</dd> 
<dt>copy</dt> 
<dd><i>Copy constructor</i>. Create a copy of object instance.</dd>
</dl> <h3>Getting Informations</h3>
<dl> 
<dt>breakingRule (BEFORESTR, AFTERSTR)</dt> 
<dd><i>Instance method</i>. Get possible line breaking behavior between strings BEFORESTR and AFTERSTR. See &quot;Constants&quot; for returned value. <p><b>Note</b>: This method gives just approximate description of line breaking behavior. Use <b>break()</b> and so on to wrap actual texts.</p> </dd> 
<dt>context ([Charset =&gt; CHARSET], [Language =&gt; LANGUAGE])</dt> 
<dd><i>Function</i>. Get language/region context used by character set CHARSET or language LANGUAGE.</dd>
</dl> <h3>Options</h3>
<p>&quot;new&quot; and &quot;config&quot; methods accept following pairs. Some of them affect number of columns ([<b>E</b>]), grapheme cluster segmentation ([<b>G</b>]) (see also Unicode::GCString) or line breaking behavior ([<b>L</b>]).</p>
<dl> 
<dt>BreakIndent =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>L</b>] Always allows break after SPACEs at beginning of line, a.k.a. indent. [UAX #14] does not take account of such usage of SPACE. Default is &quot;YES&quot;. <p><b>Note</b>: This option was introduced at release 1.011.</p> </dd> 
<dt>CharMax =&gt; NUMBER</dt> 
<dd>[<b>L</b>] Possible maximum number of characters in one line, not counting trailing SPACEs and newline sequence. Note that number of characters generally doesn't represent length of line. Default is 998. 0 means unlimited (as of release 2012.01).</dd> 
<dt>ColMin =&gt; NUMBER</dt> 
<dd>[<b>L</b>] Minimum number of columns which line broken arbitrarily may include, not counting trailing spaces and newline sequences. Default is 0.</dd> 
<dt>ColMax =&gt; NUMBER</dt> 
<dd>[<b>L</b>] Maximum number of columns line may include not counting trailing spaces and newline sequence. In other words, maximum length of line. Default is 76.</dd>
</dl>
<p>See also &quot;Urgent&quot; option and &quot;User-Defined Breaking Behaviors&quot;.</p>
<dl> 
<dt>ComplexBreaking =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>L</b>] Performs heuristic breaking on South East Asian complex context. Default is, if word segmentation for South East Asian writing systems is enabled, &quot;YES&quot;.</dd> 
<dt>Context =&gt; CONTEXT</dt> 
<dd>[<b>E</b>][<b>L</b>] Specify language/region context. Currently available contexts are &quot;EASTASIAN&quot; and &quot;NONEASTASIAN&quot;. Default context is &quot;NONEASTASIAN&quot;. <p>In &quot;EASTASIAN&quot; context, characters with East_Asian_Width property ambiguous (A) are treated as &quot;wide&quot; and with Line Breaking Class AI as ideographic (ID).</p> <p>In &quot;NONEASTASIAN&quot; context, characters with East_Asian_Width property ambiguous (A) are treated as &quot;narrow&quot; and with Line Breaking Class AI as alphabetic (AL).</p> </dd> 
<dt>EAWidth =&gt; &quot;[&quot; ORD &quot;=&gt;&quot; PROPERTY &quot;]&quot;</dt> 
 
<dt>EAWidth =&gt; &quot;undef&quot;</dt> 
<dd>[<b>E</b>] Tailor classification of East_Asian_Width property. ORD is UCS scalar value of character or array reference of them. PROPERTY is one of East_Asian_Width property values and extended values (See &quot;Constants&quot;). This option may be specified multiple times. If &quot;undef&quot; is specified, all tailoring assigned before will be canceled. <p>By default, no tailorings are available. See also &quot;Tailoring Character Properties&quot;.</p> </dd> 
<dt>Format =&gt; METHOD</dt> 
<dd>[<b>L</b>] Specify the method to format broken lines.</dd>
</dl> <dl> 
<dt>&quot;SIMPLE&quot;</dt> 
<dd>Default method. Just only insert newline at arbitrary breaking positions.</dd> 
<dt>&quot;NEWLINE&quot;</dt> 
<dd>Insert or replace newline sequences with that specified by &quot;Newline&quot; option, remove SPACEs leading newline sequences or end-of-text. Then append newline at end of text if it does not exist.</dd> 
<dt>&quot;TRIM&quot;</dt> 
<dd>Insert newline at arbitrary breaking positions. Remove SPACEs leading newline sequences.</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>Do nothing, even inserting any newlines.</dd> 
<dt>Subroutine reference</dt> 
<dd>See &quot;Formatting Lines&quot;.</dd>
</dl> 
<dl> 
<dt>HangulAsAL =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>L</b>] Treat hangul syllables and conjoining jamos as alphabetic characters (AL). Default is &quot;NO&quot;.</dd> 
<dt>LBClass =&gt; &quot;[&quot; ORD &quot;=&gt;&quot; CLASS &quot;]&quot;</dt> 
 
<dt>LBClass =&gt; &quot;undef&quot;</dt> 
<dd>[<b>G</b>][<b>L</b>] Tailor classification of line breaking property. ORD is UCS scalar value of character or array reference of them. CLASS is one of line breaking classes (See &quot;Constants&quot;). This option may be specified multiple times. If &quot;undef&quot; is specified, all tailoring assigned before will be canceled. <p>By default, no tailorings are available. See also &quot;Tailoring Character Properties&quot;.</p> </dd> 
<dt>LegacyCM =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>G</b>][<b>L</b>] Treat combining characters lead by a SPACE as an isolated combining character (ID). As of Unicode 5.0, such use of SPACE is not recommended. Default is &quot;YES&quot;.</dd> 
<dt>Newline =&gt; STRING</dt> 
<dd>[<b>L</b>] Unicode string to be used for newline sequence. Default is &quot;\n&quot;.</dd> 
<dt>Prep =&gt; METHOD</dt> 
<dd>[<b>L</b>] Add user-defined line breaking behavior(s). This option may be specified multiple times. Following methods are available.</dd>
</dl> <dl> 
<dt>&quot;NONBREAKURI&quot;</dt> 
<dd>Won't break URIs.</dd> 
<dt>&quot;BREAKURI&quot;</dt> 
<dd>Break URIs according to a rule suitable for printed materials. For more details see [CMOS], sections 6.17 and 17.11.</dd> 
<dt>&quot;[&quot; REGEX, SUBREF &quot;]&quot;</dt> 
<dd>The sequences matching regular expression REGEX will be broken by subroutine referred by SUBREF. For more details see &quot;User-Defined Breaking Behaviors&quot;.</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>Cancel all methods assigned before.</dd>
</dl> 
<dl> 
<dt>Sizing =&gt; METHOD</dt> 
<dd>[<b>L</b>] Specify method to calculate size of string. Following options are available.</dd>
</dl> <dl> 
<dt>&quot;UAX11&quot;</dt> 
<dd>Default method. Sizes are computed by columns of each characters according to built-in character database.</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>Number of grapheme clusters (see Unicode::GCString) contained in the string.</dd> 
<dt>Subroutine reference</dt> 
<dd>See &quot;Calculating String Size&quot;.</dd>
</dl> <p>See also &quot;ColMax&quot;, &quot;ColMin&quot; and &quot;EAWidth&quot; options.</p> <dl> 
<dt>Urgent =&gt; METHOD</dt> 
<dd>[<b>L</b>] Specify method to handle excessing lines. Following options are available.</dd>
</dl> <dl> 
<dt>&quot;CROAK&quot;</dt> 
<dd>Print error message and die.</dd> 
<dt>&quot;FORCE&quot;</dt> 
<dd>Force breaking excessing fragment.</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>Default method. Won't break excessing fragment.</dd> 
<dt>Subroutine reference</dt> 
<dd>See &quot;User-Defined Breaking Behaviors&quot;.</dd>
</dl> 
<dl> 
<dt>ViramaAsJoiner =&gt; &quot;YES&quot; | &quot;NO&quot;</dt> 
<dd>[<b>G</b>] Virama sign (&quot;halant&quot; in Hindi, &quot;coeng&quot; in Khmer) and its succeeding letter are not broken. Default is &quot;YES&quot;. <b>Note</b>: This option was introduced by release 2012.001_29. On previous releases, it was fixed to &quot;NO&quot;. &quot;Default&quot; grapheme cluster defined by [UAX #29] does not include this feature.</dd>
</dl> <h3>Constants</h3>
<dl> 
<dt>&quot;EA_Na&quot;, &quot;EA_N&quot;, &quot;EA_A&quot;, &quot;EA_W&quot;, &quot;EA_H&quot;, &quot;EA_F&quot;</dt> 
<dd>Index values to specify six East_Asian_Width property values defined by [UAX #11]: narrow (Na), neutral (N), ambiguous (A), wide (W), halfwidth (H) and fullwidth (F).</dd> 
<dt>&quot;EA_Z&quot;</dt> 
<dd>Index value to specify nonspacing characters. <p><b>Note</b>: This &quot;nonspacing&quot; value is extension by this module, not a part of [UAX #11].</p> </dd> 
<dt>&quot;LB_BK&quot;, &quot;LB_CR&quot;, &quot;LB_LF&quot;, &quot;LB_NL&quot;, &quot;LB_SP&quot;, &quot;LB_OP&quot;, &quot;LB_CL&quot;, &quot;LB_CP&quot;, &quot;LB_QU&quot;, &quot;LB_GL&quot;, &quot;LB_NS&quot;, &quot;LB_EX&quot;, &quot;LB_SY&quot;, &quot;LB_IS&quot;, &quot;LB_PR&quot;, &quot;LB_PO&quot;, &quot;LB_NU&quot;, &quot;LB_AL&quot;, &quot;LB_HL&quot;, &quot;LB_ID&quot;, &quot;LB_IN&quot;, &quot;LB_HY&quot;, &quot;LB_BA&quot;, &quot;LB_BB&quot;, &quot;LB_B2&quot;, &quot;LB_CB&quot;, &quot;LB_ZW&quot;, &quot;LB_CM&quot;, &quot;LB_WJ&quot;, &quot;LB_H2&quot;, &quot;LB_H3&quot;, &quot;LB_JL&quot;, &quot;LB_JV&quot;, &quot;LB_JT&quot;, &quot;LB_SG&quot;, &quot;LB_AI&quot;, &quot;LB_CJ&quot;, &quot;LB_SA&quot;, &quot;LB_XX&quot;, &quot;LB_RI&quot;</dt> 
<dd>Index values to specify 40 line breaking property values (classes) defined by [UAX #14]. <p><b>Note</b>: Property value CP was introduced by Unicode 5.2.0. Property values HL and CJ were introduced by Unicode 6.1.0. Property value RI was introduced by Unicode 6.2.0.</p> </dd> 
<dt>&quot;MANDATORY&quot;, &quot;DIRECT&quot;, &quot;INDIRECT&quot;, &quot;PROHIBITED&quot;</dt> 
<dd>Four values to specify line breaking behaviors: Mandatory break; Both direct break and indirect break are allowed; Indirect break is allowed but direct break is prohibited; Prohibited break.</dd> 
<dt>&quot;Unicode::LineBreak::SouthEastAsian::supported&quot;</dt> 
<dd>Flag to determin if word segmentation for South East Asian writing systems is enabled. If this feature was enabled, a non-empty string is set. Otherwise, &quot;undef&quot; is set. <p><b>N.B.</b>: Current release supports Thai script of modern Thai language only.</p> </dd> 
<dt>&quot;UNICODE_VERSION&quot;</dt> 
<dd>A string to specify version of Unicode standard this module refers.</dd>
</dl> <h2>CUSTOMIZATION</h2> <h3>Formatting Lines</h3>
<p>If you specify subroutine reference as a value of &quot;Format&quot; option, it should accept three arguments:</p>

<pre>    $MODIFIED = &amp;subroutine(SELF, EVENT, STR);
</pre>
<p>SELF is a Unicode::LineBreak object, EVENT is a string to determine the context that subroutine was called in, and STR is a fragment of Unicode string leading or trailing breaking position.</p>

<pre>    EVENT |When Fired           |Value of STR
    -----------------------------------------------------------------
    &quot;sot&quot; |Beginning of text    |Fragment of first line
    &quot;sop&quot; |After mandatory break|Fragment of next line
    &quot;sol&quot; |After arbitrary break|Fragment on sequel of line
    &quot;&quot;    |Just before any      |Complete line without trailing
          |breaks               |SPACEs
    &quot;eol&quot; |Arbitrary break      |SPACEs leading breaking position
    &quot;eop&quot; |Mandatory break      |Newline and its leading SPACEs
    &quot;eot&quot; |End of text          |SPACEs (and newline) at end of
          |                     |text
    -----------------------------------------------------------------
</pre>
<p>Subroutine should return modified text fragment or may return &quot;undef&quot; to express that no modification occurred. Note that modification in the context of &quot;sot&quot;, &quot;sop&quot; or &quot;sol&quot; may affect decision of successive breaking positions while in the others won't.</p>
<p><b>Note</b>: String arguments are actually sequences of grapheme clusters. See Unicode::GCString.</p>
<p>For example, following code folds lines removing trailing spaces:</p>

<pre>    sub fmt {
        if ($_[1] =~ /^eo/) {
            return &quot;\n&quot;;
        }
        return undef;
    }
    my $lb = Unicode::LineBreak-&gt;new(Format =&gt; \&amp;fmt);
    $output = $lb-&gt;break($text);
</pre> <h3>User-Defined Breaking Behaviors</h3>
<p>When a line generated by arbitrary break is expected to be beyond measure of either CharMax, ColMax or ColMin, <b>urgent break</b> may be performed on successive string. If you specify subroutine reference as a value of &quot;Urgent&quot; option, it should accept two arguments:</p>

<pre>    @BROKEN = &amp;subroutine(SELF, STR);
</pre>
<p>SELF is a Unicode::LineBreak object and STR is a Unicode string to be broken.</p>
<p>Subroutine should return an array of broken string STR.</p>
<p><b>Note</b>: String argument is actually a sequence of grapheme clusters. See Unicode::GCString.</p>
<p>For example, following code inserts hyphen to the name of several chemical substances (such as Titin) so that it may be folded:</p>

<pre>    sub hyphenize {
        return map {$_ =~ s/yl$/yl-/; $_} split /(\w+?yl(?=\w))/, $_[1];
    }
    my $lb = Unicode::LineBreak-&gt;new(Urgent =&gt; \&amp;hyphenize);
    $output = $lb-&gt;break(&quot;Methionylthreonylthreonylglutaminylarginyl...&quot;);
</pre>
<p>If you specify [REGEX, SUBREF] array reference as any of &quot;Prep&quot; option, subroutine should accept two arguments:</p>

<pre>    @BROKEN = &amp;subroutine(SELF, STR);
</pre>
<p>SELF is a Unicode::LineBreak object and STR is a Unicode string matched with REGEX.</p>
<p>Subroutine should return an array of broken string STR.</p>
<p>For example, following code will break HTTP URLs using [CMOS] rule.</p>

<pre>    my $url = qr{http://[\x21-\x7E]+}i;
    sub breakurl {
        my $self = shift;
        my $str = shift;
        return split m{(?&lt;=[/]) (?=[^/]) |
                       (?&lt;=[^-.]) (?=[-~.,_?\#%=&amp;]) |
                       (?&lt;=[=&amp;]) (?=.)}x, $str;
    }
    my $lb = Unicode::LineBreak-&gt;new(Prep =&gt; [$url, \&amp;breakurl]);
    $output = $lb-&gt;break($string);
</pre>
<p><i>Preserving State</i></p>
<p>Unicode::LineBreak object can behave as hash reference. Any items may be preserved throughout its life.</p>
<p>For example, following code will separate paragraphs with empty lines.</p>

<pre>    sub paraformat {
        my $self = shift;
        my $action = shift;
        my $str = shift;
        
        if ($action eq 'sot' or $action eq 'sop') {
            $self-&gt;{'line'} = '';
        } elsif ($action eq '') {
            $self-&gt;{'line'} = $str;
        } elsif ($action eq 'eol') {
            return &quot;\n&quot;;
        } elsif ($action eq 'eop') {
            if (length $self-&gt;{'line'}) {
                return &quot;\n\n&quot;;
            } else {
                return &quot;\n&quot;;
            }
        } elsif ($action eq 'eot') {
            return &quot;\n&quot;;
        }
        return undef;
    }
    my $lb = Unicode::LineBreak-&gt;new(Format =&gt; \&amp;paraformat);
    $output = $lb-&gt;break($string);
</pre> <h3>Calculating String Size</h3>
<p>If you specify subroutine reference as a value of &quot;Sizing&quot; option, it will be called with five arguments:</p>

<pre>    $COLS = &amp;subroutine(SELF, LEN, PRE, SPC, STR);
</pre>
<p>SELF is a Unicode::LineBreak object, LEN is size of preceding string, PRE is preceding Unicode string, SPC is additional SPACEs and STR is a Unicode string to be processed.</p>
<p>Subroutine should return calculated number of columns of &quot;PRE.SPC.STR&quot;. The number of columns may not be an integer: Unit of the number may be freely chosen, however, it should be same as those of &quot;ColMin&quot; and &quot;ColMax&quot; option.</p>
<p><b>Note</b>: String arguments are actually sequences of grapheme clusters. See Unicode::GCString.</p>
<p>For example, following code processes lines with tab stops by each eight columns.</p>

<pre>    sub tabbedsizing {
        my ($self, $cols, $pre, $spc, $str) = @_;
    
        my $spcstr = $spc.$str;
        while ($spcstr-&gt;lbc == LB_SP) {
            my $c = $spcstr-&gt;item(0);
            if ($c eq &quot;\t&quot;) {
                $cols += 8 - $cols % 8;
            } else {
                $cols += $c-&gt;columns;
            }
            $spcstr = $spcstr-&gt;substr(1);
        }
        $cols += $spcstr-&gt;columns;
        return $cols;
    };
    my $lb = Unicode::LineBreak-&gt;new(LBClass =&gt; [ord(&quot;\t&quot;) =&gt; LB_SP],
                                     Sizing =&gt; \&amp;tabbedsizing);
    $output = $lb-&gt;break($string);
</pre> <h3>Tailoring Character Properties</h3>
<p>Character properties may be tailored by &quot;LBClass&quot; and &quot;EAWidth&quot; options. Some constants are defined for convenience of tailoring.</p>
<p><i>Line Breaking Properties</i></p>
<p>Non-starters of Kana-like Characters</p>
<p>By default, several hiragana, katakana and characters corresponding to kana are treated as non-starters (NS or CJ). When the following pair(s) are specified for value of &quot;LBClass&quot; option, these characters are treated as normal ideographic characters (ID).</p>
<dl> 
<dt>&quot;KANA_NONSTARTERS() =&gt; LB_ID&quot;</dt> 
<dd>All of characters below.</dd> 
<dt>&quot;IDEOGRAPHIC_ITERATION_MARKS() =&gt; LB_ID&quot;</dt> 
<dd>Ideographic iteration marks. U+3005 IDEOGRAPHIC ITERATION MARK, U+303B VERTICAL IDEOGRAPHIC ITERATION MARK, U+309D HIRAGANA ITERATION MARK, U+309E HIRAGANA VOICED ITERATION MARK, U+30FD KATAKANA ITERATION MARK and U+30FE KATAKANA VOICED ITERATION MARK. <p>N.B. Some of them are neither hiragana nor katakana.</p> </dd> 
<dt>&quot;KANA_SMALL_LETTERS() =&gt; LB_ID&quot;</dt> 
 
<dt>&quot;KANA_PROLONGED_SOUND_MARKS() =&gt; LB_ID&quot;</dt> 
<dd>Hiragana or katakana small letters: Hiragana small letters U+3041 A, U+3043 I, U+3045 U, U+3047 E, U+3049 O, U+3063 TU, U+3083 YA, U+3085 YU, U+3087 YO, U+308E WA, U+3095 KA, U+3096 KE. Katakana small letters U+30A1 A, U+30A3 I, U+30A5 U, U+30A7 E, U+30A9 O, U+30C3 TU, U+30E3 YA, U+30E5 YU, U+30E7 YO, U+30EE WA, U+30F5 KA, U+30F6 KE. Katakana phonetic extensions U+31F0 KU - U+31FF RO. Halfwidth katakana small letters U+FF67 A - U+FF6F TU. <p>Hiragana or katakana prolonged sound marks: U+30FC KATAKANA-HIRAGANA PROLONGED SOUND MARK and U+FF70 HALFWIDTH KATAKANA-HIRAGANA PROLONGED SOUND MARK.</p> <p>N.B. These letters are optionally treated either as non-starter or as normal ideographic. See [JIS X 4051] 6.1.1, [JLREQ] 3.1.7 or [UAX14].</p> <p>N.B. U+3095, U+3096, U+30F5, U+30F6 are considered to be neither hiragana nor katakana.</p> </dd> 
<dt>&quot;MASU_MARK() =&gt; LB_ID&quot;</dt> 
<dd>U+303C MASU MARK. <p>N.B. Although this character is not kana, it is usually regarded as abbreviation to sequence of hiragana ま す or katakana マ ス, MA and SU.</p> <p>N.B. This character is classified as non-starter (NS) by [UAX #14] and as the class corresponding to ID by [JIS X 4051] and [JLREQ].</p> </dd>
</dl>
<p>Ambiguous Quotation Marks</p>
<p>By default, some punctuations are ambiguous quotation marks (QU).</p>
<dl> 
<dt>&quot;BACKWARD_QUOTES() =&gt; LB_OP, FORWARD_QUOTES() =&gt; LB_CL&quot;</dt> 
<dd>Some languages (Dutch, English, Italian, Portuguese, Spanish, Turkish and most East Asian) use rotated-9-style punctuations (‘ “) as opening and 9-style punctuations (’ ”) as closing quotation marks.</dd> 
<dt>&quot;FORWARD_QUOTES() =&gt; LB_OP, BACKWARD_QUOTES() =&gt; LB_CL&quot;</dt> 
<dd>Some others (Czech, German and Slovak) use 9-style punctuations (’ ”) as opening and rotated-9-style punctuations (‘ “) as closing quotation marks.</dd> 
<dt>&quot;BACKWARD_GUILLEMETS() =&gt; LB_OP, FORWARD_GUILLEMETS() =&gt; LB_CL&quot;</dt> 
<dd>French, Greek, Russian etc. use left-pointing guillemets (« ‹) as opening and right-pointing guillemets (» ›) as closing quotation marks.</dd> 
<dt>&quot;FORWARD_GUILLEMETS() =&gt; LB_OP, BACKWARD_GUILLEMETS() =&gt; LB_CL&quot;</dt> 
<dd>German and Slovak use right-pointing guillemets (» ›) as opening and left-pointing guillemets (« ‹) as closing quotation marks.</dd>
</dl>
<p>Danish, Finnish, Norwegian and Swedish use 9-style or right-pointing punctuations (’ ” » ›) as both opening and closing quotation marks.</p>
<p>IDEOGRAPHIC SPACE</p>
<dl> 
<dt>&quot;IDEOGRAPHIC_SPACE() =&gt; LB_BA&quot;</dt> 
<dd>U+3000 IDEOGRAPHIC SPACE won't be placed at beginning of line. This is default behavior.</dd> 
<dt>&quot;IDEOGRAPHIC_SPACE() =&gt; LB_ID&quot;</dt> 
<dd>IDEOGRAPHIC SPACE can be placed at beginning of line. This was default behavior by Unicode 6.2 and earlier.</dd> 
<dt>&quot;IDEOGRAPHIC_SPACE() =&gt; LB_SP&quot;</dt> 
<dd>IDEOGRAPHIC SPACE won't be placed at beginning of line, and will protrude from end of line.</dd>
</dl>
<p><i>East_Asian_Width Properties</i></p>
<p>Some particular letters of Latin, Greek and Cyrillic scripts have ambiguous (A) East_Asian_Width property. Thus, these characters are treated as wide in &quot;EASTASIAN&quot; context. Specifying &quot;EAWidth =&gt; [ AMBIGUOUS_&quot;*&quot;() =&gt; EA_N ]&quot;, those characters are always treated as narrow.</p>
<dl> 
<dt>&quot;AMBIGUOUS_ALPHABETICS() =&gt; EA_N&quot;</dt> 
<dd>Treat all of characters below as East_Asian_Width neutral (N).</dd> 
<dt>&quot;AMBIGUOUS_CYRILLIC() =&gt; EA_N&quot;</dt> 
 
<dt>&quot;AMBIGUOUS_GREEK() =&gt; EA_N&quot;</dt> 
 
<dt>&quot;AMBIGUOUS_LATIN() =&gt; EA_N&quot;</dt> 
<dd>Treat letters having ambiguous (A) width of Cyrillic, Greek and Latin scripts as neutral (N).</dd>
</dl>
<p>On the other hand, despite several characters were occasionally rendered as wide characters by number of implementations for East Asian character sets, they are given narrow (Na) East_Asian_Width property just because they have fullwidth (F) compatibility characters. Specifying &quot;EAWidth&quot; as below, those characters are treated as ambiguous --- wide on &quot;EASTASIAN&quot; context.</p>
<dl> 
<dt>&quot;QUESTIONABLE_NARROW_SIGNS() =&gt; EA_A&quot;</dt> 
<dd>U+00A2 CENT SIGN, U+00A3 POUND SIGN, U+00A5 YEN SIGN (or yuan sign), U+00A6 BROKEN BAR, U+00AC NOT SIGN, U+00AF MACRON.</dd>
</dl> <h3>Configuration File</h3>
<p>Built-in defaults of option parameters for &quot;new&quot; and &quot;config&quot; method can be overridden by configuration files: <i>Unicode/LineBreak/Defaults.pm</i>. For more details read <i>Unicode/LineBreak/Defaults.pm.sample</i>.</p> <h2>BUGS</h2>
<p>Please report bugs or buggy behaviors to developer.</p>
<p>CPAN Request Tracker: &lt;http://rt.cpan.org/Public/Dist/Display.html?Name=Unicode-LineBreak&gt;.</p> <h2>VERSION</h2>
<p>Consult $VERSION variable.</p> <h3>Incompatible Changes</h3>
<dl> 
<dt>Release 2012.06</dt> 

</dl> <ul> <li><b>eawidth()</b> method was deprecated. &quot;columns&quot; in Unicode::GCString may be used instead.</li> <li><b>lbclass()</b> method was deprecated. Use &quot;lbc&quot; in Unicode::GCString or &quot;lbcext&quot; in Unicode::GCString.</li>
</ul>  <h3>Conformance to Standards</h3>
<p>Character properties this module is based on are defined by Unicode Standard version 8.0.0.</p>
<p>This module is intended to implement UAX14-C2.</p> <h2>IMPLEMENTATION NOTES</h2>
<ul> <li>Some ideographic characters may be treated either as NS or as ID by choice.</li> <li>Hangul syllables and conjoining jamos may be treated as either ID or AL by choice.</li> <li>Characters assigned to AI may be resolved to either AL or ID by choice.</li> <li>Character(s) assigned to CB are not resolved.</li> <li>Characters assigned to CJ are always resolved to NS. More flexible tailoring mechanism is provided.</li> <li>When word segmentation for South East Asian writing systems is not supported, characters assigned to SA are resolved to AL, except that characters that have Grapheme_Cluster_Break property value Extend or SpacingMark be resolved to CM.</li> <li>Characters assigned to SG or XX are resolved to AL.</li> <li>Code points of following UCS ranges are given fixed property values even if they have not been assigned any characters.  <pre>    Ranges             | UAX #14    | UAX #11    | Description
    -------------------------------------------------------------
    U+20A0..U+20CF     | PR [*1]    | N [*2]     | Currency symbols
    U+3400..U+4DBF     | ID         | W          | CJK ideographs
    U+4E00..U+9FFF     | ID         | W          | CJK ideographs
    U+D800..U+DFFF     | AL (SG)    | N          | Surrogates
    U+E000..U+F8FF     | AL (XX)    | F or N (A) | Private use
    U+F900..U+FAFF     | ID         | W          | CJK ideographs
    U+20000..U+2FFFD   | ID         | W          | CJK ideographs
    U+30000..U+3FFFD   | ID         | W          | Old hanzi
    U+F0000..U+FFFFD   | AL (XX)    | F or N (A) | Private use
    U+100000..U+10FFFD | AL (XX)    | F or N (A) | Private use
    Other unassigned   | AL (XX)    | N          | Unassigned,
                       |            |            | reserved or
                       |            |            | noncharacters
    -------------------------------------------------------------
    [*1] Except U+20A7 PESETA SIGN (PO),
      U+20B6 LIVRE TOURNOIS SIGN (PO), U+20BB NORDIC MARK SIGN (PO)
      and U+20BE LARI SIGN (PO).
    [*2] Except U+20A9 WON SIGN (H) and U+20AC EURO SIGN
      (F or N (A)).
    </pre> </li> <li>Characters belonging to General Category Mn, Me, Cc, Cf, Zl or Zp are treated as nonspacing by this module.</li>
</ul> <h2>REFERENCES</h2>
<dl> 
<dt>[CMOS]</dt> 
<dd><i>The Chicago Manual of Style</i>, 15th edition. University of Chicago Press, 2003.</dd> 
<dt>[JIS X 4051]</dt> 
<dd>JIS X 4051:2004 <i>日本語文書の組版方法</i> (<i>Formatting Rules for Japanese Documents</i>). Japanese Standards Association, 2004.</dd> 
<dt>[JLREQ]</dt> 
<dd>Anan, Yasuhiro et al. <i>Requirements for Japanese Text Layout</i>, W3C Working Group Note 3 April 2012. &lt;http://www.w3.org/TR/2012/NOTE-jlreq-20120403/&gt;.</dd> 
<dt>[UAX #11]</dt> 
<dd>A. Freytag (ed.) (2008-2009). <i>Unicode Standard Annex #11: East Asian Width</i>, Revisions 17-19. &lt;http://unicode.org/reports/tr11/&gt;.</dd> 
<dt>[UAX #14]</dt> 
<dd>A. Freytag and A. Heninger (eds.) (2008-2015). <i>Unicode Standard Annex #14: Unicode Line Breaking Algorithm</i>, Revisions 22-35. &lt;http://unicode.org/reports/tr14/&gt;.</dd> 
<dt>[UAX #29]</dt> 
<dd>Mark Davis (ed.) (2009-2013). <i>Unicode Standard Annex #29: Unicode Text Segmentation</i>, Revisions 15-23. &lt;http://www.unicode.org/reports/tr29/&gt;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::LineFold, Text::Wrap, Unicode::GCString.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2009-2018 Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
