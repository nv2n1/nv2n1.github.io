---
title: "charnames(3)"
name: "charnames"
section: "3"
letter: "c"
url: "/docs/linux/man/3-charnames/"
description: "charnames – access to Unicode character names and named character sequences; also define character names"
---

<p>charnames – access to Unicode character names and named character sequences; also define character names</p> <h2>SYNOPSIS</h2>
<pre><code> use charnames ':full';
 print "\N{GREEK SMALL LETTER SIGMA} is called sigma.\n";
 print "\N{LATIN CAPITAL LETTER E WITH VERTICAL LINE BELOW}",
       " is an officially named sequence of two Unicode characters\n";
 use charnames ':loose';
 print "\N{Greek small-letter  sigma}",
        "can be used to ignore case, underscores, most blanks,"
        "and when you aren't sure if the official name has hyphens\n";
 use charnames ':short';
 print "\N{greek:Sigma} is an upper-case sigma.\n";
 use charnames qw(cyrillic greek);
 print "\N{sigma} is Greek sigma, and \N{be} is Cyrillic b.\n";
 use utf8;
 use charnames ":full", ":alias" =&gt; {
   e_ACUTE =&gt; "LATIN SMALL LETTER E WITH ACUTE",
   mychar =&gt; 0xE8000,  # Private use area
   "自転車に乗る人" =&gt; "BICYCLIST"
 };
 print "\N{e_ACUTE} is a small letter e with an acute.\n";
 print "\N{mychar} allows me to name private use characters.\n";
 print "And I can create synonyms in other languages,",
       " such as \N{自転車に乗る人} for "BICYCLIST (U+1F6B4)\n";
 use charnames ();
 print charnames::viacode(0x1234); # prints "ETHIOPIC SYLLABLE SEE"
 printf "%04X", charnames::vianame("GOTHIC LETTER AHSA"); # prints
                                                          # "10330"
 print charnames::vianame("LATIN CAPITAL LETTER A"); # prints 65 on
                                                     # ASCII platforms;
                                                     # 193 on EBCDIC
 print charnames::string_vianame("LATIN CAPITAL LETTER A"); # prints "A"</code></pre><h2>DESCRIPTION</h2>
<p>Pragma &quot;use charnames&quot; is used to gain access to the names of the Unicode characters and named character sequences, and to allow you to define your own character and character sequence names.</p>
<p>All forms of the pragma enable use of the following 3 functions:</p>
<ul> <li>&quot;charnames::string_vianame(<i>name</i>)&quot; for run-time lookup of a either a character name or a named character sequence, returning its string representation</li> <li>&quot;charnames::vianame(<i>name</i>)&quot; for run-time lookup of a character name (but not a named character sequence) to get its ordinal value (code point)</li> <li>&quot;charnames::viacode(<i>code</i>)&quot; for run-time lookup of a code point to get its Unicode name.</li>
</ul>
<p>Starting in Perl v5.16, any occurrence of &quot;\N{<i>CHARNAME</i>}&quot; sequences in a double-quotish string automatically loads this module with arguments &quot;:full&quot; and &quot;:short&quot; (described below) if it hasn't already been loaded with different arguments, in order to compile the named Unicode character into position in the string. Prior to v5.16, an explicit &quot;use charnames&quot; was required to enable this usage. (However, prior to v5.16, the form &quot;use charnames ();&quot; did not enable &quot;\N{<i>CHARNAME</i>}&quot;.)</p>
<p>Note that &quot;\N{U+<i>...</i>}&quot;, where the <i>...</i> is a hexadecimal number, also inserts a character into a string. The character it inserts is the one whose Unicode code point (ordinal value) is equal to the number. For example, &quot;\N{U+263a}&quot; is the Unicode (white background, black foreground) smiley face equivalent to &quot;\N{WHITE SMILING FACE}&quot;. Also note, &quot;\N{<i>...</i>}&quot; can mean a regex quantifier instead of a character name, when the <i>...</i> is a number (or comma separated pair of numbers (see &quot;QUANTIFIERS&quot; in perlreref), and is not related to this pragma.</p>
<p>The &quot;charnames&quot; pragma supports arguments &quot;:full&quot;, &quot;:loose&quot;, &quot;:short&quot;, script names and customized aliases.</p>
<p>If &quot;:full&quot; is present, for expansion of &quot;\N{<i>CHARNAME</i>}&quot;, the string <i>CHARNAME</i> is first looked up in the list of standard Unicode character names.</p>
<p>&quot;:loose&quot; is a variant of &quot;:full&quot; which allows <i>CHARNAME</i> to be less precisely specified. Details are in &quot;LOOSE MATCHES&quot;.</p>
<p>If &quot;:short&quot; is present, and <i>CHARNAME</i> has the form &quot;<i>SCRIPT</i>:<i>CNAME</i>&quot;, then <i>CNAME</i> is looked up as a letter in script <i>SCRIPT</i>, as described in the next paragraph. Or, if &quot;use charnames&quot; is used with script name arguments, then for &quot;\N{<i>CHARNAME</i>}&quot; the name <i>CHARNAME</i> is looked up as a letter in the given scripts (in the specified order). Customized aliases can override these, and are explained in &quot;CUSTOM ALIASES&quot;.</p>
<p>For lookup of <i>CHARNAME</i> inside a given script <i>SCRIPTNAME</i>, this pragma looks in the table of standard Unicode names for the names</p>

<pre>  SCRIPTNAME CAPITAL LETTER CHARNAME
  SCRIPTNAME SMALL LETTER CHARNAME
  SCRIPTNAME LETTER CHARNAME
</pre>
<p>If <i>CHARNAME</i> is all lowercase, then the &quot;CAPITAL&quot; variant is ignored, otherwise the &quot;SMALL&quot; variant is ignored, and both <i>CHARNAME</i> and <i>SCRIPTNAME</i> are converted to all uppercase for look-up. Other than that, both of them follow loose rules if &quot;:loose&quot; is also specified; strict otherwise.</p>
<p>Note that &quot;\N{...}&quot; is compile-time; it's a special form of string constant used inside double-quotish strings; this means that you cannot use variables inside the &quot;\N{...}&quot;. If you want similar run-time functionality, use <b>charnames::string_vianame()</b>.</p>
<p>Note, starting in Perl 5.18, the name &quot;BELL&quot; refers to the Unicode character U+1F514, instead of the traditional U+0007. For the latter, use &quot;ALERT&quot; or &quot;BEL&quot;.</p>
<p>It is a syntax error to use &quot;\N{NAME}&quot; where &quot;NAME&quot; is unknown.</p>
<p>For &quot;\N{NAME}&quot;, it is a fatal error if &quot;use bytes&quot; is in effect and the input name is that of a character that won't fit into a byte (i.e., whose ordinal is above 255).</p>
<p>Otherwise, any string that includes a &quot;\N{<i>charname</i>}&quot; or &quot;\N{U+<i>code point</i>}&quot; will automatically have Unicode rules (see &quot;Byte and Character Semantics&quot; in perlunicode).</p> <h2>LOOSE MATCHES</h2>
<p>By specifying &quot;:loose&quot;, Unicode's loose character name matching &lt;http://www.unicode.org/reports/tr44#Matching_Rules&gt; rules are selected instead of the strict exact match used otherwise. That means that <i>CHARNAME</i> doesn't have to be so precisely specified. Upper/lower case doesn't matter (except with scripts as mentioned above), nor do any underscores, and the only hyphens that matter are those at the beginning or end of a word in the name (with one exception: the hyphen in U+1180 &quot;HANGUL JUNGSEONG O-E&quot; does matter). Also, blanks not adjacent to hyphens don't matter. The official Unicode names are quite variable as to where they use hyphens versus spaces to separate word-like units, and this option allows you to not have to care as much. The reason non-medial hyphens matter is because of cases like U+0F60 &quot;TIBETAN LETTER -A&quot; versus U+0F68 &quot;TIBETAN LETTER A&quot;. The hyphen here is significant, as is the space before it, and so both must be included.</p>
<p>&quot;:loose&quot; slows down look-ups by a factor of 2 to 3 versus &quot;:full&quot;, but the trade-off may be worth it to you. Each individual look-up takes very little time, and the results are cached, so the speed difference would become a factor only in programs that do look-ups of many different spellings, and probably only when those look-ups are through vianame() and string_vianame(), since &quot;\N{...}&quot; look-ups are done at compile time.</p> <h2>ALIASES</h2>
<p>Starting in Unicode 6.1 and Perl v5.16, Unicode defines many abbreviations and names that were formerly Perl extensions, and some additional ones that Perl did not previously accept. The list is getting too long to reproduce here, but you can get the complete list from the Unicode web site: &lt;http://www.unicode.org/Public/UNIDATA/NameAliases.txt&gt;.</p>
<p>Earlier versions of Perl accepted almost all the 6.1 names. These were most extensively documented in the v5.14 version of this pod: &lt;http://perldoc.perl.org/5.14.0/charnames.html#ALIASES&gt;.</p> <h2>CUSTOM ALIASES</h2>
<p>You can add customized aliases to standard (&quot;:full&quot;) Unicode naming conventions. The aliases override any standard definitions, so, if you're twisted enough, you can change &quot;\N{LATIN CAPITAL LETTER A}&quot; to mean &quot;B&quot;, etc.</p>
<p>Aliases must begin with a character that is alphabetic. After that, each may contain any combination of word (&quot;\w&quot;) characters, SPACE (U+0020), HYPHEN-MINUS (U+002D), LEFT PARENTHESIS (U+0028), and RIGHT PARENTHESIS (U+0029). These last two should never have been allowed in names, and are retained for backwards compatibility only, and may be deprecated and removed in future releases of Perl, so don't use them for new names. (More precisely, the first character of a name you specify must be something that matches all of &quot;\p{ID_Start}&quot;, &quot;\p{Alphabetic}&quot;, and &quot;\p{Gc=Letter}&quot;. This makes sure it is what any reasonable person would view as an alphabetic character. And, the continuation characters that match &quot;\w&quot; must also match &quot;\p{ID_Continue}&quot;.) Starting with Perl v5.18, any Unicode characters meeting the above criteria may be used; prior to that only Latin1-range characters were acceptable.</p>
<p>An alias can map to either an official Unicode character name (not a loose matched name) or to a numeric code point (ordinal). The latter is useful for assigning names to code points in Unicode private use areas such as U+E800 through U+F8FF. A numeric code point must be a non-negative integer, or a string beginning with &quot;U+&quot; or &quot;0x&quot; with the remainder considered to be a hexadecimal integer. A literal numeric constant must be unsigned; it will be interpreted as hex if it has a leading zero or contains non-decimal hex digits; otherwise it will be interpreted as decimal. If it begins with &quot;U+&quot;, it is interpreted as the Unicode code point; otherwise it is interpreted as native. (Only code points below 256 can differ between Unicode and native.) Thus &quot;U+41&quot; is always the Latin letter &quot;A&quot;; but 0x41 can be &quot;NO-BREAK SPACE&quot; on EBCDIC platforms.</p>
<p>Aliases are added either by the use of anonymous hashes:</p>

<pre>    use charnames &quot;:alias&quot; =&gt; {
        e_ACUTE =&gt; &quot;LATIN SMALL LETTER E WITH ACUTE&quot;,
        mychar1 =&gt; 0xE8000,
        };
    my $str = &quot;\N{e_ACUTE}&quot;;
</pre>
<p>or by using a file containing aliases:</p>

<pre>    use charnames &quot;:alias&quot; =&gt; &quot;pro&quot;;
</pre>
<p>This will try to read &quot;unicore/pro_alias.pl&quot; from the @INC path. This file should return a list in plain perl:</p>

<pre>    (
    A_GRAVE         =&gt; &quot;LATIN CAPITAL LETTER A WITH GRAVE&quot;,
    A_CIRCUM        =&gt; &quot;LATIN CAPITAL LETTER A WITH CIRCUMFLEX&quot;,
    A_DIAERES       =&gt; &quot;LATIN CAPITAL LETTER A WITH DIAERESIS&quot;,
    A_TILDE         =&gt; &quot;LATIN CAPITAL LETTER A WITH TILDE&quot;,
    A_BREVE         =&gt; &quot;LATIN CAPITAL LETTER A WITH BREVE&quot;,
    A_RING          =&gt; &quot;LATIN CAPITAL LETTER A WITH RING ABOVE&quot;,
    A_MACRON        =&gt; &quot;LATIN CAPITAL LETTER A WITH MACRON&quot;,
    mychar2         =&gt; &quot;U+E8001&quot;,
    );
</pre>
<p>Both these methods insert &quot;:full&quot; automatically as the first argument (if no other argument is given), and you can give the &quot;:full&quot; explicitly as well, like</p>

<pre>    use charnames &quot;:full&quot;, &quot;:alias&quot; =&gt; &quot;pro&quot;;
</pre>
<p>&quot;:loose&quot; has no effect with these. Input names must match exactly, using &quot;:full&quot; rules.</p>
<p>Also, both these methods currently allow only single characters to be named. To name a sequence of characters, use a custom translator (described below).</p> <h2>charnames::string_vianame(<i>name</i>)</h2>
<p>This is a runtime equivalent to &quot;\N{...}&quot;. <i>name</i> can be any expression that evaluates to a name accepted by &quot;\N{...}&quot; under the &quot;:full&quot; option to &quot;charnames&quot;. In addition, any other options for the controlling &quot;use charnames&quot; in the same scope apply, like &quot;:loose&quot; or any script list, &quot;:short&quot; option, or custom aliases you may have defined.</p>
<p>The only differences are due to the fact that &quot;string_vianame&quot; is run-time and &quot;\N{}&quot; is compile time. You can't interpolate inside a &quot;\N{}&quot;, (so &quot;\N{$variable}&quot; doesn't work); and if the input name is unknown, &quot;string_vianame&quot; returns &quot;undef&quot; instead of it being a syntax error.</p> <h2>charnames::vianame(<i>name</i>)</h2>
<p>This is similar to &quot;string_vianame&quot;. The main difference is that under most circumstances, &quot;vianame&quot; returns an ordinal code point, whereas &quot;string_vianame&quot; returns a string. For example,</p>

<pre>   printf &quot;U+%04X&quot;, charnames::vianame(&quot;FOUR TEARDROP-SPOKED ASTERISK&quot;);
</pre>
<p>prints &quot;U+2722&quot;.</p>
<p>This leads to the other two differences. Since a single code point is returned, the function can't handle named character sequences, as these are composed of multiple characters (it returns &quot;undef&quot; for these. And, the code point can be that of any character, even ones that aren't legal under the &quot;use bytes&quot; pragma,</p>
<p>See &quot;BUGS&quot; for the circumstances in which the behavior differs from that described above.</p> <h2>charnames::viacode(<i>code</i>)</h2>
<p>Returns the full name of the character indicated by the numeric code. For example,</p>

<pre>    print charnames::viacode(0x2722);
</pre>
<p>prints &quot;FOUR TEARDROP-SPOKED ASTERISK&quot;.</p>
<p>The name returned is the &quot;best&quot; (defined below) official name or alias for the code point, if available; otherwise your custom alias for it, if defined; otherwise &quot;undef&quot;. This means that your alias will only be returned for code points that don't have an official Unicode name (nor alias) such as private use code points.</p>
<p>If you define more than one name for the code point, it is indeterminate which one will be returned.</p>
<p>As mentioned, the function returns &quot;undef&quot; if no name is known for the code point. In Unicode the proper name for these is the empty string, which &quot;undef&quot; stringifies to. (If you ask for a code point past the legal Unicode maximum of U+10FFFF that you haven't assigned an alias to, you get &quot;undef&quot; plus a warning.)</p>
<p>The input number must be a non-negative integer, or a string beginning with &quot;U+&quot; or &quot;0x&quot; with the remainder considered to be a hexadecimal integer. A literal numeric constant must be unsigned; it will be interpreted as hex if it has a leading zero or contains non-decimal hex digits; otherwise it will be interpreted as decimal. If it begins with &quot;U+&quot;, it is interpreted as the Unicode code point; otherwise it is interpreted as native. (Only code points below 256 can differ between Unicode and native.) Thus &quot;U+41&quot; is always the Latin letter &quot;A&quot;; but 0x41 can be &quot;NO-BREAK SPACE&quot; on EBCDIC platforms.</p>
<p>As mentioned above under &quot;ALIASES&quot;, Unicode 6.1 defines extra names (synonyms or aliases) for some code points, most of which were already available as Perl extensions. All these are accepted by &quot;\N{...}&quot; and the other functions in this module, but &quot;viacode&quot; has to choose which one name to return for a given input code point, so it returns the &quot;best&quot; name. To understand how this works, it is helpful to know more about the Unicode name properties. All code points actually have only a single name, which (starting in Unicode 2.0) can never change once a character has been assigned to the code point. But mistakes have been made in assigning names, for example sometimes a clerical error was made during the publishing of the Standard which caused words to be misspelled, and there was no way to correct those. The Name_Alias property was eventually created to handle these situations. If a name was wrong, a corrected synonym would be published for it, using Name_Alias. &quot;viacode&quot; will return that corrected synonym as the &quot;best&quot; name for a code point. (It is even possible, though it hasn't happened yet, that the correction itself will need to be corrected, and so another Name_Alias can be created for that code point; &quot;viacode&quot; will return the most recent correction.)</p>
<p>The Unicode name for each of the control characters (such as LINE FEED) is the empty string. However almost all had names assigned by other standards, such as the ASCII Standard, or were in common use. &quot;viacode&quot; returns these names as the &quot;best&quot; ones available. Unicode 6.1 has created Name_Aliases for each of them, including alternate names, like NEW LINE. &quot;viacode&quot; uses the original name, &quot;LINE FEED&quot; in preference to the alternate. Similarly the name returned for U+FEFF is &quot;ZERO WIDTH NO-BREAK SPACE&quot;, not &quot;BYTE ORDER MARK&quot;.</p>
<p>Until Unicode 6.1, the 4 control characters U+0080, U+0081, U+0084, and U+0099 did not have names nor aliases. To preserve backwards compatibility, any alias you define for these code points will be returned by this function, in preference to the official name.</p>
<p>Some code points also have abbreviated names, such as &quot;LF&quot; or &quot;NL&quot;. &quot;viacode&quot; never returns these.</p>
<p>Because a name correction may be added in future Unicode releases, the name that &quot;viacode&quot; returns may change as a result. This is a rare event, but it does happen.</p> <h2>CUSTOM TRANSLATORS</h2>
<p>The mechanism of translation of &quot;\N{...}&quot; escapes is general and not hardwired into <i>charnames.pm</i>. A module can install custom translations (inside the scope which &quot;use&quot;s the module) with the following magic incantation:</p>

<pre>    sub import {
        shift;
        $^H{charnames} = \&amp;translator;
    }
</pre>
<p>Here <b>translator()</b> is a subroutine which takes <i>CHARNAME</i> as an argument, and returns text to insert into the string instead of the &quot;\N{<i>CHARNAME</i>}&quot; escape.</p>
<p>This is the only way you can create a custom named sequence of code points.</p>
<p>Since the text to insert should be different in &quot;bytes&quot; mode and out of it, the function should check the current state of &quot;bytes&quot;-flag as in:</p>

<pre>    use bytes ();                      # for $bytes::hint_bits
    sub translator {
        if ($^H &amp; $bytes::hint_bits) {
            return bytes_translator(@_);
        }
        else {
            return utf8_translator(@_);
        }
    }
</pre>
<p>See &quot;CUSTOM ALIASES&quot; above for restrictions on <i>CHARNAME</i>.</p>
<p>Of course, &quot;vianame&quot;, &quot;viacode&quot;, and &quot;string_vianame&quot; would need to be overridden as well.</p> <h2>BUGS</h2>
<p><b>vianame()</b> normally returns an ordinal code point, but when the input name is of the form &quot;U+...&quot;, it returns a chr instead. In this case, if &quot;use bytes&quot; is in effect and the character won't fit into a byte, it returns &quot;undef&quot; and raises a warning.</p>
<p>Since evaluation of the translation function (see &quot;CUSTOM TRANSLATORS&quot;) happens in the middle of compilation (of a string literal), the translation function should not do any &quot;eval&quot;s or &quot;require&quot;s. This restriction should be lifted (but is low priority) in a future version of Perl.</p>
