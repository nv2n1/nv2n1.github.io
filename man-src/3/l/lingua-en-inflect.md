---
title: "Lingua::EN::Inflect(3)"
name: "lingua-en-inflect"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-inflect/"
description: "Lingua::EN::Inflect – Convert singular to plural. Select \"a\" or \"an\"."
---

<p>Lingua::EN::Inflect – Convert singular to plural. Select &quot;a&quot; or &quot;an&quot;.</p> <h2>VERSION</h2>
<p>This document describes version 1.905 of Lingua::EN::Inflect</p> <h2>SYNOPSIS</h2>
<pre><code> use Lingua::EN::Inflect qw ( PL PL_N PL_V PL_ADJ NO NUM
                  PL_eq PL_N_eq PL_V_eq PL_ADJ_eq
                  A AN
                  PART_PRES
                  ORD NUMWORDS
                  WORDLIST
                  inflect classical
                  def_noun def_verb def_adj def_a def_an );
 # UNCONDITIONALLY FORM THE PLURAL
      print "The plural of ", $word, " is ", PL($word), "\n";
 # CONDITIONALLY FORM THE PLURAL
      print "I saw $cat_count ", PL("cat",$cat_count), "\n";
 # FORM PLURALS FOR SPECIFIC PARTS OF SPEECH
      print PL_N("I",$N1), PL_V("saw",$N1),
        PL_ADJ("my",$N2), PL_N("saw",$N2), "\n";
 # DEAL WITH "0/1/N" -&gt; "no/1/N" TRANSLATION:
      print "There ", PL_V("was",$errors), NO(" error",$errors), "\n";
 # USE DEFAULT COUNTS:
      print NUM($N1,""), PL("I"), PL_V(" saw"), NUM($N2), PL_N(" saw");
      print "There ", NUM($errors,''), PL_V("was"), NO(" error"), "\n";
 # COMPARE TWO WORDS "NUMBER-INSENSITIVELY":
      print "same\n"      if PL_eq($word1, $word2);
      print "same noun\n" if PL_N_eq($word1, $word2);
      print "same verb\n" if PL_V_eq($word1, $word2);
      print "same adj.\n" if PL_ADJ_eq($word1, $word2);
 # ADD CORRECT "a" OR "an" FOR A GIVEN WORD:
      print "Did you want ", A($thing), " or ", AN($idea), "\n";
 # CONVERT NUMERALS INTO ORDINALS (i.e. 1-&gt;1st, 2-&gt;2nd, 3-&gt;3rd, etc.)
      print "It was", ORD($position), " from the left\n";
 # CONVERT NUMERALS TO WORDS (i.e. 1-&gt;"one", 101-&gt;"one hundred and one", etc.)
 # IN A SCALAR CONTEXT: GET BACK A SINGLE STRING...
    $words = NUMWORDS(1234);      # "one thousand, two hundred and thirty-four"
    $words = NUMWORDS(ORD(1234)); # "one thousand, two hundred and thirty-fourth"
 # IN A LIST CONTEXT: GET BACK A LIST OF STRINGSi, ONE FOR EACH "CHUNK"...
    @words = NUMWORDS(1234);    # ("one thousand","two hundred and thirty-four")
 # OPTIONAL PARAMETERS CHANGE TRANSLATION:
    $words = NUMWORDS(12345, group=&gt;1);
                # "one, two, three, four, five"
    $words = NUMWORDS(12345, group=&gt;2);
                # "twelve, thirty-four, five"
    $words = NUMWORDS(12345, group=&gt;3);
                # "one twenty-three, forty-five"
    $words = NUMWORDS(1234, 'and'=&gt;'');
                # "one thousand, two hundred thirty-four"
    $words = NUMWORDS(1234, 'and'=&gt;', plus');
                # "one thousand, two hundred, plus thirty-four"
    $words = NUMWORDS(555_1202, group=&gt;1, zero=&gt;'oh');
                # "five, five, five, one, two, oh, two"
    $words = NUMWORDS(555_1202, group=&gt;1, one=&gt;'unity');
                # "five, five, five, unity, two, zero, two"
    $words = NUMWORDS(123.456, group=&gt;1, decimal=&gt;'mark');
                # "one two three mark four five six"
 # LITERAL STYLE ONLY NAMES NUMBERS LESS THAN A CERTAIN THRESHOLD...
    $words = NUMWORDS(   9, threshold=&gt;10);    # "nine"
    $words = NUMWORDS(  10, threshold=&gt;10);    # "ten"
    $words = NUMWORDS(  11, threshold=&gt;10);    # "11"
    $words = NUMWORDS(1000, threshold=&gt;10);    # "1,000"
 # JOIN WORDS INTO A LIST:
    $list = WORDLIST("apple", "banana", "carrot");
                # "apple, banana, and carrot"
    $list = WORDLIST("apple", "banana");
                # "apple and banana"
    $list = WORDLIST("apple", "banana", "carrot", {final_sep=&gt;""});
                # "apple, banana and carrot"
 # REQUIRE "CLASSICAL" PLURALS (EG: "focus"-&gt;"foci", "cherub"-&gt;"cherubim")
      classical;          # USE ALL CLASSICAL PLURALS
      classical 1;           #  USE ALL CLASSICAL PLURALS
      classical 0;           #  USE ALL MODERN PLURALS (DEFAULT)
      classical 'zero';      #  "no error" INSTEAD OF "no errors"
      classical zero=&gt;1;     #  "no error" INSTEAD OF "no errors"
      classical zero=&gt;0;     #  "no errors" INSTEAD OF "no error"
      classical 'herd';      #  "2 buffalo" INSTEAD OF "2 buffalos"
      classical herd=&gt;1;     #  "2 buffalo" INSTEAD OF "2 buffalos"
      classical herd=&gt;0;     #  "2 buffalos" INSTEAD OF "2 buffalo"
      classical 'persons';   # "2 chairpersons" INSTEAD OF "2 chairpeople"
      classical persons=&gt;1;  # "2 chairpersons" INSTEAD OF "2 chairpeople"
      classical persons=&gt;0;  # "2 chairpeople" INSTEAD OF "2 chairpersons"
      classical 'ancient';   # "2 formulae" INSTEAD OF "2 formulas"
      classical ancient=&gt;1;  # "2 formulae" INSTEAD OF "2 formulas"
      classical ancient=&gt;0;  # "2 formulas" INSTEAD OF "2 formulae"
 # INTERPOLATE "PL()", "PL_N()", "PL_V()", "PL_ADJ()", A()", "AN()"
 # "NUM()" AND "ORD()" WITHIN STRINGS:
      print inflect("The plural of $word is PL($word)\n");
      print inflect("I saw $cat_count PL(cat,$cat_count)\n");
      print inflect("PL(I,$N1) PL_V(saw,$N1) PL(a,$N2) PL_N(saw,$N2)\n");
      print inflect("NUM($N1,)PL(I) PL_V(saw) NUM($N2,)PL(a) PL_N(saw)\n");
      print inflect("I saw NUM($cat_count) PL(cat)\n");
      print inflect("There PL_V(was,$errors) NO(error,$errors)\n");
      print inflect("There NUM($errors,)PL_V(was) NO(error)\n");
      print inflect("Did you want A($thing) or AN($idea)\n");
      print inflect("It was ORD($position) from the left\n");
 # ADD USER-DEFINED INFLECTIONS (OVERRIDING INBUILT RULES):
      def_noun  "VAX"  =&gt; "VAXen";  # SINGULAR =&gt; PLURAL
      def_verb  "will" =&gt; "shall",  # 1ST PERSON SINGULAR =&gt; PLURAL
                "will" =&gt; "will",   # 2ND PERSON SINGULAR =&gt; PLURAL
                "will" =&gt; "will";   # 3RD PERSON SINGULAR =&gt; PLURAL
      def_adj   "hir"  =&gt; "their";  # SINGULAR =&gt; PLURAL
      def_a     "h";                # "AY HALWAYS SEZ 'HAITCH'!"
      def_an    "horrendous.*";     # "AN HORRENDOUS AFFECTATION"</code></pre><h2>DESCRIPTION</h2>
<p><b>[</b><b><i>Note:</i></b><b> This module is strictly in maintenance mode now.</b> <b>Take a look at the newer Lingua::EN::Inflexion module, which offers a</b> <b>cleaner and more convenient interface, has many more features (including</b> <b>plural-&gt;singular inflexions), and is also much better tested.</b> <b>If you have existing code that relies on Lingua::EN::Inflect, see the</b> <b>section of the documentation entitled &quot;CONVERTING FROM LINGUA::EN::INFLECT&quot;. ]</b></p>
<p>The exportable subroutines of Lingua::EN::Inflect provide plural inflections, &quot;a&quot;/&quot;an&quot; selection for English words, and manipulation of numbers as words</p>
<p>Plural forms of all nouns, most verbs, and some adjectives are provided. Where appropriate, &quot;classical&quot; variants (for example: &quot;brother&quot; -&gt; &quot;brethren&quot;, &quot;dogma&quot; -&gt; &quot;dogmata&quot;, etc.) are also provided.</p>
<p>Pronunciation-based &quot;a&quot;/&quot;an&quot; selection is provided for all English words, and most initialisms.</p>
<p>It is also possible to inflect numerals (1,2,3) to ordinals (1st, 2nd, 3rd) and to English words (&quot;one&quot;, &quot;two&quot;, &quot;three).</p>
<p>In generating these inflections, Lingua::EN::Inflect follows the Oxford English Dictionary and the guidelines in Fowler's Modern English Usage, preferring the former where the two disagree.</p>
<p>The module is built around standard British spelling, but is designed to cope with common American variants as well. Slang, jargon, and other English dialects are <i>not</i> explicitly catered for.</p>
<p>Where two or more inflected forms exist for a single word (typically a &quot;classical&quot; form and a &quot;modern&quot; form), Lingua::EN::Inflect prefers the more common form (typically the &quot;modern&quot; one), unless &quot;classical&quot; processing has been specified (see &quot;MODERN VS CLASSICAL INFLECTIONS&quot;).</p> <h2>FORMING PLURALS</h2> <h3>Inflecting Plurals</h3>
<p>All of the &quot;PL_...&quot; plural inflection subroutines take the word to be inflected as their first argument and return the corresponding inflection. Note that all such subroutines expect the <i>singular</i> form of the word. The results of passing a plural form are undefined (and unlikely to be correct).</p>
<p>The &quot;PL_...&quot; subroutines also take an optional second argument, which indicates the grammatical &quot;number&quot; of the word (or of another word with which the word being inflected must agree). If the &quot;number&quot; argument is supplied and is not 1 (or &quot;one&quot; or &quot;a&quot;, or some other adjective that implies the singular), the plural form of the word is returned. If the &quot;number&quot; argument <i>does</i> indicate singularity, the (uninflected) word itself is returned. If the number argument is omitted, the plural form is returned unconditionally.</p>
<p>The various subroutines are:</p>
<dl> 
<dt>&quot;PL_N($;$)&quot;</dt> 
<dd>The exportable subroutine &quot;PL_N()&quot; takes a <i>singular</i> English noun or pronoun and returns its plural. Pronouns in the nominative (&quot;I&quot; -&gt; &quot;we&quot;) and accusative (&quot;me&quot; -&gt; &quot;us&quot;) cases are handled, as are possessive pronouns (&quot;mine&quot; -&gt; &quot;ours&quot;).</dd> 
<dt>&quot;PL_V($;$)&quot;</dt> 
<dd>The exportable subroutine &quot;PL_V()&quot; takes the <i>singular</i> form of a conjugated verb (that is, one which is already in the correct &quot;person&quot; and &quot;mood&quot;) and returns the corresponding plural conjugation.</dd> 
<dt>&quot;PL_ADJ($;$)&quot;</dt> 
<dd>The exportable subroutine &quot;PL_ADJ()&quot; takes the <i>singular</i> form of certain types of adjectives and returns the corresponding plural form. Adjectives that are correctly handled include: &quot;numerical&quot; adjectives (&quot;a&quot; -&gt; &quot;some&quot;), demonstrative adjectives (&quot;this&quot; -&gt; &quot;these&quot;, &quot;that&quot; -&gt; &quot;those&quot;), and possessives (&quot;my&quot; -&gt; &quot;our&quot;, &quot;cat's&quot; -&gt; &quot;cats'&quot;, &quot;child's&quot; -&gt; &quot;childrens'&quot;, etc.)</dd> 
<dt>&quot;PL($;$)&quot;</dt> 
<dd>The exportable subroutine &quot;PL()&quot; takes a <i>singular</i> English noun, pronoun, verb, or adjective and returns its plural form. Where a word has more than one inflection depending on its part of speech (for example, the noun &quot;thought&quot; inflects to &quot;thoughts&quot;, the verb &quot;thought&quot; to &quot;thought&quot;), the (singular) noun sense is preferred to the (singular) verb sense. <p>Hence &quot;PL(&quot;knife&quot;)&quot; will return &quot;knives&quot; (&quot;knife&quot; having been treated as a singular noun), whereas &quot;PL(&quot;knifes&quot;)&quot; will return &quot;knife&quot; (&quot;knifes&quot; having been treated as a 3rd person singular verb).</p> <p>The inherent ambiguity of such cases suggests that, where the part of speech is known, &quot;PL_N&quot;, &quot;PL_V&quot;, and &quot;PL_ADJ&quot; should be used in preference to &quot;PL&quot;.</p> </dd>
</dl>
<p>Note that all these subroutines ignore any whitespace surrounding the word being inflected, but preserve that whitespace when the result is returned. For example, &quot;PL(&quot; cat  &quot;)&quot; returns &quot; cats  &quot;.</p> <h3>Numbered plurals</h3>
<p>The &quot;PL_...&quot; subroutines return only the inflected word, not the count that was used to inflect it. Thus, in order to produce &quot;I saw 3 ducks&quot;, it is necessary to use:</p>

<pre>    print &quot;I saw $N &quot;, PL_N($animal,$N), &quot;\n&quot;;
</pre>
<p>Since the usual purpose of producing a plural is to make it agree with a preceding count, Lingua::EN::Inflect provides an exportable subroutine (&quot;NO($;$)&quot;) which, given a word and a(n optional) count, returns the count followed by the correctly inflected word. Hence the previous example can be rewritten:</p>

<pre>    print &quot;I saw &quot;, NO($animal,$N), &quot;\n&quot;;
</pre>
<p>In addition, if the count is zero (or some other term which implies zero, such as &quot;zero&quot;, &quot;nil&quot;, etc.) the count is replaced by the word &quot;no&quot;. Hence, if $N had the value zero, the previous example would print the somewhat more elegant:</p>

<pre>    I saw no animals
</pre>
<p>rather than:</p>

<pre>    I saw 0 animals
</pre>
<p>Note that the name of the subroutine is a pun: the subroutine returns either a number (a <i>No.</i>) or a &quot;no&quot;, in front of the inflected word.</p>
<p><i>Wordy and comma'd plurals</i></p>
<p>The &quot;NO()&quot; subroutine takes an optional third argument: a hash of named options that configure its behaviour.</p>
<p>The 'words_below' option informs &quot;NO()&quot; what other numbers (i.e. apart from zero) it should convert to words. For example:S</p>

<pre>    for my $count (0..12) {
        print NO('cat', $count, {words_below =&gt; 10}), &quot;\n&quot;;
    }
</pre>
<p>would print:</p>

<pre>    no cats
    one cat
    two cats
    three cats
    four cats
    five cats
    six cats
    seven cats
    eight cats
    nine cats
    10 cats
    11 cats
    12 cats
</pre>
<p>The 'comma' and 'comma_every' options determine whether or not the numbers produced by &quot;NO()&quot; have commas in them. That is:</p>

<pre>    2001 space odysseys
</pre>
<p>versus:</p>

<pre>    2,001 space odysseys
</pre>
<p>Normally, numbers are produced without commas, but if 'comma' or 'comma_every' is specified, then commas are added as requested.</p>
<p>The 'comma' option specifies which character to use as a comma. It defaults to ',', but may be set to anything convenient:</p>

<pre>    print NO('Euro', $amount, {comma=&gt;'.'});
    # prints:  1.000.000 Euros
</pre>
<p>The 'comma_every' option specifies how many characters between commas. It defaults to 3, but may be set to any positive number:</p>

<pre>    print NO('Euro', $amount, {comma_every=&gt;4});
    # prints:  100,0000 Euros
</pre>
<p>Note that you can set both options at once, if you wish:</p>

<pre>    print NO('Euro', $amount, {comma_every=&gt;2, comma=&gt;'_'});
    # prints:  1_00_00_00 Euros
</pre> <h3>Reducing the number of counts required</h3>
<p>In some contexts, the need to supply an explicit count to the various &quot;PL_...&quot; subroutines makes for tiresome repetition. For example:</p>

<pre>    print PL_ADJ(&quot;This&quot;,$errors), PL_N(&quot; error&quot;,$errors),
          PL_V(&quot; was&quot;,$errors), &quot; fatal.\n&quot;;
</pre>
<p>Lingua::EN::Inflect therefore provides an exportable subroutine (&quot;NUM($;$)&quot;) that may be used to set a persistent &quot;default number&quot; value. If such a value is set, it is subsequently used whenever an optional second &quot;number&quot; argument is omitted. The default value thus set can subsequently be removed by calling &quot;NUM()&quot; with no arguments. Hence we could rewrite the previous example:</p>

<pre>    NUM($errors);
    print PL_ADJ(&quot;This&quot;), PL_N(&quot; error&quot;), PL_V(&quot; was&quot;), &quot;fatal.\n&quot;;
    NUM();
</pre>
<p>Normally, &quot;NUM()&quot; returns its first argument, so that it may also be &quot;inlined&quot; in contexts like:</p>

<pre>    print NUM($errors), PL_N(&quot; error&quot;), PL_V(&quot; was&quot;), &quot; detected.\n&quot;
    print PL_ADJ(&quot;This&quot;), PL_N(&quot; error&quot;), PL_V(&quot; was&quot;), &quot;fatal.\n&quot;
        if $severity &gt; 1;
</pre>
<p>However, in certain contexts (see &quot;INTERPOLATING INFLECTIONS IN STRINGS&quot;) it is preferable that &quot;NUM()&quot; return an empty string. Hence &quot;NUM()&quot; provides an optional second argument. If that argument is supplied (that is, if it is defined) and evaluates to false, &quot;NUM&quot; returns an empty string instead of its first argument. For example:</p>

<pre>    print NUM($errors,0), NO(&quot;error&quot;), PL_V(&quot; was&quot;), &quot; detected.\n&quot;;
    print PL_ADJ(&quot;This&quot;), PL_N(&quot; error&quot;), PL_V(&quot; was&quot;), &quot;fatal.\n&quot;
        if $severity &gt; 1;
</pre> <h3>Number-insensitive equality</h3>
<p>Lingua::EN::Inflect also provides a solution to the problem of comparing words of differing plurality through the exportable subroutines &quot;PL_eq($$)&quot;, &quot;PL_N_eq($$)&quot;, &quot;PL_V_eq($$)&quot;, and &quot;PL_ADJ_eq($$)&quot;. Each of these subroutines takes two strings, and compares them using the corresponding plural-inflection subroutine (&quot;PL()&quot;, &quot;PL_N()&quot;, &quot;PL_V()&quot;, and &quot;PL_ADJ()&quot; respectively).</p>
<p>The comparison returns true if:</p>
<ul> <li>the strings are &quot;eq&quot;-equal, or</li> <li>one string is &quot;eq&quot;-equal to a plural form of the other, or</li> <li>the strings are two different plural forms of the one word.</li>
</ul>
<p>Hence all of the following return true:</p>

<pre>    PL_eq(&quot;index&quot;,&quot;index&quot;)      # RETURNS &quot;eq&quot;
    PL_eq(&quot;index&quot;,&quot;indexes&quot;)    # RETURNS &quot;s:p&quot;
    PL_eq(&quot;index&quot;,&quot;indices&quot;)    # RETURNS &quot;s:p&quot;
    PL_eq(&quot;indexes&quot;,&quot;index&quot;)    # RETURNS &quot;p:s&quot;
    PL_eq(&quot;indices&quot;,&quot;index&quot;)    # RETURNS &quot;p:s&quot;
    PL_eq(&quot;indices&quot;,&quot;indexes&quot;)  # RETURNS &quot;p:p&quot;
    PL_eq(&quot;indexes&quot;,&quot;indices&quot;)  # RETURNS &quot;p:p&quot;
    PL_eq(&quot;indices&quot;,&quot;indices&quot;)  # RETURNS &quot;eq&quot;
</pre>
<p>As indicated by the comments in the previous example, the actual value returned by the various &quot;PL_eq&quot; subroutines encodes which of the three equality rules succeeded: &quot;eq&quot; is returned if the strings were identical, &quot;s:p&quot; if the strings were singular and plural respectively, &quot;p:s&quot; for plural and singular, and &quot;p:p&quot; for two distinct plurals. Inequality is indicated by returning an empty string.</p>
<p>It should be noted that two distinct singular words which happen to take the same plural form are <i>not</i> considered equal, nor are cases where one (singular) word's plural is the other (plural) word's singular. Hence all of the following return false:</p>

<pre>    PL_eq(&quot;base&quot;,&quot;basis&quot;)       # ALTHOUGH BOTH -&gt; &quot;bases&quot;
    PL_eq(&quot;syrinx&quot;,&quot;syringe&quot;)   # ALTHOUGH BOTH -&gt; &quot;syringes&quot;
    PL_eq(&quot;she&quot;,&quot;he&quot;)       # ALTHOUGH BOTH -&gt; &quot;they&quot;
    PL_eq(&quot;opus&quot;,&quot;operas&quot;)      # ALTHOUGH &quot;opus&quot; -&gt; &quot;opera&quot; -&gt; &quot;operas&quot;
    PL_eq(&quot;taxi&quot;,&quot;taxes&quot;)       # ALTHOUGH &quot;taxi&quot; -&gt; &quot;taxis&quot; -&gt; &quot;taxes&quot;
</pre>
<p>Note too that, although the comparison is &quot;number-insensitive&quot; it is <i>not</i> case-insensitive (that is, &quot;PL(&quot;time&quot;,&quot;Times&quot;)&quot; returns false. To obtain both number and case insensitivity, prefix both arguments with &quot;lc&quot; (that is, &quot;PL(lc &quot;time&quot;, lc &quot;Times&quot;)&quot; returns true).</p> <h2>OTHER VERB FORMS</h2> <h3>Present participles</h3>
<p>&quot;Lingua::EN::Inflect&quot; also provides the &quot;PART_PRES&quot; subroutine, which can take a 3rd person singular verb and correctly inflect it to its present participle:</p>

<pre>    PART_PRES(&quot;runs&quot;)   # &quot;running&quot;
    PART_PRES(&quot;loves&quot;)  # &quot;loving&quot;
    PART_PRES(&quot;eats&quot;)   # &quot;eating&quot;
    PART_PRES(&quot;bats&quot;)   # &quot;batting&quot;
    PART_PRES(&quot;spies&quot;)  # &quot;spying&quot;
</pre> <h2>PROVIDING INDEFINITE ARTICLES</h2> <h3>Selecting indefinite articles</h3>
<p>Lingua::EN::Inflect provides two exportable subroutines (&quot;A($;$)&quot; and &quot;AN($;$)&quot;) which will correctly prepend the appropriate indefinite article to a word, depending on its pronunciation. For example:</p>

<pre>    A(&quot;cat&quot;)        # -&gt; &quot;a cat&quot;
    AN(&quot;cat&quot;)       # -&gt; &quot;a cat&quot;
    A(&quot;euphemism&quot;)      # -&gt; &quot;a euphemism&quot;
    A(&quot;Euler number&quot;)   # -&gt; &quot;an Euler number&quot;
    A(&quot;hour&quot;)       # -&gt; &quot;an hour&quot;
    A(&quot;houri&quot;)      # -&gt; &quot;a houri&quot;
</pre>
<p>The two subroutines are <i>identical</i> in function and may be used interchangeably. The only reason that two versions are provided is to enhance the readability of code such as:</p>

<pre>    print &quot;That is &quot;, AN($errortype), &quot; error\n;
    print &quot;That is &quot;, A($fataltype), &quot; fatal error\n;
</pre>
<p>Note that in both cases the actual article provided depends <i>only</i> on the pronunciation of the first argument, <i>not</i> on the name of the subroutine.</p>
<p>&quot;A()&quot; and &quot;AN()&quot; will ignore any indefinite article that already exists at the start of the string. Thus:</p>

<pre>    @half_arked = (
        &quot;a elephant&quot;,
        &quot;a giraffe&quot;,
        &quot;an ewe&quot;,
        &quot;a orangutan&quot;,
    );
    print A($_), &quot;\n&quot; for @half_arked;
    # prints:
    #     an elephant
    #     a giraffe
    #     a ewe
    #     an orangutan
</pre>
<p>&quot;A()&quot; and &quot;AN()&quot; both take an optional second argument. As with the &quot;PL_...&quot; subroutines, this second argument is a &quot;number&quot; specifier. If its value is 1 (or some other value implying singularity), &quot;A()&quot; and &quot;AN()&quot; insert &quot;a&quot; or &quot;an&quot; as appropriate. If the number specifier implies plurality, (&quot;A()&quot; and &quot;AN()&quot; insert the actual second argument instead. For example:</p>

<pre>    A(&quot;cat&quot;,1)      # -&gt; &quot;a cat&quot;
    A(&quot;cat&quot;,2)      # -&gt; &quot;2 cat&quot;
    A(&quot;cat&quot;,&quot;one&quot;)      # -&gt; &quot;one cat&quot;
    A(&quot;cat&quot;,&quot;no&quot;)       # -&gt; &quot;no cat&quot;
</pre>
<p>Note that, as implied by the previous examples, &quot;A()&quot; and &quot;AN()&quot; both assume that their job is merely to provide the correct qualifier for a word (that is: &quot;a&quot;, &quot;an&quot;, or the specified count). In other words, they assume that the word they are given has already been correctly inflected for plurality. Hence, if $N has the value 2, then:</p>

<pre>      print A(&quot;cat&quot;,$N);
</pre>
<p>prints &quot;2 cat&quot;, instead of &quot;2 cats&quot;. The correct approach is to use:</p>

<pre>      print A(PL(&quot;cat&quot;,$N),$N);
</pre>
<p>or, better still:</p>

<pre>      print NO(&quot;cat&quot;,$N);
</pre>
<p>Note too that, like the various &quot;PL_...&quot; subroutines, whenever &quot;A()&quot; and &quot;AN()&quot; are called with only one argument they are subject to the effects of any preceding call to &quot;NUM()&quot;. Hence, another possible solution is:</p>

<pre>      NUM($N);
      print A(PL(&quot;cat&quot;));
</pre> <h3>Indefinite articles and initialisms</h3>
<p>&quot;Initialisms&quot; (sometimes inaccurately called &quot;acronyms&quot;) are terms which have been formed from the initial letters of words in a phrase (for example, &quot;NATO&quot;, &quot;NBL&quot;, &quot;S.O.S.&quot;, &quot;SCUBA&quot;, etc.)</p>
<p>Such terms present a particular challenge when selecting between &quot;a&quot; and &quot;an&quot;, since they are sometimes pronounced as if they were a single word (&quot;nay-tow&quot;, &quot;sku-ba&quot;) and sometimes as a series of letter names (&quot;en-eff-ell&quot;, &quot;ess-oh-ess&quot;).</p>
<p>&quot;A()&quot; and &quot;AN()&quot; cope with this dichotomy using a series of inbuilt rules, which may be summarized as:</p>
<dl> 
<dt>1.</dt> 
<dd>If the word starts with a single letter, followed by a period or dash (for example, &quot;R.I.P.&quot;, &quot;C.O.D.&quot;, &quot;e-mail&quot;, &quot;X-ray&quot;, &quot;T-square&quot;), then choose the appropriate article for the <i>sound</i> of the first letter (&quot;an R.I.P.&quot;, &quot;a C.O.D.&quot;, &quot;an e-mail&quot;, &quot;an X-ray&quot;, &quot;a T-square&quot;).</dd> 
<dt>2.</dt> 
<dd>If the first two letters of the word are capitals, consonants, and do not appear at the start of any known English word, (for example, &quot;LCD&quot;, &quot;XML&quot;, &quot;YWCA&quot;), then once again choose &quot;a&quot; or &quot;an&quot; depending on the <i>sound</i> of the first letter (&quot;an LCD&quot;, &quot;an XML&quot;, &quot;a YWCA&quot;).</dd> 
<dt>3.</dt> 
<dd>Otherwise, assume the string is a capitalized word or a pronounceable initialism (for example, &quot;LED&quot;, &quot;OPEC&quot;, &quot;FAQ&quot;, &quot;UNESCO&quot;), and therefore takes &quot;a&quot; or &quot;an&quot; according to the (apparent) pronunciation of the entire word (&quot;a LED&quot;, &quot;an OPEC&quot;, &quot;a FAQ&quot;, &quot;a UNESCO&quot;).</dd>
</dl>
<p>Note that rules 1 and 3 together imply that the presence or absence of punctuation may change the selection of indefinite article for a particular initialism (for example, &quot;a FAQ&quot; but &quot;an F.A.Q.&quot;).</p> <h3>Indefinite articles and &quot;soft H's&quot;</h3>
<p>Words beginning in the letter 'H' present another type of difficulty when selecting a suitable indefinite article. In a few such words (for example, &quot;hour&quot;, &quot;honour&quot;, &quot;heir&quot;) the 'H' is not voiced at all, and so such words inflect with &quot;an&quot;. The remaining cases (&quot;voiced H's&quot;) may be divided into two categories: &quot;hard H's&quot; (such as &quot;hangman&quot;, &quot;holograph&quot;, &quot;hat&quot;, etc.) and &quot;soft H's&quot; (such as &quot;hysterical&quot;, &quot;horrendous&quot;, &quot;holy&quot;, etc.)</p>
<p>Hard H's always take &quot;a&quot; as their indefinite article, and soft H's normally do so as well. But <i>some</i> English speakers prefer &quot;an&quot; for soft H's (although the practice is now generally considered an affectation, rather than a legitimate grammatical alternative).</p>
<p>At present, the &quot;A()&quot; and &quot;AN()&quot; subroutines ignore soft H's and use &quot;a&quot; for any voiced 'H'. The author would, however, welcome feedback on this decision (envisaging a possible future &quot;soft H&quot; mode).</p> <h2>INFLECTING ORDINALS</h2>
<p>Occasionally it is useful to present an integer value as an ordinal rather than as a numeral. For example:</p>

<pre>    Enter password (1st attempt): ********
    Enter password (2nd attempt): *********
    Enter password (3rd attempt): *********
    No 4th attempt. Access denied.
</pre>
<p>To this end, Lingua::EN::Inflect provides the &quot;ORD()&quot; subroutine. &lt;<b>ORD()</b>&gt; takes a single argument and forms its ordinal equivalent. If the argument isn't a numerical integer, it just adds &quot;-th&quot;.</p> <h2>CONVERTING NUMBERS TO WORDS</h2>
<p>The exportable subroutine &quot;NUMWORDS&quot; takes a number (cardinal or ordinal) and returns an English representation of that number. In a scalar context a string is returned. Hence:</p>

<pre>    use Lingua::EN::Inflect qw( NUMWORDS );
    $words = NUMWORDS(1234567);
</pre>
<p>puts the string:</p>

<pre>    &quot;one million, two hundred and thirty-four thousand, five hundred and sixty-seven&quot;
</pre>
<p>into $words.</p>
<p>In a list context each comma-separated chunk is returned as a separate element. Hence:</p>

<pre>    @words = NUMWORDS(1234567);
</pre>
<p>puts the list:</p>

<pre>    (&quot;one million&quot;,
     &quot;two hundred and thirty-four thousand&quot;,
     &quot;five hundred and sixty-seven&quot;)
</pre>
<p>into @words.</p>
<p>Note that this also means that:</p>

<pre>    print NUMWORDS(1234567);
</pre>
<p>will (misprint) print:</p>

<pre>    one milliontwo hundred and thirty-four thousandfive hundred and sixty-seven
</pre>
<p>To get readable output, make sure the call in in scalar context:</p>

<pre>    print scalar NUMWORDS(1234567);
</pre>
<p>Non-digits (apart from an optional leading plus or minus sign, any decimal points, and ordinal suffixes -- see below) are silently ignored, so the following all produce identical results:</p>

<pre>        NUMWORDS(5551202);
        NUMWORDS(5_551_202);
        NUMWORDS(&quot;5,551,202&quot;);
        NUMWORDS(&quot;555-1202&quot;);
</pre>
<p>That last case is a little awkward since it's almost certainly a phone number, and &quot;five million, five hundred and fifty-one thousand, two hundred and two&quot; probably isn't what's wanted.</p>
<p>To overcome this, &quot;NUMWORDS()&quot; takes an optional named argument, 'group', which changes how numbers are translated. The argument must be a positive integer less than four, which indicated how the digits of the number are to be grouped. If the argument is 1, then each digit is translated separately. If the argument is 2, pairs of digits (starting from the <i>left</i>) are grouped together. If the argument is 3, triples of numbers (again, from the <i>left</i>) are grouped. Hence:</p>

<pre>        NUMWORDS(&quot;555-1202&quot;, group=&gt;1)
</pre>
<p>returns &quot;five, five, five, one, two, zero, two&quot;, whilst:</p>

<pre>        NUMWORDS(&quot;555-1202&quot;, group=&gt;2)
</pre>
<p>returns &quot;fifty-five, fifty-one, twenty, two&quot;, and:</p>

<pre>        NUMWORDS(&quot;555-1202&quot;, group=&gt;3)
</pre>
<p>returns &quot;five fifty-five, one twenty, two&quot;.</p>
<p>Phone numbers are often written in words as &quot;five..five..five..one..two..zero..two&quot;, which is also easy to achieve:</p>

<pre>        join '..', NUMWORDS(&quot;555-1202&quot;, group=&gt;1)
</pre>
<p>&quot;NUMWORDS&quot; also handles decimal fractions. Hence:</p>

<pre>        NUMWORDS(&quot;1.2345&quot;)
</pre>
<p>returns &quot;one point two three four five&quot; in a scalar context and &quot;(&quot;one&quot;,&quot;point&quot;,&quot;two&quot;,&quot;three&quot;,&quot;four&quot;,&quot;five&quot;)&quot;) in an array context. Exponent form (&quot;1.234e56&quot;) is not yet handled.</p>
<p>Multiple decimal points are only translated in one of the &quot;grouping&quot; modes. Hence:</p>

<pre>        NUMWORDS(101.202.303)
</pre>
<p>returns &quot;one hundred and one point two zero two three zero three&quot;, whereas:</p>

<pre>        NUMWORDS(101.202.303, group=&gt;1)
</pre>
<p>returns &quot;one zero one point two zero two point three zero three&quot;.</p>
<p>The digit '0' is unusual in that in may be translated to English as &quot;zero&quot;, &quot;oh&quot;, or &quot;nought&quot;. To cater for this diversity, &quot;NUMWORDS&quot; may be passed a named argument, 'zero', which may be set to the desired translation of '0'. For example:</p>

<pre>        print join &quot;..&quot;, NUMWORDS(&quot;555-1202&quot;, group=&gt;3, zero=&gt;'oh')
</pre>
<p>prints &quot;five..five..five..one..two..oh..two&quot;. By default, zero is rendered as &quot;zero&quot;.</p>
<p>Likewise, the digit '1' may be rendered as &quot;one&quot; or &quot;a/an&quot; (or very occasionally other variants), depending on the context. So there is a 'one' argument as well:</p>

<pre>        print NUMWORDS($_, one=&gt;'a solitary', zero=&gt;'no more'),
              PL(&quot; bottle of beer on the wall\n&quot;, $_)
                   for (3,2,1,0);
        # prints:
        #     three bottles of beer on the wall
        #     two bottles of beer on the wall
        #     a solitary bottle of beer on the wall
        #     no more bottles of beer on the wall
</pre>
<p>Care is needed if the word &quot;a/an&quot; is to be used as a 'one' value. Unless the next word is known in advance, it's almost always necessary to use the &quot;A&quot; function as well:</p>

<pre>        print A( NUMWORDS(1, one=&gt;'a') . &quot; $_\n&quot;)
         for qw(cat aardvark ewe hour);
    # prints:
    #     a cat
    #     an aardvark
    #     a ewe
    #     an hour
</pre>
<p>Another major regional variation in number translation is the use of &quot;and&quot; in certain contexts. The named argument 'and' allows the programmer to specify how &quot;and&quot; should be handled. Hence:</p>

<pre>        print scalar NUMWORDS(&quot;765&quot;, 'and'=&gt;'')
</pre>
<p>prints &quot;seven hundred sixty-five&quot;, instead of &quot;seven hundred and sixty-five&quot;. By default, the &quot;and&quot; is included.</p>
<p>The translation of the decimal point is also subject to variation (with &quot;point&quot;, &quot;dot&quot;, and &quot;decimal&quot; being the favorites). The named argument 'decimal' allows the programmer to how the decimal point should be rendered. Hence:</p>

<pre>        print scalar NUMWORDS(&quot;666.124.64.101&quot;, group=&gt;3, decimal=&gt;'dot')
</pre>
<p>prints &quot;six sixty-six, dot, one twenty-four, dot, sixty-four, dot, one zero one&quot; By default, the decimal point is rendered as &quot;point&quot;.</p>
<p>&quot;NUMWORDS&quot; also handles the ordinal forms of numbers. So:</p>

<pre>        print scalar NUMWORDS('1st');
        print scalar NUMWORDS('3rd');
        print scalar NUMWORDS('202nd');
        print scalar NUMWORDS('1000000th');
</pre>
<p>print:</p>

<pre>        first
        third
        two hundred and twenty-second
        one millionth
</pre>
<p>Two common idioms in this regard are:</p>

<pre>        print scalar NUMWORDS(ORD($number));
</pre>
<p>and:</p>

<pre>        print scalar ORD(NUMWORDS($number));
</pre>
<p>These are identical in effect, except when $number contains a decimal:</p>

<pre>        $number = 99.09;
        print scalar NUMWORDS(ORD($number));    # ninety-ninth point zero nine
        print scalar ORD(NUMWORDS($number));    # ninety-nine point zero ninth
</pre>
<p>Use whichever you feel is most appropriate.</p> <h2>CONVERTING LISTS OF WORDS TO PHRASES</h2>
<p>When creating a list of words, commas are used between adjacent items, except if the items contain commas, in which case semicolons are used. But if there are less than two items, the commas/semicolons are omitted entirely. The final item also has a conjunction (usually &quot;and&quot; or &quot;or&quot;) before it. And although it's technically incorrect (and sometimes misleading), some people prefer to omit the comma before that final conjunction, even when there are more than two items.</p>
<p>That's complicated enough to warrant its own subroutine: &quot;WORDLIST()&quot;. This subroutine expects a list of words, possibly with one or more hash references containing options. It returns a string that joins the list together in the normal English usage. For example:</p>

<pre>    print &quot;You chose &quot;, WORDLIST(@selected_items), &quot;\n&quot;;
    # You chose barley soup, roast beef, and Yorkshire pudding
    print &quot;You chose &quot;, WORDLIST(@selected_items, {final_sep=&gt;&quot;&quot;}), &quot;\n&quot;;
    # You chose barley soup, roast beef and Yorkshire pudding
    print &quot;Please chose &quot;, WORDLIST(@side_orders, {conj=&gt;&quot;or&quot;}), &quot;\n&quot;;
    # Please chose salad, vegetables, or ice-cream
</pre>
<p>The available options are:</p>

<pre>    Option named    Specifies                Default value
    conj            Final conjunction        &quot;and&quot;
    sep             Inter-item separator     &quot;,&quot;
    last_sep        Final separator          value of 'sep' option
</pre> <h2>INTERPOLATING INFLECTIONS IN STRINGS</h2>
<p>By far the commonest use of the inflection subroutines is to produce message strings for various purposes. For example:</p>

<pre>        print NUM($errors), PL_N(&quot; error&quot;), PL_V(&quot; was&quot;), &quot; detected.\n&quot;;
        print PL_ADJ(&quot;This&quot;), PL_N(&quot; error&quot;), PL_V(&quot; was&quot;), &quot;fatal.\n&quot;
                if $severity &gt; 1;
</pre>
<p>Unfortunately the need to separate each subroutine call detracts significantly from the readability of the resulting code. To ameliorate this problem, Lingua::EN::Inflect provides an exportable string-interpolating subroutine (inflect($)), which recognizes calls to the various inflection subroutines within a string and interpolates them appropriately.</p>
<p>Using &quot;inflect&quot; the previous example could be rewritten:</p>

<pre>        print inflect &quot;NUM($errors) PL_N(error) PL_V(was) detected.\n&quot;;
        print inflect &quot;PL_ADJ(This) PL_N(error) PL_V(was) fatal.\n&quot;
                if $severity &gt; 1;
</pre>
<p>Note that &quot;inflect&quot; also correctly handles calls to the &quot;NUM()&quot; subroutine (whether interpolated or antecedent). The &quot;inflect()&quot; subroutine has a related extra feature, in that it <i>automatically</i> cancels any &quot;default number&quot; value before it returns its interpolated string. This means that calls to &quot;NUM()&quot; which are embedded in an &quot;inflect()&quot;-interpolated string do not &quot;escape&quot; and interfere with subsequent inflections.</p> <h2>MODERN VS CLASSICAL INFLECTIONS</h2>
<p>Certain words, mainly of Latin or Ancient Greek origin, can form plurals either using the standard English &quot;-s&quot; suffix, or with their original Latin or Greek inflections. For example:</p>

<pre>        PL(&quot;stigma&quot;)            # -&gt; &quot;stigmas&quot; or &quot;stigmata&quot;
        PL(&quot;torus&quot;)             # -&gt; &quot;toruses&quot; or &quot;tori&quot;
        PL(&quot;index&quot;)             # -&gt; &quot;indexes&quot; or &quot;indices&quot;
        PL(&quot;millennium&quot;)        # -&gt; &quot;millenniums&quot; or &quot;millennia&quot;
        PL(&quot;ganglion&quot;)          # -&gt; &quot;ganglions&quot; or &quot;ganglia&quot;
        PL(&quot;octopus&quot;)           # -&gt; &quot;octopuses&quot; or &quot;octopodes&quot;
</pre>
<p>Lingua::EN::Inflect caters to such words by providing an &quot;alternate state&quot; of inflection known as &quot;classical mode&quot;. By default, words are inflected using their contemporary English plurals, but if classical mode is invoked, the more traditional plural forms are returned instead.</p>
<p>The exportable subroutine &quot;classical()&quot; controls this feature. If &quot;classical()&quot; is called with no arguments, it unconditionally invokes classical mode. If it is called with a single argument, it turns all classical inflects on or off (depending on whether the argument is true or false). If called with two or more arguments, those arguments specify which aspects of classical behaviour are to be used.</p>
<p>Thus:</p>

<pre>        classical;                  # SWITCH ON CLASSICAL MODE
        print PL(&quot;formula&quot;);        # -&gt; &quot;formulae&quot;
        classical 0;                # SWITCH OFF CLASSICAL MODE
        print PL(&quot;formula&quot;);        # -&gt; &quot;formulas&quot;
        classical $cmode;           # CLASSICAL MODE IFF $cmode
        print PL(&quot;formula&quot;);        # -&gt; &quot;formulae&quot; (IF $cmode)
                                    # -&gt; &quot;formulas&quot; (OTHERWISE)
        classical herd=&gt;1;          # SWITCH ON CLASSICAL MODE FOR &quot;HERD&quot; NOUNS
        print PL(&quot;wilderbeest&quot;);    # -&gt; &quot;wilderbeest&quot;
        classical names=&gt;1;         # SWITCH ON CLASSICAL MODE FOR NAMES
        print PL(&quot;sally&quot;);          # -&gt; &quot;sallies&quot;
        print PL(&quot;Sally&quot;);          # -&gt; &quot;Sallys&quot;
</pre>
<p>Note however that &quot;classical()&quot; has no effect on the inflection of words which are now fully assimilated. Hence:</p>

<pre>        PL(&quot;forum&quot;)             # ALWAYS -&gt; &quot;forums&quot;
        PL(&quot;criterion&quot;)         # ALWAYS -&gt; &quot;criteria&quot;
</pre>
<p>LEI assumes that a capitalized word is a person's name. So it forms the plural according to the rules for names (which is that you don't inflect, you just add -s or -es). You can choose to turn that behaviour off (it's on by the default, even when the module isn't in classical mode) by calling &quot;classical(names=&gt;0)&quot;.</p> <h2>USER-DEFINED INFLECTIONS</h2> <h3>Adding plurals at run-time</h3>
<p>Lingua::EN::Inflect provides five exportable subroutines which allow the programmer to override the module's behaviour for specific cases:</p>
<dl> 
<dt>&quot;def_noun($$)&quot;</dt> 
<dd>The &quot;def_noun&quot; subroutine takes a pair of string arguments: the singular and plural forms of the noun being specified. The singular form specifies a pattern to be interpolated (as &quot;m/^(?:$first_arg)$/i&quot;). Any noun matching this pattern is then replaced by the string in the second argument. The second argument specifies a string which is interpolated after the match succeeds, and is then used as the plural form. For example:  <pre>      def_noun  'cow'        =&gt; 'kine';
      def_noun  '(.+i)o'     =&gt; '$1i';
      def_noun  'spam(mer)?' =&gt; '\\$\\%\\@#\\$\\@#!!';
    </pre> <p>Note that both arguments should usually be specified in single quotes, so that they are not interpolated when they are specified, but later (when words are compared to them). As indicated by the last example, care also needs to be taken with certain characters in the second argument, to ensure that they are not unintentionally interpolated during comparison.</p> <p>The second argument string may also specify a second variant of the plural form, to be used when &quot;classical&quot; plurals have been requested. The beginning of the second variant is marked by a '|' character:</p>  <pre>      def_noun  'cow'        =&gt; 'cows|kine';
      def_noun  '(.+i)o'     =&gt; '$1os|$1i';
      def_noun  'spam(mer)?' =&gt; '\\$\\%\\@#\\$\\@#!!|varmints';
    </pre> <p>If no classical variant is given, the specified plural form is used in both normal and &quot;classical&quot; modes.</p> <p>If the second argument is &quot;undef&quot; instead of a string, then the current user definition for the first argument is removed, and the standard plural inflection(s) restored.</p> <p>Note that in all cases, later plural definitions for a particular singular form replace earlier definitions of the same form. For example:</p>  <pre>      # FIRST, HIDE THE MODERN FORM....
      def_noun  'aviatrix' =&gt; 'aviatrices';
      # LATER, HIDE THE CLASSICAL FORM...
      def_noun  'aviatrix' =&gt; 'aviatrixes';
      # FINALLY, RESTORE THE DEFAULT BEHAVIOUR...
      def_noun  'aviatrix' =&gt; undef;
    </pre> <p>Special care is also required when defining general patterns and associated specific exceptions: put the more specific cases <i>after</i> the general pattern. For example:</p>  <pre>      def_noun  '(.+)us' =&gt; '$1i';      # EVERY &quot;-us&quot; TO &quot;-i&quot;
      def_noun  'bus'    =&gt; 'buses';    # EXCEPT FOR &quot;bus&quot;
    </pre> <p>This &quot;try-most-recently-defined-first&quot; approach to matching user-defined words is also used by &quot;def_verb&quot;, &quot;def_a&quot; and &quot;def_an&quot;.</p> </dd> 
<dt>&quot;def_verb($$$$$$)&quot;</dt> 
<dd>The &quot;def_verb&quot; subroutine takes three pairs of string arguments (that is, six arguments in total), specifying the singular and plural forms of the three &quot;persons&quot; of verb. As with &quot;def_noun&quot;, the singular forms are specifications of run-time-interpolated patterns, whilst the plural forms are specifications of (up to two) run-time-interpolated strings:  <pre>       def_verb 'am'       =&gt; 'are',
                'are'      =&gt; 'are|art',
                'is'       =&gt; 'are';
       def_verb 'have'     =&gt; 'have',
                'have'     =&gt; 'have',
                'ha(s|th)' =&gt; 'have';
    </pre> <p>Note that as with &quot;def_noun&quot;, modern/classical variants of plurals may be separately specified, subsequent definitions replace previous ones, and &quot;undef&quot;'ed plural forms revert to the standard behaviour.</p> </dd> 
<dt>&quot;def_adj($$)&quot;</dt> 
<dd>The &quot;def_adj&quot; subroutine takes a pair of string arguments, which specify the singular and plural forms of the adjective being defined. As with &quot;def_noun&quot; and &quot;def_adj&quot;, the singular forms are specifications of run-time-interpolated patterns, whilst the plural forms are specifications of (up to two) run-time-interpolated strings:  <pre>       def_adj  'this'     =&gt; 'these',
       def_adj  'red'      =&gt; 'red|gules',
    </pre> <p>As previously, modern/classical variants of plurals may be separately specified, subsequent definitions replace previous ones, and &quot;undef&quot;'ed plural forms revert to the standard behaviour.</p> </dd> 
<dt>def_a($) and def_an($)</dt> 
<dd>The &quot;def_a&quot; and &quot;def_an&quot; subroutines each take a single argument, which specifies a pattern. If a word passed to &quot;A()&quot; or &quot;AN()&quot; matches this pattern, it will be prefixed (unconditionally) with the corresponding indefinite article. For example:  <pre>      def_a  'error';
      def_a  'in.+';
      def_an 'mistake';
      def_an 'error';
    </pre> <p>As with the other &quot;def_...&quot; subroutines, such redefinitions are sequential in effect so that, after the above example, &quot;error&quot; will be inflected with &quot;an&quot;.</p> </dd>
</dl> <h3>The <i></i><i>$HOME</i><i>/.inflectrc</i> file</h3>
<p>When it is imported, Lingua::EN::Inflect executes (as Perl code) the contents of any file named <i>.inflectrc</i> which it finds in the in the directory where <i>Lingua/EN/Inflect.pm</i> is installed, or in the current home directory ($ENV{HOME}), or in both. Note that the code is executed within the Lingua::EN::Inflect namespace.</p>
<p>Hence the user or the local Perl guru can make appropriate calls to &quot;def_noun&quot;, &quot;def_verb&quot;, etc. in one of these <i>.inflectrc</i> files, to permanently and universally modify the behaviour of the module. For example</p>

<pre>      &gt; cat /usr/local/lib/perl5/Text/Inflect/.inflectrc
      def_noun  &quot;UNIX&quot;  =&gt; &quot;UN*X|UNICES&quot;;
      def_verb  &quot;teco&quot;  =&gt; &quot;teco&quot;,      # LITERALLY: &quot;to edit with TECO&quot;
                &quot;teco&quot;  =&gt; &quot;teco&quot;,
                &quot;tecos&quot; =&gt; &quot;teco&quot;;
      def_a     &quot;Euler.*&quot;;              # &quot;Yewler&quot; TURNS IN HIS GRAVE
</pre>
<p>Note that calls to the &quot;def_...&quot; subroutines from within a program will take precedence over the contents of the home directory <i>.inflectrc</i> file, which in turn takes precedence over the system-wide <i>.inflectrc</i> file.</p> <h2>DIAGNOSTICS</h2>
<p>On loading, if the Perl code in a <i>.inflectrc</i> file is invalid (syntactically or otherwise), an appropriate fatal error is issued. A common problem is not ending the file with something that evaluates to true (as the five &quot;def_...&quot; subroutines do).</p>
<p>Using the five &quot;def_...&quot; subroutines directly in a program may also result in fatal diagnostics, if a (singular) pattern or an interpolated (plural) string is somehow invalid.</p>
<p>Specific diagnostics related to user-defined inflections are:</p>
<dl> 
<dt>&quot;Bad user-defined singular pattern:\n\t %s&quot;</dt> 
<dd>The singular form of a user-defined noun or verb (as defined by a call to &quot;def_noun&quot;, &quot;def_verb&quot;, &quot;def_adj&quot;, &quot;def_a&quot; or &quot;def_an&quot;) is not a valid Perl regular expression. The actual Perl error message is also given.</dd> 
<dt>&quot;Bad user-defined plural string: '%s'&quot;</dt> 
<dd>The plural form(s) of a user-defined noun or verb (as defined by a call to &quot;def_noun&quot;, &quot;def_verb&quot; or &quot;def_adj&quot;) is not a valid Perl interpolated string (usually because it interpolates some undefined variable).</dd> 
<dt>&quot;Bad .inflectrc file (%s):\n %s&quot;</dt> 
<dd>Some other problem occurred in loading the named local or global <i>.inflectrc</i> file. The Perl error message (including the line number) is also given.</dd>
</dl>
<p>There are <i>no</i> diagnosable run-time error conditions for the actual inflection subroutines, except &quot;NUMWORDS&quot; and hence no run-time diagnostics. If the inflection subroutines are unable to form a plural via a user-definition or an inbuilt rule, they just &quot;guess&quot; the commonest English inflection: adding &quot;-s&quot; for nouns, removing &quot;-s&quot; for verbs, and no inflection for adjectives.</p>
<p>&quot;Lingua::EN::Inflect::NUMWORDS()&quot; can &quot;die&quot; with the following messages:</p>
<dl> 
<dt>&quot;Bad grouping option: %s&quot;</dt> 
<dd>The optional argument to &quot;NUMWORDS()&quot; wasn't 1, 2 or 3.</dd> 
<dt>&quot;Number out of range&quot;</dt> 
<dd>&quot;NUMWORDS()&quot; was passed a number larger than the number represented by 3006 consecutive nines. The words representing that number are 63,681 characters long, including commas and spaces. If you're interested in the actual value, see t/numwords.t. <p>The reference for the names is http://en.wikipedia.org/wiki/Names_of_large_numbers</p> <p>There are no names for any higher numbers.</p> </dd>
</dl> <h2>OTHER ISSUES</h2> <h3>2nd Person precedence</h3>
<p>If a verb has identical 1st and 2nd person singular forms, but different 1st and 2nd person plural forms, then when its plural is constructed, the 2nd person plural form is always preferred.</p>
<p>The author is not currently aware of any such verbs in English, but is not quite arrogant enough to assume <i>ipso facto</i> that none exist.</p> <h3>Nominative precedence</h3>
<p>The singular pronoun &quot;it&quot; presents a special problem because its plural form can vary, depending on its &quot;case&quot;. For example:</p>

<pre>        It ate my homework       -&gt;  They ate my homework
        It ate it                -&gt;  They ate them
        I fed my homework to it  -&gt;  I fed my homework to them
</pre>
<p>As a consequence of this ambiguity, &quot;PL()&quot; or &quot;PL_N&quot; have been implemented so that they always return the <i>nominative</i> plural (that is, &quot;they&quot;).</p>
<p>However, when asked for the plural of an unambiguously <i>accusative</i> &quot;it&quot; (namely, &quot;PL(&quot;to it&quot;)&quot;, &quot;PL_N(&quot;from it&quot;)&quot;, &quot;PL(&quot;with it&quot;)&quot;, etc.), both subroutines will correctly return the accusative plural (&quot;to them&quot;, &quot;from them&quot;, &quot;with them&quot;, etc.)</p> <h3>The plurality of zero</h3>
<p>The rules governing the choice between:</p>

<pre>      There were no errors.
</pre>
<p>and</p>

<pre>      There was no error.
</pre>
<p>are complex and often depend more on <i>intent</i> rather than <i>content</i>. Hence it is infeasible to specify such rules algorithmically.</p>
<p>Therefore, Lingua::EN::Text contents itself with the following compromise: If the governing number is zero, inflections always return the plural form unless the appropriate &quot;classical&quot; inflection is in effect, in which case the singular form is always returned.</p>
<p>Thus, the sequence:</p>

<pre>      NUM(0);
      print inflect &quot;There PL(was) NO(choice)&quot;;
</pre>
<p>produces &quot;There were no choices&quot;, whereas:</p>

<pre>      classical 'zero';     # or: classical(zero=&gt;1);
      NUM(0);
      print inflect &quot;There PL(was) NO(choice)&quot;;
</pre>
<p>it will print &quot;There was no choice&quot;.</p> <h3>Homographs with heterogeneous plurals</h3>
<p>Another context in which intent (and not content) sometimes determines plurality is where two distinct meanings of a word require different plurals. For example:</p>

<pre>      Three basses were stolen from the band's equipment trailer.
      Three bass were stolen from the band's aquarium.
      I put the mice next to the cheese.
      I put the mouses next to the computers.
      Several thoughts about leaving crossed my mind.
      Several thought about leaving across my lawn.
</pre>
<p>Lingua::EN::Inflect handles such words in two ways:</p>
<ul> <li>If both meanings of the word are the <i>same</i> part of speech (for example, &quot;bass&quot; is a noun in both sentences above), then one meaning is chosen as the &quot;usual&quot; meaning, and only that meaning's plural is ever returned by any of the inflection subroutines.</li> <li>If each meaning of the word is a different part of speech (for example, &quot;thought&quot; is both a noun and a verb), then the noun's plural is returned by &quot;PL()&quot; and &quot;PL_N()&quot; and the verb's plural is returned only by &quot;PL_V()&quot;.</li>
</ul>
<p>Such contexts are, fortunately, uncommon (particularly &quot;same-part-of-speech&quot; examples). An informal study of nearly 600 &quot;difficult plurals&quot; indicates that &quot;PL()&quot; can be relied upon to &quot;get it right&quot; about 98% of the time (although, of course, ichthyophilic guitarists or cyber-behaviouralists may experience higher rates of confusion).</p>
<p>If the choice of a particular &quot;usual inflection&quot; is considered inappropriate, it can always be reversed with a preliminary call to the corresponding &quot;def_...&quot; subroutine.</p> <h2>NOTE</h2>
<p>I'm not taking any further correspondence on:</p>
<dl> 
<dt>&quot;octopi&quot;.</dt> 
<dd>Despite the populist pandering of certain New World dictionaries, the plural is &quot;octopuses&quot; or (for the pedantic classicist) &quot;octopodes&quot;. The suffix &quot;-pus&quot; is Greek, not Latin, so the plural is &quot;-podes&quot;, not &quot;pi&quot;.</dd> 
<dt>&quot;virus&quot;.</dt> 
<dd>Had no plural in Latin (possibly because it was a mass noun). The only plural is the Anglicized &quot;viruses&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>BUGS AND IRRITATIONS</h2>
<p>The endless inconsistencies of English.</p>
<p>(<i>Please</i> report words for which the correct plural or indefinite article is not formed, so that the reliability of Lingua::EN::Inflect can be improved.)</p> <h2>COPYRIGHT</h2>
<pre> Copyright (c) 1997-2009, Damian Conway. All Rights Reserved.
 This module is free software. It may be used, redistributed
     and/or modified under the same terms as Perl itself.
</pre>
