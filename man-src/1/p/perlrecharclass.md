---

title: "perlrecharclass(1)"
name: "perlrecharclass"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlrecharclass/"
description: "perlrecharclass – Perl Regular Expression Character Classes"
---

<p>perlrecharclass – Perl Regular Expression Character Classes</p> <h2>DESCRIPTION</h2>
<p>The top level documentation about Perl regular expressions is found in perlre.</p>
<p>This manual page discusses the syntax and use of character classes in Perl regular expressions.</p>
<p>A character class is a way of denoting a set of characters in such a way that one character of the set is matched. It's important to remember that: matching a character class consumes exactly one character in the source string. (The source string is the string the regular expression is matched against.)</p>
<p>There are three types of character classes in Perl regular expressions: the dot, backslash sequences, and the form enclosed in square brackets. Keep in mind, though, that often the term &quot;character class&quot; is used to mean just the bracketed form. Certainly, most Perl documentation does that.</p> <h3>The dot</h3>
<p>The dot (or period), &quot;.&quot; is probably the most used, and certainly the most well-known character class. By default, a dot matches any character, except for the newline. That default can be changed to add matching the newline by using the <i>single line</i> modifier: for the entire regular expression with the &quot;/s&quot; modifier, or locally with &quot;(?s)&quot; (and even globally within the scope of &quot;use re '/s'&quot;). (The &quot;\N&quot; backslash sequence, described below, matches any character except newline without regard to the <i>single line</i> modifier.)</p>
<p>Here are some examples:</p>

<pre> &quot;a&quot;  =~  /./       # Match
 &quot;.&quot;  =~  /./       # Match
 &quot;&quot;   =~  /./       # No match (dot has to match a character)
 &quot;\n&quot; =~  /./       # No match (dot does not match a newline)
 &quot;\n&quot; =~  /./s      # Match (global 'single line' modifier)
 &quot;\n&quot; =~  /(?s:.)/  # Match (local 'single line' modifier)
 &quot;ab&quot; =~  /^.$/     # No match (dot matches one character)
</pre> <h3>Backslash sequences</h3>
<p>A backslash sequence is a sequence of characters, the first one of which is a backslash. Perl ascribes special meaning to many such sequences, and some of these are character classes. That is, they match a single character each, provided that the character belongs to the specific set of characters defined by the sequence.</p>
<p>Here's a list of the backslash sequences that are character classes. They are discussed in more detail below. (For the backslash sequences that aren't character classes, see perlrebackslash.)</p>

<pre> \d             Match a decimal digit character.
 \D             Match a non-decimal-digit character.
 \w             Match a &quot;word&quot; character.
 \W             Match a non-&quot;word&quot; character.
 \s             Match a whitespace character.
 \S             Match a non-whitespace character.
 \h             Match a horizontal whitespace character.
 \H             Match a character that isn't horizontal whitespace.
 \v             Match a vertical whitespace character.
 \V             Match a character that isn't vertical whitespace.
 \N             Match a character that isn't a newline.
 \pP, \p{Prop}  Match a character that has the given Unicode property.
 \PP, \P{Prop}  Match a character that doesn't have the Unicode property
</pre>
<p><i>\N</i></p>
<p>&quot;\N&quot;, available starting in v5.12, like the dot, matches any character that is not a newline. The difference is that &quot;\N&quot; is not influenced by the <i>single line</i> regular expression modifier (see &quot;The dot&quot; above). Note that the form &quot;\N{...}&quot; may mean something completely different. When the &quot;{...}&quot; is a quantifier, it means to match a non-newline character that many times. For example, &quot;\N{3}&quot; means to match 3 non-newlines; &quot;\N{5,}&quot; means to match 5 or more non-newlines. But if &quot;{...}&quot; is not a legal quantifier, it is presumed to be a named character. See charnames for those. For example, none of &quot;\N{COLON}&quot;, &quot;\N{4F}&quot;, and &quot;\N{F4}&quot; contain legal quantifiers, so Perl will try to find characters whose names are respectively &quot;COLON&quot;, &quot;4F&quot;, and &quot;F4&quot;.</p>
<p><i>Digits</i></p>
<p>&quot;\d&quot; matches a single character considered to be a decimal <i>digit</i>. If the &quot;/a&quot; regular expression modifier is in effect, it matches [0-9]. Otherwise, it matches anything that is matched by &quot;\p{Digit}&quot;, which includes [0-9]. (An unlikely possible exception is that under locale matching rules, the current locale might not have &quot;[0-9]&quot; matched by &quot;\d&quot;, and/or might match other characters whose code point is less than 256. The only such locale definitions that are legal would be to match &quot;[0-9]&quot; plus another set of 10 consecutive digit characters; anything else would be in violation of the C language standard, but Perl doesn't currently assume anything in regard to this.)</p>
<p>What this means is that unless the &quot;/a&quot; modifier is in effect &quot;\d&quot; not only matches the digits '0' - '9', but also Arabic, Devanagari, and digits from other languages. This may cause some confusion, and some security issues.</p>
<p>Some digits that &quot;\d&quot; matches look like some of the [0-9] ones, but have different values. For example, BENGALI DIGIT FOUR (U+09EA) looks very much like an ASCII DIGIT EIGHT (U+0038), and LEPCHA DIGIT SIX (U+1C46) looks very much like an ASCII DIGIT FIVE (U+0035). An application that is expecting only the ASCII digits might be misled, or if the match is &quot;\d+&quot;, the matched string might contain a mixture of digits from different writing systems that look like they signify a number different than they actually do. &quot;<b>num()</b>&quot; in Unicode::UCD can be used to safely calculate the value, returning &quot;undef&quot; if the input string contains such a mixture. Otherwise, for example, a displayed price might be deliberately different than it appears.</p>
<p>What &quot;\p{Digit}&quot; means (and hence &quot;\d&quot; except under the &quot;/a&quot; modifier) is &quot;\p{General_Category=Decimal_Number}&quot;, or synonymously, &quot;\p{General_Category=Digit}&quot;. Starting with Unicode version 4.1, this is the same set of characters matched by &quot;\p{Numeric_Type=Decimal}&quot;. But Unicode also has a different property with a similar name, &quot;\p{Numeric_Type=Digit}&quot;, which matches a completely different set of characters. These characters are things such as &quot;CIRCLED DIGIT ONE&quot; or subscripts, or are from writing systems that lack all ten digits.</p>
<p>The design intent is for &quot;\d&quot; to exactly match the set of characters that can safely be used with &quot;normal&quot; big-endian positional decimal syntax, where, for example 123 means one 'hundred', plus two 'tens', plus three 'ones'. This positional notation does not necessarily apply to characters that match the other type of &quot;digit&quot;, &quot;\p{Numeric_Type=Digit}&quot;, and so &quot;\d&quot; doesn't match them.</p>
<p>The Tamil digits (U+0BE6 - U+0BEF) can also legally be used in old-style Tamil numbers in which they would appear no more than one in a row, separated by characters that mean &quot;times 10&quot;, &quot;times 100&quot;, etc. (See &lt;https://www.unicode.org/notes/tn21&gt;.)</p>
<p>Any character not matched by &quot;\d&quot; is matched by &quot;\D&quot;.</p>
<p><i>Word characters</i></p>
<p>A &quot;\w&quot; matches a single alphanumeric character (an alphabetic character, or a decimal digit); or a connecting punctuation character, such as an underscore (&quot;_&quot;); or a &quot;mark&quot; character (like some sort of accent) that attaches to one of those. It does not match a whole word. To match a whole word, use &quot;\w+&quot;. This isn't the same thing as matching an English word, but in the ASCII range it is the same as a string of Perl-identifier characters.</p>
<dl> 
<dt>If the &quot;/a&quot; modifier is in effect ...</dt> 
<dd>&quot;\w&quot; matches the 63 characters [a-zA-Z0-9_].</dd> 
<dt>otherwise ...</dt> 

</dl> <dl> 
<dt>For code points above 255 ...</dt> 
<dd>&quot;\w&quot; matches the same as &quot;\p{Word}&quot; matches in this range. That is, it matches Thai letters, Greek letters, etc. This includes connector punctuation (like the underscore) which connect two words together, or diacritics, such as a &quot;COMBINING TILDE&quot; and the modifier letters, which are generally used to add auxiliary markings to letters.</dd> 
<dt>For code points below 256 ...</dt> 

</dl> <dl> 
<dt>if locale rules are in effect ...</dt> 
<dd>&quot;\w&quot; matches the platform's native underscore character plus whatever the locale considers to be alphanumeric.</dd> 
<dt>if, instead, Unicode rules are in effect ...</dt> 
<dd>&quot;\w&quot; matches exactly what &quot;\p{Word}&quot; matches.</dd> 
<dt>otherwise ...</dt> 
<dd>&quot;\w&quot; matches [a-zA-Z0-9_].</dd>
</dl>  
<p>Which rules apply are determined as described in &quot;Which character set modifier is in effect?&quot; in perlre.</p>
<p>There are a number of security issues with the full Unicode list of word characters. See &lt;https://unicode.org/reports/tr36&gt;.</p>
<p>Also, for a somewhat finer-grained set of characters that are in programming language identifiers beyond the ASCII range, you may wish to instead use the more customized &quot;Unicode Properties&quot;, &quot;\p{ID_Start}&quot;, &quot;\p{ID_Continue}&quot;, &quot;\p{XID_Start}&quot;, and &quot;\p{XID_Continue}&quot;. See &lt;https://unicode.org/reports/tr31&gt;.</p>
<p>Any character not matched by &quot;\w&quot; is matched by &quot;\W&quot;.</p>
<p><i>Whitespace</i></p>
<p>&quot;\s&quot; matches any single character considered whitespace.</p>
<dl> 
<dt>If the &quot;/a&quot; modifier is in effect ...</dt> 
<dd>In all Perl versions, &quot;\s&quot; matches the 5 characters [\t\n\f\r ]; that is, the horizontal tab, the newline, the form feed, the carriage return, and the space. Starting in Perl v5.18, it also matches the vertical tab, &quot;\cK&quot;. See note &quot;[1]&quot; below for a discussion of this.</dd> 
<dt>otherwise ...</dt> 

</dl> <dl> 
<dt>For code points above 255 ...</dt> 
<dd>&quot;\s&quot; matches exactly the code points above 255 shown with an &quot;s&quot; column in the table below.</dd> 
<dt>For code points below 256 ...</dt> 

</dl> <dl> 
<dt>if locale rules are in effect ...</dt> 
<dd>&quot;\s&quot; matches whatever the locale considers to be whitespace.</dd> 
<dt>if, instead, Unicode rules are in effect ...</dt> 
<dd>&quot;\s&quot; matches exactly the characters shown with an &quot;s&quot; column in the table below.</dd> 
<dt>otherwise ...</dt> 
<dd>&quot;\s&quot; matches [\t\n\f\r ] and, starting in Perl v5.18, the vertical tab, &quot;\cK&quot;. (See note &quot;[1]&quot; below for a discussion of this.) Note that this list doesn't include the non-breaking space.</dd>
</dl>  
<p>Which rules apply are determined as described in &quot;Which character set modifier is in effect?&quot; in perlre.</p>
<p>Any character not matched by &quot;\s&quot; is matched by &quot;\S&quot;.</p>
<p>&quot;\h&quot; matches any character considered horizontal whitespace; this includes the platform's space and tab characters and several others listed in the table below. &quot;\H&quot; matches any character not considered horizontal whitespace. They use the platform's native character set, and do not consider any locale that may otherwise be in use.</p>
<p>&quot;\v&quot; matches any character considered vertical whitespace; this includes the platform's carriage return and line feed characters (newline) plus several other characters, all listed in the table below. &quot;\V&quot; matches any character not considered vertical whitespace. They use the platform's native character set, and do not consider any locale that may otherwise be in use.</p>
<p>&quot;\R&quot; matches anything that can be considered a newline under Unicode rules. It can match a multi-character sequence. It cannot be used inside a bracketed character class; use &quot;\v&quot; instead (vertical whitespace). It uses the platform's native character set, and does not consider any locale that may otherwise be in use. Details are discussed in perlrebackslash.</p>
<p>Note that unlike &quot;\s&quot; (and &quot;\d&quot; and &quot;\w&quot;), &quot;\h&quot; and &quot;\v&quot; always match the same characters, without regard to other factors, such as the active locale or whether the source string is in UTF-8 format.</p>
<p>One might think that &quot;\s&quot; is equivalent to &quot;[\h\v]&quot;. This is indeed true starting in Perl v5.18, but prior to that, the sole difference was that the vertical tab (&quot;\cK&quot;) was not matched by &quot;\s&quot;.</p>
<p>The following table is a complete listing of characters matched by &quot;\s&quot;, &quot;\h&quot; and &quot;\v&quot; as of Unicode 14.0.</p>
<p>The first column gives the Unicode code point of the character (in hex format), the second column gives the (Unicode) name. The third column indicates by which class(es) the character is matched (assuming no locale is in effect that changes the &quot;\s&quot; matching).</p>

<pre> 0x0009        CHARACTER TABULATION   h s
 0x000a              LINE FEED (LF)    vs
 0x000b             LINE TABULATION    vs  [1]
 0x000c              FORM FEED (FF)    vs
 0x000d        CARRIAGE RETURN (CR)    vs
 0x0020                       SPACE   h s
 0x0085             NEXT LINE (NEL)    vs  [2]
 0x00a0              NO-BREAK SPACE   h s  [2]
 0x1680            OGHAM SPACE MARK   h s
 0x2000                     EN QUAD   h s
 0x2001                     EM QUAD   h s
 0x2002                    EN SPACE   h s
 0x2003                    EM SPACE   h s
 0x2004          THREE-PER-EM SPACE   h s
 0x2005           FOUR-PER-EM SPACE   h s
 0x2006            SIX-PER-EM SPACE   h s
 0x2007                FIGURE SPACE   h s
 0x2008           PUNCTUATION SPACE   h s
 0x2009                  THIN SPACE   h s
 0x200a                  HAIR SPACE   h s
 0x2028              LINE SEPARATOR    vs
 0x2029         PARAGRAPH SEPARATOR    vs
 0x202f       NARROW NO-BREAK SPACE   h s
 0x205f   MEDIUM MATHEMATICAL SPACE   h s
 0x3000           IDEOGRAPHIC SPACE   h s
</pre>
<dl> 
<dt>[1]</dt> 
<dd>Prior to Perl v5.18, &quot;\s&quot; did not match the vertical tab. &quot;[^\S\cK]&quot; (obscurely) matches what &quot;\s&quot; traditionally did.</dd> 
<dt>[2]</dt> 
<dd>NEXT LINE and NO-BREAK SPACE may or may not match &quot;\s&quot; depending on the rules in effect. See the beginning of this section.</dd>
</dl>
<p><i>Unicode Properties</i></p>
<p>&quot;\pP&quot; and &quot;\p{Prop}&quot; are character classes to match characters that fit given Unicode properties. One letter property names can be used in the &quot;\pP&quot; form, with the property name following the &quot;\p&quot;, otherwise, braces are required. When using braces, there is a single form, which is just the property name enclosed in the braces, and a compound form which looks like &quot;\p{name=value}&quot;, which means to match if the property &quot;name&quot; for the character has that particular &quot;value&quot;. For instance, a match for a number can be written as &quot;/\pN/&quot; or as &quot;/\p{Number}/&quot;, or as &quot;/\p{Number=True}/&quot;. Lowercase letters are matched by the property <i>Lowercase_Letter</i> which has the short form <i>Ll</i>. They need the braces, so are written as &quot;/\p{Ll}/&quot; or &quot;/\p{Lowercase_Letter}/&quot;, or &quot;/\p{General_Category=Lowercase_Letter}/&quot; (the underscores are optional). &quot;/\pLl/&quot; is valid, but means something different. It matches a two character string: a letter (Unicode property &quot;\pL&quot;), followed by a lowercase &quot;l&quot;.</p>
<p>What a Unicode property matches is never subject to locale rules, and if locale rules are not otherwise in effect, the use of a Unicode property will force the regular expression into using Unicode rules, if it isn't already.</p>
<p>Note that almost all properties are immune to case-insensitive matching. That is, adding a &quot;/i&quot; regular expression modifier does not change what they match. But there are two sets that are affected. The first set is &quot;Uppercase_Letter&quot;, &quot;Lowercase_Letter&quot;, and &quot;Titlecase_Letter&quot;, all of which match &quot;Cased_Letter&quot; under &quot;/i&quot; matching. The second set is &quot;Uppercase&quot;, &quot;Lowercase&quot;, and &quot;Titlecase&quot;, all of which match &quot;Cased&quot; under &quot;/i&quot; matching. (The difference between these sets is that some things, such as Roman numerals, come in both upper and lower case, so they are &quot;Cased&quot;, but aren't considered to be letters, so they aren't &quot;Cased_Letter&quot;s. They're actually &quot;Letter_Number&quot;s.) This set also includes its subsets &quot;PosixUpper&quot; and &quot;PosixLower&quot;, both of which under &quot;/i&quot; match &quot;PosixAlpha&quot;.</p>
<p>For more details on Unicode properties, see &quot;Unicode Character Properties&quot; in perlunicode; for a complete list of possible properties, see &quot;Properties accessible through \p{} and \P{}&quot; in perluniprops, which notes all forms that have &quot;/i&quot; differences. It is also possible to define your own properties. This is discussed in &quot;User-Defined Character Properties&quot; in perlunicode.</p>
<p>Unicode properties are defined (surprise!) only on Unicode code points. Starting in v5.20, when matching against &quot;\p&quot; and &quot;\P&quot;, Perl treats non-Unicode code points (those above the legal Unicode maximum of 0x10FFFF) as if they were typical unassigned Unicode code points.</p>
<p>Prior to v5.20, Perl raised a warning and made all matches fail on non-Unicode code points. This could be somewhat surprising:</p>

<pre> chr(0x110000) =~ \p{ASCII_Hex_Digit=True}     # Fails on Perls &lt; v5.20.
 chr(0x110000) =~ \p{ASCII_Hex_Digit=False}    # Also fails on Perls
                                               # &lt; v5.20
</pre>
<p>Even though these two matches might be thought of as complements, until v5.20 they were so only on Unicode code points.</p>
<p>Starting in perl v5.30, wildcards are allowed in Unicode property values. See &quot;Wildcards in Property Values&quot; in perlunicode.</p>
<p>Examples</p>

<pre> &quot;a&quot;  =~  /\w/      # Match, &quot;a&quot; is a 'word' character.
 &quot;7&quot;  =~  /\w/      # Match, &quot;7&quot; is a 'word' character as well.
 &quot;a&quot;  =~  /\d/      # No match, &quot;a&quot; isn't a digit.
 &quot;7&quot;  =~  /\d/      # Match, &quot;7&quot; is a digit.
 &quot; &quot;  =~  /\s/      # Match, a space is whitespace.
 &quot;a&quot;  =~  /\D/      # Match, &quot;a&quot; is a non-digit.
 &quot;7&quot;  =~  /\D/      # No match, &quot;7&quot; is not a non-digit.
 &quot; &quot;  =~  /\S/      # No match, a space is not non-whitespace.
 &quot; &quot;  =~  /\h/      # Match, space is horizontal whitespace.
 &quot; &quot;  =~  /\v/      # No match, space is not vertical whitespace.
 &quot;\r&quot; =~  /\v/      # Match, a return is vertical whitespace.
 &quot;a&quot;  =~  /\pL/     # Match, &quot;a&quot; is a letter.
 &quot;a&quot;  =~  /\p{Lu}/  # No match, /\p{Lu}/ matches upper case letters.
 &quot;\x{0e0b}&quot; =~ /\p{Thai}/  # Match, \x{0e0b} is the character
                           # 'THAI CHARACTER SO SO', and that's in
                           # Thai Unicode class.
 &quot;a&quot;  =~  /\P{Lao}/ # Match, as &quot;a&quot; is not a Laotian character.
</pre>
<p>It is worth emphasizing that &quot;\d&quot;, &quot;\w&quot;, etc, match single characters, not complete numbers or words. To match a number (that consists of digits), use &quot;\d+&quot;; to match a word, use &quot;\w+&quot;. But be aware of the security considerations in doing so, as mentioned above.</p> <h3>Bracketed Character Classes</h3>
<p>The third form of character class you can use in Perl regular expressions is the bracketed character class. In its simplest form, it lists the characters that may be matched, surrounded by square brackets, like this: &quot;[aeiou]&quot;. This matches one of &quot;a&quot;, &quot;e&quot;, &quot;i&quot;, &quot;o&quot; or &quot;u&quot;. Like the other character classes, exactly one character is matched.* To match a longer string consisting of characters mentioned in the character class, follow the character class with a quantifier. For instance, &quot;[aeiou]+&quot; matches one or more lowercase English vowels.</p>
<p>Repeating a character in a character class has no effect; it's considered to be in the set only once.</p>
<p>Examples:</p>

<pre> &quot;e&quot;  =~  /[aeiou]/        # Match, as &quot;e&quot; is listed in the class.
 &quot;p&quot;  =~  /[aeiou]/        # No match, &quot;p&quot; is not listed in the class.
 &quot;ae&quot; =~  /^[aeiou]$/      # No match, a character class only matches
                           # a single character.
 &quot;ae&quot; =~  /^[aeiou]+$/     # Match, due to the quantifier.
 -------
</pre>
<p>* There are two exceptions to a bracketed character class matching a single character only. Each requires special handling by Perl to make things work:</p>
<ul> <li>When the class is to match caselessly under &quot;/i&quot; matching rules, and a character that is explicitly mentioned inside the class matches a multiple-character sequence caselessly under Unicode rules, the class will also match that sequence. For example, Unicode says that the letter &quot;LATIN SMALL LETTER SHARP S&quot; should match the sequence &quot;ss&quot; under &quot;/i&quot; rules. Thus,  <pre> 'ss' =~ /\A\N{LATIN SMALL LETTER SHARP S}\z/i             # Matches
 'ss' =~ /\A[aeioust\N{LATIN SMALL LETTER SHARP S}]\z/i    # Matches
    </pre> <p>For this to happen, the class must not be inverted (see &quot;Negation&quot;) and the character must be explicitly specified, and not be part of a multi-character range (not even as one of its endpoints). (&quot;Character Ranges&quot; will be explained shortly.) Therefore,</p>  <pre> 'ss' =~ /\A[\0-\x{ff}]\z/ui       # Doesn't match
 'ss' =~ /\A[\0-\N{LATIN SMALL LETTER SHARP S}]\z/ui   # No match
 'ss' =~ /\A[\xDF-\xDF]\z/ui   # Matches on ASCII platforms, since
                               # \xDF is LATIN SMALL LETTER SHARP S,
                               # and the range is just a single
                               # element
    </pre> <p>Note that it isn't a good idea to specify these types of ranges anyway.</p> </li> <li>Some names known to &quot;\N{...}&quot; refer to a sequence of multiple characters, instead of the usual single character. When one of these is included in the class, the entire sequence is matched. For example,  <pre>  &quot;\N{TAMIL LETTER KA}\N{TAMIL VOWEL SIGN AU}&quot;
                              =~ / ^ [\N{TAMIL SYLLABLE KAU}]  $ /x;
    </pre> <p>matches, because &quot;\N{TAMIL SYLLABLE KAU}&quot; is a named sequence consisting of the two characters matched against. Like the other instance where a bracketed class can match multiple characters, and for similar reasons, the class must not be inverted, and the named sequence may not appear in a range, even one where it is both endpoints. If these happen, it is a fatal error if the character class is within the scope of &quot;use re 'strict&quot;, or within an extended &quot;(?[...])&quot; class; otherwise only the first code point is used (with a &quot;regexp&quot;-type warning raised).</p> </li>
</ul>
<p><i>Special Characters Inside a Bracketed Character Class</i></p>
<p>Most characters that are meta characters in regular expressions (that is, characters that carry a special meaning like &quot;.&quot;, &quot;*&quot;, or &quot;(&quot;) lose their special meaning and can be used inside a character class without the need to escape them. For instance, &quot;[()]&quot; matches either an opening parenthesis, or a closing parenthesis, and the parens inside the character class don't group or capture. Be aware that, unless the pattern is evaluated in single-quotish context, variable interpolation will take place before the bracketed class is parsed:</p>

<pre> $, = &quot;\t| &quot;;
 $x =~ m'[$,]';        # single-quotish: matches '$' or ','
 $x =~ q{[$,]}'        # same
 $x =~ m/[$,]/;        # double-quotish: Because we made an
                       #   assignment to $, above, this now
                       #   matches &quot;\t&quot;, &quot;|&quot;, or &quot; &quot;
</pre>
<p>Characters that may carry a special meaning inside a character class are: &quot;\&quot;, &quot;^&quot;, &quot;-&quot;, &quot;[&quot; and &quot;]&quot;, and are discussed below. They can be escaped with a backslash, although this is sometimes not needed, in which case the backslash may be omitted.</p>
<p>The sequence &quot;\b&quot; is special inside a bracketed character class. While outside the character class, &quot;\b&quot; is an assertion indicating a point that does not have either two word characters or two non-word characters on either side, inside a bracketed character class, &quot;\b&quot; matches a backspace character.</p>
<p>The sequences &quot;\a&quot;, &quot;\c&quot;, &quot;\e&quot;, &quot;\f&quot;, &quot;\n&quot;, &quot;\N{<i>NAME</i>}&quot;, &quot;\N{U+<i>hex char</i>}&quot;, &quot;\r&quot;, &quot;\t&quot;, and &quot;\x&quot; are also special and have the same meanings as they do outside a bracketed character class.</p>
<p>Also, a backslash followed by two or three octal digits is considered an octal number.</p>
<p>A &quot;[&quot; is not special inside a character class, unless it's the start of a POSIX character class (see &quot;POSIX Character Classes&quot; below). It normally does not need escaping.</p>
<p>A &quot;]&quot; is normally either the end of a POSIX character class (see &quot;POSIX Character Classes&quot; below), or it signals the end of the bracketed character class. If you want to include a &quot;]&quot; in the set of characters, you must generally escape it.</p>
<p>However, if the &quot;]&quot; is the <i>first</i> (or the second if the first character is a caret) character of a bracketed character class, it does not denote the end of the class (as you cannot have an empty class) and is considered part of the set of characters that can be matched without escaping.</p>
<p>Examples:</p>

<pre> &quot;+&quot;   =~ /[+?*]/     #  Match, &quot;+&quot; in a character class is not special.
 &quot;\cH&quot; =~ /[\b]/      #  Match, \b inside in a character class
                      #  is equivalent to a backspace.
 &quot;]&quot;   =~ /[][]/      #  Match, as the character class contains
                      #  both [ and ].
 &quot;[]&quot;  =~ /[[]]/      #  Match, the pattern contains a character class
                      #  containing just [, and the character class is
                      #  followed by a ].
</pre>
<p><i>Bracketed Character Classes and the </i><i>&quot;/xx&quot;</i><i> pattern modifier</i></p>
<p>Normally SPACE and TAB characters have no special meaning inside a bracketed character class; they are just added to the list of characters matched by the class. But if the &quot;/xx&quot; pattern modifier is in effect, they are generally ignored and can be added to improve readability. They can't be added in the middle of a single construct:</p>

<pre> / [ \x{10 FFFF} ] /xx  # WRONG!
</pre>
<p>The SPACE in the middle of the hex constant is illegal.</p>
<p>To specify a literal SPACE character, you can escape it with a backslash, like:</p>

<pre> /[ a e i o u \  ]/xx
</pre>
<p>This matches the English vowels plus the SPACE character.</p>
<p>For clarity, you should already have been using &quot;\t&quot; to specify a literal tab, and &quot;\t&quot; is unaffected by &quot;/xx&quot;.</p>
<p><i>Character Ranges</i></p>
<p>It is not uncommon to want to match a range of characters. Luckily, instead of listing all characters in the range, one may use the hyphen (&quot;-&quot;). If inside a bracketed character class you have two characters separated by a hyphen, it's treated as if all characters between the two were in the class. For instance, &quot;[0-9]&quot; matches any ASCII digit, and &quot;[a-m]&quot; matches any lowercase letter from the first half of the ASCII alphabet.</p>
<p>Note that the two characters on either side of the hyphen are not necessarily both letters or both digits. Any character is possible, although not advisable. &quot;['-?]&quot; contains a range of characters, but most people will not know which characters that means. Furthermore, such ranges may lead to portability problems if the code has to run on a platform that uses a different character set, such as EBCDIC.</p>
<p>If a hyphen in a character class cannot syntactically be part of a range, for instance because it is the first or the last character of the character class, or if it immediately follows a range, the hyphen isn't special, and so is considered a character to be matched literally. If you want a hyphen in your set of characters to be matched and its position in the class is such that it could be considered part of a range, you must escape that hyphen with a backslash.</p>
<p>Examples:</p>

<pre> [a-z]       #  Matches a character that is a lower case ASCII letter.
 [a-fz]      #  Matches any letter between 'a' and 'f' (inclusive) or
             #  the letter 'z'.
 [-z]        #  Matches either a hyphen ('-') or the letter 'z'.
 [a-f-m]     #  Matches any letter between 'a' and 'f' (inclusive), the
             #  hyphen ('-'), or the letter 'm'.
 ['-?]       #  Matches any of the characters  '()*+,-./0123456789:;&lt;=&gt;?
             #  (But not on an EBCDIC platform).
 [\N{APOSTROPHE}-\N{QUESTION MARK}]
             #  Matches any of the characters  '()*+,-./0123456789:;&lt;=&gt;?
             #  even on an EBCDIC platform.
 [\N{U+27}-\N{U+3F}] # Same. (U+27 is &quot;'&quot;, and U+3F is &quot;?&quot;)
</pre>
<p>As the final two examples above show, you can achieve portability to non-ASCII platforms by using the &quot;\N{...}&quot; form for the range endpoints. These indicate that the specified range is to be interpreted using Unicode values, so &quot;[\N{U+27}-\N{U+3F}]&quot; means to match &quot;\N{U+27}&quot;, &quot;\N{U+28}&quot;, &quot;\N{U+29}&quot;, ..., &quot;\N{U+3D}&quot;, &quot;\N{U+3E}&quot;, and &quot;\N{U+3F}&quot;, whatever the native code point versions for those are. These are called &quot;Unicode&quot; ranges. If either end is of the &quot;\N{...}&quot; form, the range is considered Unicode. A &quot;regexp&quot; warning is raised under &quot;use re 'strict'&quot; if the other endpoint is specified non-portably:</p>

<pre> [\N{U+00}-\x09]    # Warning under re 'strict'; \x09 is non-portable
 [\N{U+00}-\t]      # No warning;
</pre>
<p>Both of the above match the characters &quot;\N{U+00}&quot; &quot;\N{U+01}&quot;, ... &quot;\N{U+08}&quot;, &quot;\N{U+09}&quot;, but the &quot;\x09&quot; looks like it could be a mistake so the warning is raised (under &quot;re 'strict'&quot;) for it.</p>
<p>Perl also guarantees that the ranges &quot;A-Z&quot;, &quot;a-z&quot;, &quot;0-9&quot;, and any subranges of these match what an English-only speaker would expect them to match on any platform. That is, &quot;[A-Z]&quot; matches the 26 ASCII uppercase letters; &quot;[a-z]&quot; matches the 26 lowercase letters; and &quot;[0-9]&quot; matches the 10 digits. Subranges, like &quot;[h-k]&quot;, match correspondingly, in this case just the four letters &quot;h&quot;, &quot;i&quot;, &quot;j&quot;, and &quot;k&quot;. This is the natural behavior on ASCII platforms where the code points (ordinal values) for &quot;h&quot; through &quot;k&quot; are consecutive integers (0x68 through 0x6B). But special handling to achieve this may be needed on platforms with a non-ASCII native character set. For example, on EBCDIC platforms, the code point for &quot;h&quot; is 0x88, &quot;i&quot; is 0x89, &quot;j&quot; is 0x91, and &quot;k&quot; is 0x92. Perl specially treats &quot;[h-k]&quot; to exclude the seven code points in the gap: 0x8A through 0x90. This special handling is only invoked when the range is a subrange of one of the ASCII uppercase, lowercase, and digit ranges, AND each end of the range is expressed either as a literal, like &quot;A&quot;, or as a named character (&quot;\N{...}&quot;, including the &quot;\N{U+...&quot; form).</p>
<p>EBCDIC Examples:</p>

<pre> [i-j]               #  Matches either &quot;i&quot; or &quot;j&quot;
 [i-\N{LATIN SMALL LETTER J}]  # Same
 [i-\N{U+6A}]        #  Same
 [\N{U+69}-\N{U+6A}] #  Same
 [\x{89}-\x{91}]     #  Matches 0x89 (&quot;i&quot;), 0x8A .. 0x90, 0x91 (&quot;j&quot;)
 [i-\x{91}]          #  Same
 [\x{89}-j]          #  Same
 [i-J]               #  Matches, 0x89 (&quot;i&quot;) .. 0xC1 (&quot;J&quot;); special
                     #  handling doesn't apply because range is mixed
                     #  case
</pre>
<p><i>Negation</i></p>
<p>It is also possible to instead list the characters you do not want to match. You can do so by using a caret (&quot;^&quot;) as the first character in the character class. For instance, &quot;[^a-z]&quot; matches any character that is not a lowercase ASCII letter, which therefore includes more than a million Unicode code points. The class is said to be &quot;negated&quot; or &quot;inverted&quot;.</p>
<p>This syntax make the caret a special character inside a bracketed character class, but only if it is the first character of the class. So if you want the caret as one of the characters to match, either escape the caret or else don't list it first.</p>
<p>In inverted bracketed character classes, Perl ignores the Unicode rules that normally say that named sequence, and certain characters should match a sequence of multiple characters use under caseless &quot;/i&quot; matching. Following those rules could lead to highly confusing situations:</p>

<pre> &quot;ss&quot; =~ /^[^\xDF]+$/ui;   # Matches!
</pre>
<p>This should match any sequences of characters that aren't &quot;\xDF&quot; nor what &quot;\xDF&quot; matches under &quot;/i&quot;. &quot;s&quot; isn't &quot;\xDF&quot;, but Unicode says that &quot;ss&quot; is what &quot;\xDF&quot; matches under &quot;/i&quot;. So which one &quot;wins&quot;? Do you fail the match because the string has &quot;ss&quot; or accept it because it has an &quot;s&quot; followed by another &quot;s&quot;? Perl has chosen the latter. (See note in &quot;Bracketed Character Classes&quot; above.)</p>
<p>Examples:</p>

<pre> &quot;e&quot;  =~  /[^aeiou]/   #  No match, the 'e' is listed.
 &quot;x&quot;  =~  /[^aeiou]/   #  Match, as 'x' isn't a lowercase vowel.
 &quot;^&quot;  =~  /[^^]/       #  No match, matches anything that isn't a caret.
 &quot;^&quot;  =~  /[x^]/       #  Match, caret is not special here.
</pre>
<p><i>Backslash Sequences</i></p>
<p>You can put any backslash sequence character class (with the exception of &quot;\N&quot; and &quot;\R&quot;) inside a bracketed character class, and it will act just as if you had put all characters matched by the backslash sequence inside the character class. For instance, &quot;[a-f\d]&quot; matches any decimal digit, or any of the lowercase letters between 'a' and 'f' inclusive.</p>
<p>&quot;\N&quot; within a bracketed character class must be of the forms &quot;\N{<i>name</i>}&quot; or &quot;\N{U+<i>hex char</i>}&quot;, and NOT be the form that matches non-newlines, for the same reason that a dot &quot;.&quot; inside a bracketed character class loses its special meaning: it matches nearly anything, which generally isn't what you want to happen.</p>
<p>Examples:</p>

<pre> /[\p{Thai}\d]/     # Matches a character that is either a Thai
                    # character, or a digit.
 /[^\p{Arabic}()]/  # Matches a character that is neither an Arabic
                    # character, nor a parenthesis.
</pre>
<p>Backslash sequence character classes cannot form one of the endpoints of a range. Thus, you can't say:</p>

<pre> /[\p{Thai}-\d]/     # Wrong!
</pre>
<p><i>POSIX Character Classes</i></p>
<p>POSIX character classes have the form &quot;[:class:]&quot;, where <i>class</i> is the name, and the &quot;[:&quot; and &quot;:]&quot; delimiters. POSIX character classes only appear <i>inside</i> bracketed character classes, and are a convenient and descriptive way of listing a group of characters.</p>
<p>Be careful about the syntax,</p>

<pre> # Correct:
 $string =~ /[[:alpha:]]/
 # Incorrect (will warn):
 $string =~ /[:alpha:]/
</pre>
<p>The latter pattern would be a character class consisting of a colon, and the letters &quot;a&quot;, &quot;l&quot;, &quot;p&quot; and &quot;h&quot;.</p>
<p>POSIX character classes can be part of a larger bracketed character class. For example,</p>

<pre> [01[:alpha:]%]
</pre>
<p>is valid and matches '0', '1', any alphabetic character, and the percent sign.</p>
<p>Perl recognizes the following POSIX character classes:</p>

<pre> alpha  Any alphabetical character (e.g., [A-Za-z]).
 alnum  Any alphanumeric character (e.g., [A-Za-z0-9]).
 ascii  Any character in the ASCII character set.
 blank  Any horizontal whitespace character (e.g. space or horizontal
        tab (&quot;\t&quot;)).
 cntrl  Any control character.  See Note [2] below.
 digit  Any decimal digit (e.g., [0-9]), equivalent to &quot;\d&quot;.
 graph  Any printable character, excluding a space.  See Note [3] below.
 lower  Any lowercase character (e.g., [a-z]).
 print  Any printable character, including a space.  See Note [4] below.
 punct  Any graphical character excluding &quot;word&quot; characters.  Note [5].
 space  Any whitespace character. &quot;\s&quot; including the vertical tab
        (&quot;\cK&quot;).
 upper  Any uppercase character (e.g., [A-Z]).
 word   A Perl extension (e.g., [A-Za-z0-9_]), equivalent to &quot;\w&quot;.
 xdigit Any hexadecimal digit (e.g., [0-9a-fA-F]).  Note [7].
</pre>
<p>Like the Unicode properties, most of the POSIX properties match the same regardless of whether case-insensitive (&quot;/i&quot;) matching is in effect or not. The two exceptions are &quot;[:upper:]&quot; and &quot;[:lower:]&quot;. Under &quot;/i&quot;, they each match the union of &quot;[:upper:]&quot; and &quot;[:lower:]&quot;.</p>
<p>Most POSIX character classes have two Unicode-style &quot;\p&quot; property counterparts. (They are not official Unicode properties, but Perl extensions derived from official Unicode properties.) The table below shows the relation between POSIX character classes and these counterparts.</p>
<p>One counterpart, in the column labelled &quot;ASCII-range Unicode&quot; in the table, matches only characters in the ASCII character set.</p>
<p>The other counterpart, in the column labelled &quot;Full-range Unicode&quot;, matches any appropriate characters in the full Unicode character set. For example, &quot;\p{Alpha}&quot; matches not just the ASCII alphabetic characters, but any character in the entire Unicode character set considered alphabetic. An entry in the column labelled &quot;backslash sequence&quot; is a (short) equivalent.</p>

<pre> [[:...:]]      ASCII-range          Full-range  backslash  Note
                 Unicode              Unicode     sequence
 -----------------------------------------------------
   alpha      \p{PosixAlpha}       \p{XPosixAlpha}
   alnum      \p{PosixAlnum}       \p{XPosixAlnum}
   ascii      \p{ASCII}
   blank      \p{PosixBlank}       \p{XPosixBlank}  \h      [1]
                                   or \p{HorizSpace}        [1]
   cntrl      \p{PosixCntrl}       \p{XPosixCntrl}          [2]
   digit      \p{PosixDigit}       \p{XPosixDigit}  \d
   graph      \p{PosixGraph}       \p{XPosixGraph}          [3]
   lower      \p{PosixLower}       \p{XPosixLower}
   print      \p{PosixPrint}       \p{XPosixPrint}          [4]
   punct      \p{PosixPunct}       \p{XPosixPunct}          [5]
              \p{PerlSpace}        \p{XPerlSpace}   \s      [6]
   space      \p{PosixSpace}       \p{XPosixSpace}          [6]
   upper      \p{PosixUpper}       \p{XPosixUpper}
   word       \p{PosixWord}        \p{XPosixWord}   \w
   xdigit     \p{PosixXDigit}      \p{XPosixXDigit}         [7]
</pre>
<dl> 
<dt>[1]</dt> 
<dd>&quot;\p{Blank}&quot; and &quot;\p{HorizSpace}&quot; are synonyms.</dd> 
<dt>[2]</dt> 
<dd>Control characters don't produce output as such, but instead usually control the terminal somehow: for example, newline and backspace are control characters. On ASCII platforms, in the ASCII range, characters whose code points are between 0 and 31 inclusive, plus 127 (&quot;DEL&quot;) are control characters; on EBCDIC platforms, their counterparts are control characters.</dd> 
<dt>[3]</dt> 
<dd>Any character that is <i>graphical</i>, that is, visible. This class consists of all alphanumeric characters and all punctuation characters.</dd> 
<dt>[4]</dt> 
<dd>All printable characters, which is the set of all graphical characters plus those whitespace characters which are not also controls.</dd> 
<dt>[5]</dt> 
<dd>&quot;\p{PosixPunct}&quot; and &quot;[[:punct:]]&quot; in the ASCII range match all non-controls, non-alphanumeric, non-space characters: &quot;[-!&quot;#$%&amp;'()*+,./:;&lt;=&gt;?@[\\\]^_`{|}~]&quot; (although if a locale is in effect, it could alter the behavior of &quot;[[:punct:]]&quot;). <p>The similarly named property, &quot;\p{Punct}&quot;, matches a somewhat different set in the ASCII range, namely &quot;[-!&quot;#%&amp;'()*,./:;?@[\\\]_{}]&quot;. That is, it is missing the nine characters &quot;[$+&lt;=&gt;^`|~]&quot;. This is because Unicode splits what POSIX considers to be punctuation into two categories, Punctuation and Symbols.</p> <p>&quot;\p{XPosixPunct}&quot; and (under Unicode rules) &quot;[[:punct:]]&quot;, match what &quot;\p{PosixPunct}&quot; matches in the ASCII range, plus what &quot;\p{Punct}&quot; matches. This is different than strictly matching according to &quot;\p{Punct}&quot;. Another way to say it is that if Unicode rules are in effect, &quot;[[:punct:]]&quot; matches all characters that Unicode considers punctuation, plus all ASCII-range characters that Unicode considers symbols.</p> </dd> 
<dt>[6]</dt> 
<dd>&quot;\p{XPerlSpace}&quot; and &quot;\p{Space}&quot; match identically starting with Perl v5.18. In earlier versions, these differ only in that in non-locale matching, &quot;\p{XPerlSpace}&quot; did not match the vertical tab, &quot;\cK&quot;. Same for the two ASCII-only range forms.</dd> 
<dt>[7]</dt> 
<dd>Unlike &quot;[[:digit:]]&quot; which matches digits in many writing systems, such as Thai and Devanagari, there are currently only two sets of hexadecimal digits, and it is unlikely that more will be added. This is because you not only need the ten digits, but also the six &quot;[A-F]&quot; (and &quot;[a-f]&quot;) to correspond. That means only the Latin script is suitable for these, and Unicode has only two sets of these, the familiar ASCII set, and the fullwidth forms starting at U+FF10 (FULLWIDTH DIGIT ZERO).</dd>
</dl>
<p>There are various other synonyms that can be used besides the names listed in the table. For example, &quot;\p{XPosixAlpha}&quot; can be written as &quot;\p{Alpha}&quot;. All are listed in &quot;Properties accessible through \p{} and \P{}&quot; in perluniprops.</p>
<p>Both the &quot;\p&quot; counterparts always assume Unicode rules are in effect. On ASCII platforms, this means they assume that the code points from 128 to 255 are Latin-1, and that means that using them under locale rules is unwise unless the locale is guaranteed to be Latin-1 or UTF-8. In contrast, the POSIX character classes are useful under locale rules. They are affected by the actual rules in effect, as follows:</p>
<dl> 
<dt>If the &quot;/a&quot; modifier, is in effect ...</dt> 
<dd>Each of the POSIX classes matches exactly the same as their ASCII-range counterparts.</dd> 
<dt>otherwise ...</dt> 

</dl> <dl> 
<dt>For code points above 255 ...</dt> 
<dd>The POSIX class matches the same as its Full-range counterpart.</dd> 
<dt>For code points below 256 ...</dt> 

</dl> <dl> 
<dt>if locale rules are in effect ...</dt> 
<dd>The POSIX class matches according to the locale, except:</dd>
</dl> <dl> 
<dt>&quot;word&quot;</dt> 
<dd>also includes the platform's native underscore character, no matter what the locale is.</dd> 
<dt>&quot;ascii&quot;</dt> 
<dd>on platforms that don't have the POSIX &quot;ascii&quot; extension, this matches just the platform's native ASCII-range characters.</dd> 
<dt>&quot;blank&quot;</dt> 
<dd>on platforms that don't have the POSIX &quot;blank&quot; extension, this matches just the platform's native tab and space characters.</dd>
</dl> 
<dl> 
<dt>if, instead, Unicode rules are in effect ...</dt> 
<dd>The POSIX class matches the same as the Full-range counterpart.</dd> 
<dt>otherwise ...</dt> 
<dd>The POSIX class matches the same as the ASCII range counterpart.</dd>
</dl>  
<p>Which rules apply are determined as described in &quot;Which character set modifier is in effect?&quot; in perlre.</p>
<p>Negation of POSIX character classes</p>
<p>A Perl extension to the POSIX character class is the ability to negate it. This is done by prefixing the class name with a caret (&quot;^&quot;). Some examples:</p>

<pre>     POSIX         ASCII-range     Full-range  backslash
                    Unicode         Unicode    sequence
 -----------------------------------------------------
 [[:^digit:]]   \P{PosixDigit}  \P{XPosixDigit}   \D
 [[:^space:]]   \P{PosixSpace}  \P{XPosixSpace}
                \P{PerlSpace}   \P{XPerlSpace}    \S
 [[:^word:]]    \P{PerlWord}    \P{XPosixWord}    \W
</pre>
<p>The backslash sequence can mean either ASCII- or Full-range Unicode, depending on various factors as described in &quot;Which character set modifier is in effect?&quot; in perlre.</p>
<p>[= =] and [. .]</p>
<p>Perl recognizes the POSIX character classes &quot;[=class=]&quot; and &quot;[.class.]&quot;, but does not (yet?) support them. Any attempt to use either construct raises an exception.</p>
<p>Examples</p>

<pre> /[[:digit:]]/            # Matches a character that is a digit.
 /[01[:lower:]]/          # Matches a character that is either a
                          # lowercase letter, or '0' or '1'.
 /[[:digit:][:^xdigit:]]/ # Matches a character that can be anything
                          # except the letters 'a' to 'f' and 'A' to
                          # 'F'.  This is because the main character
                          # class is composed of two POSIX character
                          # classes that are ORed together, one that
                          # matches any digit, and the other that
                          # matches anything that isn't a hex digit.
                          # The OR adds the digits, leaving only the
                          # letters 'a' to 'f' and 'A' to 'F' excluded.
</pre>
<p><i>Extended Bracketed Character Classes</i></p>
<p>(Also called &quot;regex_sets&quot;.)</p>
<p>This is a fancy bracketed character class that can be used for more readable and less error-prone classes, and to perform set operations, such as intersection. An example is</p>

<pre> /(?[ \p{Thai} &amp; \p{Digit} ])/
</pre>
<p>This will match all the digit characters that are in the Thai script.</p>
<p>This feature became available in Perl 5.18, as experimental; accepted in 5.36.</p>
<p>The rules used by &quot;use re 'strict'&quot; apply to this construct.</p>
<p>We can extend the example above:</p>

<pre> /(?[ ( \p{Thai} + \p{Lao} ) &amp; \p{Digit} ])/
</pre>
<p>This matches digits that are in either the Thai or Laotian scripts.</p>
<p>Notice the white space in these examples. This construct always has the &quot;/xx&quot; modifier turned on within it.</p>
<p>The available binary operators are:</p>

<pre> &amp;    intersection
 +    union
 |    another name for '+', hence means union
 -    subtraction (the result matches the set consisting of those
      code points matched by the first operand, excluding any that
      are also matched by the second operand)
 ^    symmetric difference (the union minus the intersection).  This
      is like an exclusive or, in that the result is the set of code
      points that are matched by either, but not both, of the
      operands.
</pre>
<p>There is one unary operator:</p>

<pre> !    complement
</pre>
<p>All the binary operators left associate; &quot;&amp;&quot; is higher precedence than the others, which all have equal precedence. The unary operator right associates, and has highest precedence. Thus this follows the normal Perl precedence rules for logical operators. Use parentheses to override the default precedence and associativity.</p>
<p>The main restriction is that everything is a metacharacter. Thus, you cannot refer to single characters by doing something like this:</p>

<pre> /(?[ a + b ])/ # Syntax error!
</pre>
<p>The easiest way to specify an individual typable character is to enclose it in brackets:</p>

<pre> /(?[ [a] + [b] ])/
</pre>
<p>(This is the same thing as &quot;[ab]&quot;.) You could also have said the equivalent:</p>

<pre> /(?[[ a b ]])/
</pre>
<p>(You can, of course, specify single characters by using, &quot;\x{...}&quot;, &quot;\N{...}&quot;, etc.)</p>
<p>This last example shows the use of this construct to specify an ordinary bracketed character class without additional set operations. Note the white space within it. This is allowed because &quot;/xx&quot; is automatically turned on within this construct.</p>
<p>All the other escapes accepted by normal bracketed character classes are accepted here as well.</p>
<p>Because this construct compiles under &quot;use re 'strict'&quot;, unrecognized escapes that generate warnings in normal classes are fatal errors here, as well as all other warnings from these class elements, as well as some practices that don't currently warn outside &quot;re 'strict'&quot;. For example you cannot say</p>

<pre> /(?[ [ \xF ] ])/     # Syntax error!
</pre>
<p>You have to have two hex digits after a braceless &quot;\x&quot; (use a leading zero to make two). These restrictions are to lower the incidence of typos causing the class to not match what you thought it would.</p>
<p>If a regular bracketed character class contains a &quot;\p{}&quot; or &quot;\P{}&quot; and is matched against a non-Unicode code point, a warning may be raised, as the result is not Unicode-defined. No such warning will come when using this extended form.</p>
<p>The final difference between regular bracketed character classes and these is that it is not possible to get these to match a multi-character fold. Thus,</p>

<pre> /(?[ [\xDF] ])/iu
</pre>
<p>does not match the string &quot;ss&quot;.</p>
<p>You don't have to enclose POSIX class names inside double brackets, hence both of the following work:</p>

<pre> /(?[ [:word:] - [:lower:] ])/
 /(?[ [[:word:]] - [[:lower:]] ])/
</pre>
<p>Any contained POSIX character classes, including things like &quot;\w&quot; and &quot;\D&quot;, respect the &quot;/a&quot; (and &quot;/aa&quot;) modifiers.</p>
<p>Note that &quot;(?[ ])&quot; is a regex-compile-time construct. Any attempt to use something which isn't knowable at the time the containing regular expression is compiled is a fatal error. In practice, this means just three limitations:</p>
<dl> 
<dt>1.</dt> 
<dd>When compiled within the scope of &quot;use locale&quot; (or the &quot;/l&quot; regex modifier), this construct assumes that the execution-time locale will be a UTF-8 one, and the generated pattern always uses Unicode rules. What gets matched or not thus isn't dependent on the actual runtime locale, so tainting is not enabled. But a &quot;locale&quot; category warning is raised if the runtime locale turns out to not be UTF-8.</dd> 
<dt>2.</dt> 
<dd>Any user-defined property used must be already defined by the time the regular expression is compiled (but note that this construct can be used instead of such properties).</dd> 
<dt>3.</dt> 
<dd>A regular expression that otherwise would compile using &quot;/d&quot; rules and which uses this construct will instead use &quot;/u&quot;. Thus this construct tells Perl that you don't want &quot;/d&quot; rules for the entire regular expression containing it.</dd>
</dl>
<p>Note that skipping white space applies only to the interior of this construct. There must not be any space between any of the characters that form the initial &quot;(?[&quot;, nor may there be space between the closing &quot;])&quot; characters.</p>
<p>Just as in all regular expressions, the pattern can be built up by including variables that are interpolated at regex compilation time. But currently each such sub-component should be an already-compiled extended bracketed character class.</p>

<pre> my $thai_or_lao = qr/(?[ \p{Thai} + \p{Lao} ])/;
 ...
 qr/(?[ \p{Digit} &amp; $thai_or_lao ])/;
</pre>
<p>If you interpolate something else, the pattern may still compile (or it may die), but if it compiles, it very well may not behave as you would expect:</p>

<pre> my $thai_or_lao = '\p{Thai} + \p{Lao}';
 qr/(?[ \p{Digit} &amp; $thai_or_lao ])/;
</pre>
<p>compiles to</p>

<pre> qr/(?[ \p{Digit} &amp; \p{Thai} + \p{Lao} ])/;
</pre>
<p>This does not have the effect that someone reading the source code would likely expect, as the intersection applies just to &quot;\p{Thai}&quot;, excluding the Laotian.</p>
<p>Due to the way that Perl parses things, your parentheses and brackets may need to be balanced, even including comments. If you run into any examples, please submit them to &lt;https://github.com/Perl/perl5/issues&gt;, so that we can have a concrete example for this man page.</p>
