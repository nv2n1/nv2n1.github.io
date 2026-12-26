---

title: "perlre(1)"
name: "perlre"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlre/"
description: "perlre – Perl regular expressions"
---

<p>perlre – Perl regular expressions</p> <h2>DESCRIPTION</h2>
<p>This page describes the syntax of regular expressions in Perl.</p>
<p>If you haven't used regular expressions before, a tutorial introduction is available in perlretut. If you know just a little about them, a quick-start introduction is available in perlrequick.</p>
<p>Except for &quot;The Basics&quot; section, this page assumes you are familiar with regular expression basics, like what is a &quot;pattern&quot;, what does it look like, and how it is basically used. For a reference on how they are used, plus various examples of the same, see discussions of &quot;m//&quot;, &quot;s///&quot;, &quot;qr//&quot; and &quot;??&quot; in &quot;Regexp Quote-Like Operators&quot; in perlop.</p>
<p>New in v5.22, &quot;use re 'strict'&quot; applies stricter rules than otherwise when compiling regular expression patterns. It can find things that, while legal, may not be what you intended.</p> <h3>The Basics</h3>
<p>Regular expressions are strings with the very particular syntax and meaning described in this document and auxiliary documents referred to by this one. The strings are called &quot;patterns&quot;. Patterns are used to determine if some other string, called the &quot;target&quot;, has (or doesn't have) the characteristics specified by the pattern. We call this &quot;matching&quot; the target string against the pattern. Usually the match is done by having the target be the first operand, and the pattern be the second operand, of one of the two binary operators &quot;=~&quot; and &quot;!~&quot;, listed in &quot;Binding Operators&quot; in perlop; and the pattern will have been converted from an ordinary string by one of the operators in &quot;Regexp Quote-Like Operators&quot; in perlop, like so:</p>

<pre> $foo =~ m/abc/
</pre>
<p>This evaluates to true if and only if the string in the variable $foo contains somewhere in it, the sequence of characters &quot;a&quot;, &quot;b&quot;, then &quot;c&quot;. (The &quot;=~ m&quot;, or match operator, is described in &quot;m/PATTERN/msixpodualngc&quot; in perlop.)</p>
<p>Patterns that aren't already stored in some variable must be delimited, at both ends, by delimiter characters. These are often, as in the example above, forward slashes, and the typical way a pattern is written in documentation is with those slashes. In most cases, the delimiter is the same character, fore and aft, but there are a few cases where a character looks like it has a mirror-image mate, where the opening version is the beginning delimiter, and the closing one is the ending delimiter, like</p>

<pre> $foo =~ m&lt;abc&gt;
</pre>
<p>Most times, the pattern is evaluated in double-quotish context, but it is possible to choose delimiters to force single-quotish, like</p>

<pre> $foo =~ m'abc'
</pre>
<p>If the pattern contains its delimiter within it, that delimiter must be escaped. Prefixing it with a backslash (<i>e.g.</i>, &quot;/foo\/bar/&quot;) serves this purpose.</p>
<p>Any single character in a pattern matches that same character in the target string, unless the character is a <i>metacharacter</i> with a special meaning described in this document. A sequence of non-metacharacters matches the same sequence in the target string, as we saw above with &quot;m/abc/&quot;.</p>
<p>Only a few characters (all of them being ASCII punctuation characters) are metacharacters. The most commonly used one is a dot &quot;.&quot;, which normally matches almost any character (including a dot itself).</p>
<p>You can cause characters that normally function as metacharacters to be interpreted literally by prefixing them with a &quot;\&quot;, just like the pattern's delimiter must be escaped if it also occurs within the pattern. Thus, &quot;\.&quot; matches just a literal dot, &quot;.&quot; instead of its normal meaning. This means that the backslash is also a metacharacter, so &quot;\\&quot; matches a single &quot;\&quot;. And a sequence that contains an escaped metacharacter matches the same sequence (but without the escape) in the target string. So, the pattern &quot;/blur\\fl/&quot; would match any target string that contains the sequence &quot;blur\fl&quot;.</p>
<p>The metacharacter &quot;|&quot; is used to match one thing or another. Thus</p>

<pre> $foo =~ m/this|that/
</pre>
<p>is TRUE if and only if $foo contains either the sequence &quot;this&quot; or the sequence &quot;that&quot;. Like all metacharacters, prefixing the &quot;|&quot; with a backslash makes it match the plain punctuation character; in its case, the VERTICAL LINE.</p>

<pre> $foo =~ m/this\|that/
</pre>
<p>is TRUE if and only if $foo contains the sequence &quot;this|that&quot;.</p>
<p>You aren't limited to just a single &quot;|&quot;.</p>

<pre> $foo =~ m/fee|fie|foe|fum/
</pre>
<p>is TRUE if and only if $foo contains any of those 4 sequences from the children's story &quot;Jack and the Beanstalk&quot;.</p>
<p>As you can see, the &quot;|&quot; binds less tightly than a sequence of ordinary characters. We can override this by using the grouping metacharacters, the parentheses &quot;(&quot; and &quot;)&quot;.</p>

<pre> $foo =~ m/th(is|at) thing/
</pre>
<p>is TRUE if and only if $foo contains either the sequence &quot;this thing&quot; or the sequence &quot;that thing&quot;. The portions of the string that match the portions of the pattern enclosed in parentheses are normally made available separately for use later in the pattern, substitution, or program. This is called &quot;capturing&quot;, and it can get complicated. See &quot;Capture groups&quot;.</p>
<p>The first alternative includes everything from the last pattern delimiter (&quot;(&quot;, &quot;(?:&quot; (described later), <i>etc</i>. or the beginning of the pattern) up to the first &quot;|&quot;, and the last alternative contains everything from the last &quot;|&quot; to the next closing pattern delimiter. That's why it's common practice to include alternatives in parentheses: to minimize confusion about where they start and end.</p>
<p>Alternatives are tried from left to right, so the first alternative found for which the entire expression matches, is the one that is chosen. This means that alternatives are not necessarily greedy. For example: when matching &quot;foo|foot&quot; against &quot;barefoot&quot;, only the &quot;foo&quot; part will match, as that is the first alternative tried, and it successfully matches the target string. (This might not seem important, but it is important when you are capturing matched text using parentheses.)</p>
<p>Besides taking away the special meaning of a metacharacter, a prefixed backslash changes some letter and digit characters away from matching just themselves to instead have special meaning. These are called &quot;escape sequences&quot;, and all such are described in perlrebackslash. A backslash sequence (of a letter or digit) that doesn't currently have special meaning to Perl will raise a warning if warnings are enabled, as those are reserved for potential future use.</p>
<p>One such sequence is &quot;\b&quot;, which matches a boundary of some sort. &quot;\b{wb}&quot; and a few others give specialized types of boundaries. (They are all described in detail starting at &quot;\b{}, \b, \B{}, \B&quot; in perlrebackslash.) Note that these don't match characters, but the zero-width spaces between characters. They are an example of a zero-width assertion. Consider again,</p>

<pre> $foo =~ m/fee|fie|foe|fum/
</pre>
<p>It evaluates to TRUE if, besides those 4 words, any of the sequences &quot;feed&quot;, &quot;field&quot;, &quot;Defoe&quot;, &quot;fume&quot;, and many others are in $foo. By judicious use of &quot;\b&quot; (or better (because it is designed to handle natural language) &quot;\b{wb}&quot;), we can make sure that only the Giant's words are matched:</p>

<pre> $foo =~ m/\b(fee|fie|foe|fum)\b/
 $foo =~ m/\b{wb}(fee|fie|foe|fum)\b{wb}/
</pre>
<p>The final example shows that the characters &quot;{&quot; and &quot;}&quot; are metacharacters.</p>
<p>Another use for escape sequences is to specify characters that cannot (or which you prefer not to) be written literally. These are described in detail in &quot;Character Escapes&quot; in perlrebackslash, but the next three paragraphs briefly describe some of them.</p>
<p>Various control characters can be written in C language style: &quot;\n&quot; matches a newline, &quot;\t&quot; a tab, &quot;\r&quot; a carriage return, &quot;\f&quot; a form feed, <i>etc</i>.</p>
<p>More generally, &quot;\<i>nnn</i>&quot;, where <i>nnn</i> is a string of three octal digits, matches the character whose native code point is <i>nnn</i>. You can easily run into trouble if you don't have exactly three digits. So always use three, or since Perl 5.14, you can use &quot;\o{...}&quot; to specify any number of octal digits.</p>
<p>Similarly, &quot;\x<i>nn</i>&quot;, where <i>nn</i> are hexadecimal digits, matches the character whose native ordinal is <i>nn</i>. Again, not using exactly two digits is a recipe for disaster, but you can use &quot;\x{...}&quot; to specify any number of hex digits.</p>
<p>Besides being a metacharacter, the &quot;.&quot; is an example of a &quot;character class&quot;, something that can match any single character of a given set of them. In its case, the set is just about all possible characters. Perl predefines several character classes besides the &quot;.&quot;; there is a separate reference page about just these, perlrecharclass.</p>
<p>You can define your own custom character classes, by putting into your pattern in the appropriate place(s), a list of all the characters you want in the set. You do this by enclosing the list within &quot;[]&quot; bracket characters. These are called &quot;bracketed character classes&quot; when we are being precise, but often the word &quot;bracketed&quot; is dropped. (Dropping it usually doesn't cause confusion.) This means that the &quot;[&quot; character is another metacharacter. It doesn't match anything just by itself; it is used only to tell Perl that what follows it is a bracketed character class. If you want to match a literal left square bracket, you must escape it, like &quot;\[&quot;. The matching &quot;]&quot; is also a metacharacter; again it doesn't match anything by itself, but just marks the end of your custom class to Perl. It is an example of a &quot;sometimes metacharacter&quot;. It isn't a metacharacter if there is no corresponding &quot;[&quot;, and matches its literal self:</p>

<pre> print &quot;]&quot; =~ /]/;  # prints 1
</pre>
<p>The list of characters within the character class gives the set of characters matched by the class. &quot;[abc]&quot; matches a single &quot;a&quot; or &quot;b&quot; or &quot;c&quot;. But if the first character after the &quot;[&quot; is &quot;^&quot;, the class instead matches any character not in the list. Within a list, the &quot;-&quot; character specifies a range of characters, so that &quot;a-z&quot; represents all characters between &quot;a&quot; and &quot;z&quot;, inclusive. If you want either &quot;-&quot; or &quot;]&quot; itself to be a member of a class, put it at the start of the list (possibly after a &quot;^&quot;), or escape it with a backslash. &quot;-&quot; is also taken literally when it is at the end of the list, just before the closing &quot;]&quot;. (The following all specify the same class of three characters: &quot;[-az]&quot;, &quot;[az-]&quot;, and &quot;[a\-z]&quot;. All are different from &quot;[a-z]&quot;, which specifies a class containing twenty-six characters, even on EBCDIC-based character sets.)</p>
<p>There is lots more to bracketed character classes; full details are in &quot;Bracketed Character Classes&quot; in perlrecharclass.</p>
<p><i>Metacharacters</i></p>
<p>&quot;The Basics&quot; introduced some of the metacharacters. This section gives them all. Most of them have the same meaning as in the <i>egrep</i> command.</p>
<p>Only the &quot;\&quot; is always a metacharacter. The others are metacharacters just sometimes. The following tables lists all of them, summarizes their use, and gives the contexts where they are metacharacters. Outside those contexts or if prefixed by a &quot;\&quot;, they match their corresponding punctuation character. In some cases, their meaning varies depending on various pattern modifiers that alter the default behaviors. See &quot;Modifiers&quot;.</p>

<pre>            PURPOSE                                  WHERE
 \   Escape the next character                    Always, except when
                                                  escaped by another \
 ^   Match the beginning of the string            Not in []
       (or line, if /m is used)
 ^   Complement the [] class                      At the beginning of []
 .   Match any single character except newline    Not in []
       (under /s, includes newline)
 $   Match the end of the string                  Not in [], but can
       (or before newline at the end of the       mean interpolate a
       string; or before any newline if /m is     scalar
       used)
 |   Alternation                                  Not in []
 ()  Grouping                                     Not in []
 [   Start Bracketed Character class              Not in []
 ]   End Bracketed Character class                Only in [], and
                                                    not first
 *   Matches the preceding element 0 or more      Not in []
       times
 +   Matches the preceding element 1 or more      Not in []
       times
 ?   Matches the preceding element 0 or 1         Not in []
       times
 {   Starts a sequence that gives number(s)       Not in []
       of times the preceding element can be
       matched
 {   when following certain escape sequences
       starts a modifier to the meaning of the
       sequence
 }   End sequence started by {
 -   Indicates a range                            Only in [] interior
 #   Beginning of comment, extends to line end    Only with /x modifier
</pre>
<p>Notice that most of the metacharacters lose their special meaning when they occur in a bracketed character class, except &quot;^&quot; has a different meaning when it is at the beginning of such a class. And &quot;-&quot; and &quot;]&quot; are metacharacters only at restricted positions within bracketed character classes; while &quot;}&quot; is a metacharacter only when closing a special construct started by &quot;{&quot;.</p>
<p>In double-quotish context, as is usually the case, you need to be careful about &quot;$&quot; and the non-metacharacter &quot;@&quot;. Those could interpolate variables, which may or may not be what you intended.</p>
<p>These rules were designed for compactness of expression, rather than legibility and maintainability. The &quot;/x and /xx&quot; pattern modifiers allow you to insert white space to improve readability. And use of &quot;re 'strict'&quot; adds extra checking to catch some typos that might silently compile into something unintended.</p>
<p>By default, the &quot;^&quot; character is guaranteed to match only the beginning of the string, the &quot;$&quot; character only the end (or before the newline at the end), and Perl does certain optimizations with the assumption that the string contains only one line. Embedded newlines will not be matched by &quot;^&quot; or &quot;$&quot;. You may, however, wish to treat a string as a multi-line buffer, such that the &quot;^&quot; will match after any newline within the string (except if the newline is the last character in the string), and &quot;$&quot; will match before any newline. At the cost of a little more overhead, you can do this by using the &quot;/m&quot; modifier on the pattern match operator. (Older programs did this by setting $*, but this option was removed in perl 5.10.)</p>
<p>To simplify multi-line substitutions, the &quot;.&quot; character never matches a newline unless you use the &quot;/s&quot; modifier, which in effect tells Perl to pretend the string is a single line--even if it isn't.</p> <h3>Modifiers</h3>
<p><i>Overview</i></p>
<p>The default behavior for matching can be changed, using various modifiers. Modifiers that relate to the interpretation of the pattern are listed just below. Modifiers that alter the way a pattern is used by Perl are detailed in &quot;Regexp Quote-Like Operators&quot; in perlop and &quot;Gory details of parsing quoted constructs&quot; in perlop. Modifiers can be added dynamically; see &quot;Extended Patterns&quot; below.</p>
<dl> 
<dt><b>&quot;m&quot;</b><b></b></dt> 
<dd>Treat the string being matched against as multiple lines. That is, change &quot;^&quot; and &quot;$&quot; from matching the start of the string's first line and the end of its last line to matching the start and end of each line within the string.</dd> 
<dt><b>&quot;s&quot;</b><b></b></dt> 
<dd>Treat the string as single line. That is, change &quot;.&quot; to match any character whatsoever, even a newline, which normally it would not match. <p>Used together, as &quot;/ms&quot;, they let the &quot;.&quot; match any character whatsoever, while still allowing &quot;^&quot; and &quot;$&quot; to match, respectively, just after and just before newlines within the string.</p> </dd> 
<dt><b>&quot;i&quot;</b><b></b></dt> 
<dd>Do case-insensitive pattern matching. For example, &quot;A&quot; will match &quot;a&quot; under &quot;/i&quot;. <p>If locale matching rules are in effect, the case map is taken from the current locale for code points less than 255, and from Unicode rules for larger code points. However, matches that would cross the Unicode rules/non-Unicode rules boundary (ords 255/256) will not succeed, unless the locale is a UTF-8 one. See perllocale.</p> <p>There are a number of Unicode characters that match a sequence of multiple characters under &quot;/i&quot;. For example, &quot;LATIN SMALL LIGATURE FI&quot; should match the sequence &quot;fi&quot;. Perl is not currently able to do this when the multiple characters are in the pattern and are split between groupings, or when one or more are quantified. Thus</p>  <pre> &quot;\N{LATIN SMALL LIGATURE FI}&quot; =~ /fi/i;          # Matches
 &quot;\N{LATIN SMALL LIGATURE FI}&quot; =~ /[fi][fi]/i;    # Doesn't match!
 &quot;\N{LATIN SMALL LIGATURE FI}&quot; =~ /fi*/i;         # Doesn't match!
 # The below doesn't match, and it isn't clear what $1 and $2 would
 # be even if it did!!
 &quot;\N{LATIN SMALL LIGATURE FI}&quot; =~ /(f)(i)/i;      # Doesn't match!
    </pre> <p>Perl doesn't match multiple characters in a bracketed character class unless the character that maps to them is explicitly mentioned, and it doesn't match them at all if the character class is inverted, which otherwise could be highly confusing. See &quot;Bracketed Character Classes&quot; in perlrecharclass, and &quot;Negation&quot; in perlrecharclass.</p> </dd> 
<dt><b>&quot;x&quot;</b><b></b> and <b></b><b>&quot;xx&quot;</b><b></b></dt> 
<dd>Extend your pattern's legibility by permitting whitespace and comments. Details in &quot;/x and /xx&quot;</dd> 
<dt><b>&quot;p&quot;</b><b></b></dt> 
<dd>Preserve the string matched such that &quot;${^PREMATCH}&quot;, &quot;${^MATCH}&quot;, and &quot;${^POSTMATCH}&quot; are available for use after matching. <p>In Perl 5.20 and higher this is ignored. Due to a new copy-on-write mechanism, &quot;${^PREMATCH}&quot;, &quot;${^MATCH}&quot;, and &quot;${^POSTMATCH}&quot; will be available after the match regardless of the modifier.</p> </dd> 
<dt><b>&quot;a&quot;</b><b></b>, <b></b><b>&quot;d&quot;</b><b></b>, <b></b><b>&quot;l&quot;</b><b></b>, and <b></b><b>&quot;u&quot;</b><b></b></dt> 
<dd>These modifiers, all new in 5.14, affect which character-set rules (Unicode, <i>etc</i>.) are used, as described below in &quot;Character set modifiers&quot;.</dd> 
<dt><b>&quot;n&quot;</b><b></b></dt> 
<dd>Prevent the grouping metacharacters &quot;()&quot; from capturing. This modifier, new in 5.22, will stop $1, $2, <i>etc</i>... from being filled in.  <pre>  &quot;hello&quot; =~ /(hi|hello)/;   # $1 is &quot;hello&quot;
  &quot;hello&quot; =~ /(hi|hello)/n;  # $1 is undef
    </pre> <p>This is equivalent to putting &quot;?:&quot; at the beginning of every capturing group:</p>  <pre>  &quot;hello&quot; =~ /(?:hi|hello)/; # $1 is undef
    </pre> <p>&quot;/n&quot; can be negated on a per-group basis. Alternatively, named captures may still be used.</p>  <pre>  &quot;hello&quot; =~ /(?-n:(hi|hello))/n;   # $1 is &quot;hello&quot;
  &quot;hello&quot; =~ /(?&lt;greet&gt;hi|hello)/n; # $1 is &quot;hello&quot;, $+{greet} is
                                    # &quot;hello&quot;
    </pre> </dd> 
<dt>Other Modifiers</dt> 
<dd>There are a number of flags that can be found at the end of regular expression constructs that are <i>not</i> generic regular expression flags, but apply to the operation being performed, like matching or substitution (&quot;m//&quot; or &quot;s///&quot; respectively). <p>Flags described further in &quot;Using regular expressions in Perl&quot; in perlretut are:</p>  <pre>  c  - keep the current position during repeated matching
  g  - globally match the pattern repeatedly in the string
    </pre> <p>Substitution-specific modifiers described in &quot;s/PATTERN/REPLACEMENT/msixpodualngcer&quot; in perlop are:</p>  <pre>  e  - evaluate the right-hand side as an expression
  ee - evaluate the right side as a string then eval the result
  o  - pretend to optimize your code, but actually introduce bugs
  r  - perform non-destructive substitution and return the new value
    </pre> </dd>
</dl>
<p>Regular expression modifiers are usually written in documentation as <i>e.g.</i>, &quot;the &quot;/x&quot; modifier&quot;, even though the delimiter in question might not really be a slash. The modifiers &quot;/imnsxadlup&quot; may also be embedded within the regular expression itself using the &quot;(?...)&quot; construct, see &quot;Extended Patterns&quot; below.</p>
<p><i>Details on some modifiers</i></p>
<p>Some of the modifiers require more explanation than given in the &quot;Overview&quot; above.</p>
<p>&quot;/x&quot; and &quot;/xx&quot;</p>
<p>A single &quot;/x&quot; tells the regular expression parser to ignore most whitespace that is neither backslashed nor within a bracketed character class, nor within the characters of a multi-character metapattern like &quot;(?i: ... )&quot;. You can use this to break up your regular expression into more readable parts. Also, the &quot;#&quot; character is treated as a metacharacter introducing a comment that runs up to the pattern's closing delimiter, or to the end of the current line if the pattern extends onto the next line. Hence, this is very much like an ordinary Perl code comment. (You can include the closing delimiter within the comment only if you precede it with a backslash, so be careful!)</p>
<p>Use of &quot;/x&quot; means that if you want real whitespace or &quot;#&quot; characters in the pattern (outside a bracketed character class, which is unaffected by &quot;/x&quot;), then you'll either have to escape them (using backslashes or &quot;\Q...\E&quot;) or encode them using octal, hex, or &quot;\N{}&quot; or &quot;\p{name=...}&quot; escapes. It is ineffective to try to continue a comment onto the next line by escaping the &quot;\n&quot; with a backslash or &quot;\Q&quot;.</p>
<p>You can use &quot;(?#text)&quot; to create a comment that ends earlier than the end of the current line, but &quot;text&quot; also can't contain the closing delimiter unless escaped with a backslash.</p>
<p>A common pitfall is to forget that &quot;#&quot; characters (outside a bracketed character class) begin a comment under &quot;/x&quot; and are not matched literally. Just keep that in mind when trying to puzzle out why a particular &quot;/x&quot; pattern isn't working as expected. Inside a bracketed character class, &quot;#&quot; retains its non-special, literal meaning.</p>
<p>Starting in Perl v5.26, if the modifier has a second &quot;x&quot; within it, the effect of a single &quot;/x&quot; is increased. The only difference is that inside bracketed character classes, non-escaped (by a backslash) SPACE and TAB characters are not added to the class, and hence can be inserted to make the classes more readable:</p>

<pre>    / [d-e g-i 3-7]/xx
    /[ ! @ &quot; # $ % ^ &amp; * () = ? &lt;&gt; ' ]/xx
</pre>
<p>may be easier to grasp than the squashed equivalents</p>

<pre>    /[d-eg-i3-7]/
    /[!@&quot;#$%^&amp;*()=?&lt;&gt;']/
</pre>
<p>Note that this unfortunately doesn't mean that your bracketed classes can contain comments or extend over multiple lines. A &quot;#&quot; inside a character class is still just a literal &quot;#&quot;, and doesn't introduce a comment. And, unless the closing bracket is on the same line as the opening one, the newline character (and everything on the next line(s) until terminated by a &quot;]&quot; will be part of the class, just as if you'd written &quot;\n&quot;.</p>
<p>Taken together, these features go a long way towards making Perl's regular expressions more readable. Here's an example:</p>

<pre>    # Delete (most) C comments.
    $program =~ s {
        /\*     # Match the opening delimiter.
        .*?     # Match a minimal number of characters.
        \*/     # Match the closing delimiter.
    } []gsx;
</pre>
<p>Note that anything inside a &quot;\Q...\E&quot; stays unaffected by &quot;/x&quot;. And note that &quot;/x&quot; doesn't affect space interpretation within a single multi-character construct. For example &quot;(?:...)&quot; can't have a space between the &quot;(&quot;, &quot;?&quot;, and &quot;:&quot;. Within any delimiters for such a construct, allowed spaces are not affected by &quot;/x&quot;, and depend on the construct. For example, all constructs using curly braces as delimiters, such as &quot;\x{...}&quot; can have blanks within but adjacent to the braces, but not elsewhere, and no non-blank space characters. An exception are Unicode properties which follow Unicode rules, for which see &quot;Properties accessible through \p{} and \P{}&quot; in perluniprops.</p>
<p>The set of characters that are deemed whitespace are those that Unicode calls &quot;Pattern White Space&quot;, namely:</p>

<pre> U+0009 CHARACTER TABULATION
 U+000A LINE FEED
 U+000B LINE TABULATION
 U+000C FORM FEED
 U+000D CARRIAGE RETURN
 U+0020 SPACE
 U+0085 NEXT LINE
 U+200E LEFT-TO-RIGHT MARK
 U+200F RIGHT-TO-LEFT MARK
 U+2028 LINE SEPARATOR
 U+2029 PARAGRAPH SEPARATOR
</pre>
<p>Character set modifiers</p>
<p>&quot;/d&quot;, &quot;/u&quot;, &quot;/a&quot;, and &quot;/l&quot;, available starting in 5.14, are called the character set modifiers; they affect the character set rules used for the regular expression.</p>
<p>The &quot;/d&quot;, &quot;/u&quot;, and &quot;/l&quot; modifiers are not likely to be of much use to you, and so you need not worry about them very much. They exist for Perl's internal use, so that complex regular expression data structures can be automatically serialized and later exactly reconstituted, including all their nuances. But, since Perl can't keep a secret, and there may be rare instances where they are useful, they are documented here.</p>
<p>The &quot;/a&quot; modifier, on the other hand, may be useful. Its purpose is to allow code that is to work mostly on ASCII data to not have to concern itself with Unicode.</p>
<p>Briefly, &quot;/l&quot; sets the character set to that of whatever <b>L</b>ocale is in effect at the time of the execution of the pattern match.</p>
<p>&quot;/u&quot; sets the character set to <b>U</b>nicode.</p>
<p>&quot;/a&quot; also sets the character set to Unicode, BUT adds several restrictions for <b>A</b>SCII-safe matching.</p>
<p>&quot;/d&quot; is the old, problematic, pre-5.14 <b>D</b>efault character set behavior. Its only use is to force that old behavior.</p>
<p>At any given time, exactly one of these modifiers is in effect. Their existence allows Perl to keep the originally compiled behavior of a regular expression, regardless of what rules are in effect when it is actually executed. And if it is interpolated into a larger regex, the original's rules continue to apply to it, and don't affect the other parts.</p>
<p>The &quot;/l&quot; and &quot;/u&quot; modifiers are automatically selected for regular expressions compiled within the scope of various pragmas, and we recommend that in general, you use those pragmas instead of specifying these modifiers explicitly. For one thing, the modifiers affect only pattern matching, and do not extend to even any replacement done, whereas using the pragmas gives consistent results for all appropriate operations within their scopes. For example,</p>

<pre> s/foo/\Ubar/il
</pre>
<p>will match &quot;foo&quot; using the locale's rules for case-insensitive matching, but the &quot;/l&quot; does not affect how the &quot;\U&quot; operates. Most likely you want both of them to use locale rules. To do this, instead compile the regular expression within the scope of &quot;use locale&quot;. This both implicitly adds the &quot;/l&quot;, and applies locale rules to the &quot;\U&quot;. The lesson is to &quot;use locale&quot;, and not &quot;/l&quot; explicitly.</p>
<p>Similarly, it would be better to use &quot;use feature 'unicode_strings'&quot; instead of,</p>

<pre> s/foo/\Lbar/iu
</pre>
<p>to get Unicode rules, as the &quot;\L&quot; in the former (but not necessarily the latter) would also use Unicode rules.</p>
<p>More detail on each of the modifiers follows. Most likely you don't need to know this detail for &quot;/l&quot;, &quot;/u&quot;, and &quot;/d&quot;, and can skip ahead to /a.</p>
<p>/l</p>
<p>means to use the current locale's rules (see perllocale) when pattern matching. For example, &quot;\w&quot; will match the &quot;word&quot; characters of that locale, and &quot;/i&quot; case-insensitive matching will match according to the locale's case folding rules. The locale used will be the one in effect at the time of execution of the pattern match. This may not be the same as the compilation-time locale, and can differ from one match to another if there is an intervening call of the <b>setlocale()</b> function.</p>
<p>Prior to v5.20, Perl did not support multi-byte locales. Starting then, UTF-8 locales are supported. No other multi byte locales are ever likely to be supported. However, in all locales, one can have code points above 255 and these will always be treated as Unicode no matter what locale is in effect.</p>
<p>Under Unicode rules, there are a few case-insensitive matches that cross the 255/256 boundary. Except for UTF-8 locales in Perls v5.20 and later, these are disallowed under &quot;/l&quot;. For example, 0xFF (on ASCII platforms) does not caselessly match the character at 0x178, &quot;LATIN CAPITAL LETTER Y WITH DIAERESIS&quot;, because 0xFF may not be &quot;LATIN SMALL LETTER Y WITH DIAERESIS&quot; in the current locale, and Perl has no way of knowing if that character even exists in the locale, much less what code point it is.</p>
<p>In a UTF-8 locale in v5.20 and later, the only visible difference between locale and non-locale in regular expressions should be tainting, if your perl supports taint checking (see perlsec).</p>
<p>This modifier may be specified to be the default by &quot;use locale&quot;, but see &quot;Which character set modifier is in effect?&quot;.</p>
<p>/u</p>
<p>means to use Unicode rules when pattern matching. On ASCII platforms, this means that the code points between 128 and 255 take on their Latin-1 (ISO-8859-1) meanings (which are the same as Unicode's). (Otherwise Perl considers their meanings to be undefined.) Thus, under this modifier, the ASCII platform effectively becomes a Unicode platform; and hence, for example, &quot;\w&quot; will match any of the more than 100_000 word characters in Unicode.</p>
<p>Unlike most locales, which are specific to a language and country pair, Unicode classifies all the characters that are letters <i>somewhere</i> in the world as &quot;\w&quot;. For example, your locale might not think that &quot;LATIN SMALL LETTER ETH&quot; is a letter (unless you happen to speak Icelandic), but Unicode does. Similarly, all the characters that are decimal digits somewhere in the world will match &quot;\d&quot;; this is hundreds, not 10, possible matches. And some of those digits look like some of the 10 ASCII digits, but mean a different number, so a human could easily think a number is a different quantity than it really is. For example, &quot;BENGALI DIGIT FOUR&quot; (U+09EA) looks very much like an &quot;ASCII DIGIT EIGHT&quot; (U+0038), and &quot;LEPCHA DIGIT SIX&quot; (U+1C46) looks very much like an &quot;ASCII DIGIT FIVE&quot; (U+0035). And, &quot;\d+&quot;, may match strings of digits that are a mixture from different writing systems, creating a security issue. A fraudulent website, for example, could display the price of something using U+1C46, and it would appear to the user that something cost 500 units, but it really costs 600. A browser that enforced script runs (&quot;Script Runs&quot;) would prevent that fraudulent display. &quot;<b>num()</b>&quot; in Unicode::UCD can also be used to sort this out. Or the &quot;/a&quot; modifier can be used to force &quot;\d&quot; to match just the ASCII 0 through 9.</p>
<p>Also, under this modifier, case-insensitive matching works on the full set of Unicode characters. The &quot;KELVIN SIGN&quot;, for example matches the letters &quot;k&quot; and &quot;K&quot;; and &quot;LATIN SMALL LIGATURE FF&quot; matches the sequence &quot;ff&quot;, which, if you're not prepared, might make it look like a hexadecimal constant, presenting another potential security issue. See &lt;https://unicode.org/reports/tr36&gt; for a detailed discussion of Unicode security issues.</p>
<p>This modifier may be specified to be the default by &quot;use feature 'unicode_strings&quot;, &quot;use locale ':not_characters'&quot;, or &quot;use v5.12&quot; (or higher), but see &quot;Which character set modifier is in effect?&quot;.</p>
<p>/d</p>
<p><b>IMPORTANT:</b> Because of the unpredictable behaviors this modifier causes, only use it to maintain weird backward compatibilities. Use the &quot;unicode_strings&quot; feature in new code to avoid inadvertently enabling this modifier by default.</p>
<p>What does this modifier do? It &quot;Depends&quot;!</p>
<p>This modifier means to use platform-native matching rules except when there is cause to use Unicode rules instead, as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>the target string's UTF8 flag (see below) is set; or</dd> 
<dt>2.</dt> 
<dd>the pattern's UTF8 flag (see below) is set; or</dd> 
<dt>3.</dt> 
<dd>the pattern explicitly mentions a code point that is above 255 (say by &quot;\x{100}&quot;); or</dd> 
<dt>4.</dt> 
<dd>the pattern uses a Unicode name (&quot;\N{...}&quot;); or</dd> 
<dt>5.</dt> 
<dd>the pattern uses a Unicode property (&quot;\p{...}&quot; or &quot;\P{...}&quot;); or</dd> 
<dt>6.</dt> 
<dd>the pattern uses a Unicode break (&quot;\b{...}&quot; or &quot;\B{...}&quot;); or</dd> 
<dt>7.</dt> 
<dd>the pattern uses &quot;(?[ ])&quot;</dd> 
<dt>8.</dt> 
<dd>the pattern uses &quot;(*script_run: ...)&quot;</dd>
</dl>
<p>Regarding the &quot;UTF8 flag&quot; references above: normally Perl applications shouldn't think about that flag. It's part of Perl's internals, so it can change whenever Perl wants. &quot;/d&quot; may thus cause unpredictable results. See &quot;The &quot;Unicode Bug&quot;&quot; in perlunicode. This bug has become rather infamous, leading to yet other (without swearing) names for this modifier like &quot;Dicey&quot; and &quot;Dodgy&quot;.</p>
<p>Here are some examples of how that works on an ASCII platform:</p>

<pre> $str =  &quot;\xDF&quot;;        #
 utf8::downgrade($str); # $str is not UTF8-flagged.
 $str =~ /^\w/;         # No match, since no UTF8 flag.
 $str .= &quot;\x{0e0b}&quot;;    # Now $str is UTF8-flagged.
 $str =~ /^\w/;         # Match! $str is now UTF8-flagged.
 chop $str;
 $str =~ /^\w/;         # Still a match! $str retains its UTF8 flag.
</pre>
<p>Under Perl's default configuration this modifier is automatically selected by default when none of the others are, so yet another name for it (unfortunately) is &quot;Default&quot;.</p>
<p>Whenever you can, use the &quot;unicode_strings&quot; to cause &quot;/u&quot; to be the default instead.</p>
<p>/a (and /aa)</p>
<p>This modifier stands for ASCII-restrict (or ASCII-safe). This modifier may be doubled-up to increase its effect.</p>
<p>When it appears singly, it causes the sequences &quot;\d&quot;, &quot;\s&quot;, &quot;\w&quot;, and the Posix character classes to match only in the ASCII range. They thus revert to their pre-5.6, pre-Unicode meanings. Under &quot;/a&quot;, &quot;\d&quot; always means precisely the digits &quot;0&quot; to &quot;9&quot;; &quot;\s&quot; means the five characters &quot;[ \f\n\r\t]&quot;, and starting in Perl v5.18, the vertical tab; &quot;\w&quot; means the 63 characters &quot;[A-Za-z0-9_]&quot;; and likewise, all the Posix classes such as &quot;[[:print:]]&quot; match only the appropriate ASCII-range characters.</p>
<p>This modifier is useful for people who only incidentally use Unicode, and who do not wish to be burdened with its complexities and security concerns.</p>
<p>With &quot;/a&quot;, one can write &quot;\d&quot; with confidence that it will only match ASCII characters, and should the need arise to match beyond ASCII, you can instead use &quot;\p{Digit}&quot; (or &quot;\p{Word}&quot; for &quot;\w&quot;). There are similar &quot;\p{...}&quot; constructs that can match beyond ASCII both white space (see &quot;Whitespace&quot; in perlrecharclass), and Posix classes (see &quot;POSIX Character Classes&quot; in perlrecharclass). Thus, this modifier doesn't mean you can't use Unicode, it means that to get Unicode matching you must explicitly use a construct (&quot;\p{}&quot;, &quot;\P{}&quot;) that signals Unicode.</p>
<p>As you would expect, this modifier causes, for example, &quot;\D&quot; to mean the same thing as &quot;[^0-9]&quot;; in fact, all non-ASCII characters match &quot;\D&quot;, &quot;\S&quot;, and &quot;\W&quot;. &quot;\b&quot; still means to match at the boundary between &quot;\w&quot; and &quot;\W&quot;, using the &quot;/a&quot; definitions of them (similarly for &quot;\B&quot;).</p>
<p>Otherwise, &quot;/a&quot; behaves like the &quot;/u&quot; modifier, in that case-insensitive matching uses Unicode rules; for example, &quot;k&quot; will match the Unicode &quot;\N{KELVIN SIGN}&quot; under &quot;/i&quot; matching, and code points in the Latin1 range, above ASCII will have Unicode rules when it comes to case-insensitive matching.</p>
<p>To forbid ASCII/non-ASCII matches (like &quot;k&quot; with &quot;\N{KELVIN SIGN}&quot;), specify the &quot;a&quot; twice, for example &quot;/aai&quot; or &quot;/aia&quot;. (The first occurrence of &quot;a&quot; restricts the &quot;\d&quot;, <i>etc</i>., and the second occurrence adds the &quot;/i&quot; restrictions.) But, note that code points outside the ASCII range will use Unicode rules for &quot;/i&quot; matching, so the modifier doesn't really restrict things to just ASCII; it just forbids the intermixing of ASCII and non-ASCII.</p>
<p>To summarize, this modifier provides protection for applications that don't wish to be exposed to all of Unicode. Specifying it twice gives added protection.</p>
<p>This modifier may be specified to be the default by &quot;use re '/a'&quot; or &quot;use re '/aa'&quot;. If you do so, you may actually have occasion to use the &quot;/u&quot; modifier explicitly if there are a few regular expressions where you do want full Unicode rules (but even here, it's best if everything were under feature &quot;unicode_strings&quot;, along with the &quot;use re '/aa'&quot;). Also see &quot;Which character set modifier is in effect?&quot;.</p>
<p>Which character set modifier is in effect?</p>
<p>Which of these modifiers is in effect at any given point in a regular expression depends on a fairly complex set of interactions. These have been designed so that in general you don't have to worry about it, but this section gives the gory details. As explained below in &quot;Extended Patterns&quot; it is possible to explicitly specify modifiers that apply only to portions of a regular expression. The innermost always has priority over any outer ones, and one applying to the whole expression has priority over any of the default settings that are described in the remainder of this section.</p>
<p>The &quot;use re '/foo'&quot; pragma can be used to set default modifiers (including these) for regular expressions compiled within its scope. This pragma has precedence over the other pragmas listed below that also change the defaults. Note that the /x modifier does NOT affect &quot;split STR&quot; patterns.</p>
<p>Otherwise, &quot;use locale&quot; sets the default modifier to &quot;/l&quot;; and &quot;use feature 'unicode_strings&quot;, or &quot;use v5.12&quot; (or higher) set the default to &quot;/u&quot; when not in the same scope as either &quot;use locale&quot; or &quot;use bytes&quot;. (&quot;use locale ':not_characters'&quot; also sets the default to &quot;/u&quot;, overriding any plain &quot;use locale&quot;.) Unlike the mechanisms mentioned above, these affect operations besides regular expressions pattern matching, and so give more consistent results with other operators, including using &quot;\U&quot;, &quot;\l&quot;, <i>etc</i>. in substitution replacements.</p>
<p>If none of the above apply, for backwards compatibility reasons, the &quot;/d&quot; modifier is the one in effect by default. As this can lead to unexpected results, it is best to specify which other rule set should be used.</p>
<p>Character set modifier behavior prior to Perl 5.14</p>
<p>Prior to 5.14, there were no explicit modifiers, but &quot;/l&quot; was implied for regexes compiled within the scope of &quot;use locale&quot;, and &quot;/d&quot; was implied otherwise. However, interpolating a regex into a larger regex would ignore the original compilation in favor of whatever was in effect at the time of the second compilation. There were a number of inconsistencies (bugs) with the &quot;/d&quot; modifier, where Unicode rules would be used when inappropriate, and vice versa. &quot;\p{}&quot; did not imply Unicode rules, and neither did all occurrences of &quot;\N{}&quot;, until 5.12.</p> <h3>Regular Expressions</h3>
<p><i>Quantifiers</i></p>
<p>Quantifiers are used when a particular portion of a pattern needs to match a certain number (or numbers) of times. If there isn't a quantifier the number of times to match is exactly one. The following standard quantifiers are recognized:</p>

<pre>    *           Match 0 or more times
    +           Match 1 or more times
    ?           Match 1 or 0 times
    {n}         Match exactly n times
    {n,}        Match at least n times
    {,n}        Match at most n times
    {n,m}       Match at least n but not more than m times
</pre>
<p>(If a non-escaped curly bracket occurs in a context other than one of the quantifiers listed above, where it does not form part of a backslashed sequence like &quot;\x{...}&quot;, it is either a fatal syntax error, or treated as a regular character, generally with a deprecation warning raised. To escape it, you can precede it with a backslash (&quot;\{&quot;) or enclose it within square brackets (&quot;[{]&quot;). This change will allow for future syntax extensions (like making the lower bound of a quantifier optional), and better error checking of quantifiers).</p>
<p>The &quot;*&quot; quantifier is equivalent to &quot;{0,}&quot;, the &quot;+&quot; quantifier to &quot;{1,}&quot;, and the &quot;?&quot; quantifier to &quot;{0,1}&quot;. <i>n</i> and <i>m</i> are limited to non-negative integral values less than a preset limit defined when perl is built. This is usually 65534 on the most common platforms. The actual limit can be seen in the error message generated by code such as this:</p>

<pre>    $_ **= $_ , / {$_} / for 2 .. 42;
</pre>
<p>By default, a quantified subpattern is &quot;greedy&quot;, that is, it will match as many times as possible (given a particular starting location) while still allowing the rest of the pattern to match. If you want it to match the minimum number of times possible, follow the quantifier with a &quot;?&quot;. Note that the meanings don't change, just the &quot;greediness&quot;:</p>

<pre>    *?        Match 0 or more times, not greedily
    +?        Match 1 or more times, not greedily
    ??        Match 0 or 1 time, not greedily
    {n}?      Match exactly n times, not greedily (redundant)
    {n,}?     Match at least n times, not greedily
    {,n}?     Match at most n times, not greedily
    {n,m}?    Match at least n but not more than m times, not greedily
</pre>
<p>Normally when a quantified subpattern does not allow the rest of the overall pattern to match, Perl will backtrack. However, this behaviour is sometimes undesirable. Thus Perl provides the &quot;possessive&quot; quantifier form as well.</p>

<pre> *+     Match 0 or more times and give nothing back
 ++     Match 1 or more times and give nothing back
 ?+     Match 0 or 1 time and give nothing back
 {n}+   Match exactly n times and give nothing back (redundant)
 {n,}+  Match at least n times and give nothing back
 {,n}+  Match at most n times and give nothing back
 {n,m}+ Match at least n but not more than m times and give nothing back
</pre>
<p>For instance,</p>

<pre>   'aaaa' =~ /a++a/
</pre>
<p>will never match, as the &quot;a++&quot; will gobble up all the &quot;a&quot;'s in the string and won't leave any for the remaining part of the pattern. This feature can be extremely useful to give perl hints about where it shouldn't backtrack. For instance, the typical &quot;match a double-quoted string&quot; problem can be most efficiently performed when written as:</p>

<pre>   /&quot;(?:[^&quot;\\]++|\\.)*+&quot;/
</pre>
<p>as we know that if the final quote does not match, backtracking will not help. See the independent subexpression &quot;(?&gt;<i>pattern</i>)&quot; for more details; possessive quantifiers are just syntactic sugar for that construct. For instance the above example could also be written as follows:</p>

<pre>   /&quot;(?&gt;(?:(?&gt;[^&quot;\\]+)|\\.)*)&quot;/
</pre>
<p>Note that the possessive quantifier modifier can not be combined with the non-greedy modifier. This is because it would make no sense. Consider the follow equivalency table:</p>

<pre>    Illegal         Legal
    ------------    ------
    X??+            X{0}
    X+?+            X{1}
    X{min,max}?+    X{min}
</pre>
<p><i>Escape sequences</i></p>
<p>Because patterns are processed as double-quoted strings, the following also work:</p>

<pre> \t          tab                   (HT, TAB)
 \n          newline               (LF, NL)
 \r          return                (CR)
 \f          form feed             (FF)
 \a          alarm (bell)          (BEL)
 \e          escape (think troff)  (ESC)
 \cK         control char          (example: VT)
 \x{}, \x00  character whose ordinal is the given hexadecimal number
 \N{name}    named Unicode character or character sequence
 \N{U+263D}  Unicode character     (example: FIRST QUARTER MOON)
 \o{}, \000  character whose ordinal is the given octal number
 \l          lowercase next char (think vi)
 \u          uppercase next char (think vi)
 \L          lowercase until \E (think vi)
 \U          uppercase until \E (think vi)
 \Q          quote (disable) pattern metacharacters until \E
 \E          end either case modification or quoted section, think vi
</pre>
<p>Details are in &quot;Quote and Quote-like Operators&quot; in perlop.</p>
<p><i>Character Classes and other Special Escapes</i></p>
<p>In addition, Perl defines the following:</p>

<pre> Sequence   Note    Description
  [...]     [1]  Match a character according to the rules of the
                   bracketed character class defined by the &quot;...&quot;.
                   Example: [a-z] matches &quot;a&quot; or &quot;b&quot; or &quot;c&quot; ... or &quot;z&quot;
  [[:...:]] [2]  Match a character according to the rules of the POSIX
                   character class &quot;...&quot; within the outer bracketed
                   character class.  Example: [[:upper:]] matches any
                   uppercase character.
  (?[...])  [8]  Extended bracketed character class
  \w        [3]  Match a &quot;word&quot; character (alphanumeric plus &quot;_&quot;, plus
                   other connector punctuation chars plus Unicode
                   marks)
  \W        [3]  Match a non-&quot;word&quot; character
  \s        [3]  Match a whitespace character
  \S        [3]  Match a non-whitespace character
  \d        [3]  Match a decimal digit character
  \D        [3]  Match a non-digit character
  \pP       [3]  Match P, named property.  Use \p{Prop} for longer names
  \PP       [3]  Match non-P
  \X        [4]  Match Unicode &quot;eXtended grapheme cluster&quot;
  \1        [5]  Backreference to a specific capture group or buffer.
                   '1' may actually be any positive integer.
  \g1       [5]  Backreference to a specific or previous group,
  \g{-1}    [5]  The number may be negative indicating a relative
                   previous group and may optionally be wrapped in
                   curly brackets for safer parsing.
  \g{name}  [5]  Named backreference
  \k&lt;name&gt;  [5]  Named backreference
  \k'name'  [5]  Named backreference
  \k{name}  [5]  Named backreference
  \K        [6]  Keep the stuff left of the \K, don't include it in $&amp;
  \N        [7]  Any character but \n.  Not affected by /s modifier
  \v        [3]  Vertical whitespace
  \V        [3]  Not vertical whitespace
  \h        [3]  Horizontal whitespace
  \H        [3]  Not horizontal whitespace
  \R        [4]  Linebreak
</pre>
<dl> 
<dt>[1]</dt> 
<dd>See &quot;Bracketed Character Classes&quot; in perlrecharclass for details.</dd> 
<dt>[2]</dt> 
<dd>See &quot;POSIX Character Classes&quot; in perlrecharclass for details.</dd> 
<dt>[3]</dt> 
<dd>See &quot;Unicode Character Properties&quot; in perlunicode for details</dd> 
<dt>[4]</dt> 
<dd>See &quot;Misc&quot; in perlrebackslash for details.</dd> 
<dt>[5]</dt> 
<dd>See &quot;Capture groups&quot; below for details.</dd> 
<dt>[6]</dt> 
<dd>See &quot;Extended Patterns&quot; below for details.</dd> 
<dt>[7]</dt> 
<dd>Note that &quot;\N&quot; has two meanings. When of the form &quot;\N{<i>NAME</i>}&quot;, it matches the character or character sequence whose name is <i>NAME</i>; and similarly when of the form &quot;\N{U+<i>hex</i>}&quot;, it matches the character whose Unicode code point is <i>hex</i>. Otherwise it matches any character but &quot;\n&quot;.</dd> 
<dt>[8]</dt> 
<dd>See &quot;Extended Bracketed Character Classes&quot; in perlrecharclass for details.</dd>
</dl>
<p><i>Assertions</i></p>
<p>Besides &quot;^&quot; and &quot;$&quot;, Perl defines the following zero-width assertions:</p>

<pre> \b{}   Match at Unicode boundary of specified type
 \B{}   Match where corresponding \b{} doesn't match
 \b     Match a \w\W or \W\w boundary
 \B     Match except at a \w\W or \W\w boundary
 \A     Match only at beginning of string
 \Z     Match only at end of string, or before newline at the end
 \z     Match only at end of string
 \G     Match only at pos() (e.g. at the end-of-match position
        of prior m//g)
</pre>
<p>A Unicode boundary (&quot;\b{}&quot;), available starting in v5.22, is a spot between two characters, or before the first character in the string, or after the final character in the string where certain criteria defined by Unicode are met. See &quot;\b{}, \b, \B{}, \B&quot; in perlrebackslash for details.</p>
<p>A word boundary (&quot;\b&quot;) is a spot between two characters that has a &quot;\w&quot; on one side of it and a &quot;\W&quot; on the other side of it (in either order), counting the imaginary characters off the beginning and end of the string as matching a &quot;\W&quot;. (Within character classes &quot;\b&quot; represents backspace rather than a word boundary, just as it normally does in any double-quoted string.) The &quot;\A&quot; and &quot;\Z&quot; are just like &quot;^&quot; and &quot;$&quot;, except that they won't match multiple times when the &quot;/m&quot; modifier is used, while &quot;^&quot; and &quot;$&quot; will match at every internal line boundary. To match the actual end of the string and not ignore an optional trailing newline, use &quot;\z&quot;.</p>
<p>The &quot;\G&quot; assertion can be used to chain global matches (using &quot;m//g&quot;), as described in &quot;Regexp Quote-Like Operators&quot; in perlop. It is also useful when writing &quot;lex&quot;-like scanners, when you have several patterns that you want to match against consequent substrings of your string; see the previous reference. The actual location where &quot;\G&quot; will match can also be influenced by using pos() as an lvalue: see &quot;pos&quot; in perlfunc. Note that the rule for zero-length matches (see &quot;Repeated Patterns Matching a Zero-length Substring&quot;) is modified somewhat, in that contents to the left of &quot;\G&quot; are not counted when determining the length of the match. Thus the following will not match forever:</p>

<pre>     my $string = 'ABC';
     pos($string) = 1;
     while ($string =~ /(.\G)/g) {
         print $1;
     }
</pre>
<p>It will print 'A' and then terminate, as it considers the match to be zero-width, and thus will not match at the same position twice in a row.</p>
<p>It is worth noting that &quot;\G&quot; improperly used can result in an infinite loop. Take care when using patterns that include &quot;\G&quot; in an alternation.</p>
<p>Note also that &quot;s///&quot; will refuse to overwrite part of a substitution that has already been replaced; so for example this will stop after the first iteration, rather than iterating its way backwards through the string:</p>

<pre>    $_ = &quot;123456789&quot;;
    pos = 6;
    s/.(?=.\G)/X/g;
    print;      # prints 1234X6789, not XXXXX6789
</pre>
<p><i>Capture groups</i></p>
<p>The grouping construct &quot;( ... )&quot; creates capture groups (also referred to as capture buffers). To refer to the current contents of a group later on, within the same pattern, use &quot;\g1&quot; (or &quot;\g{1}&quot;) for the first, &quot;\g2&quot; (or &quot;\g{2}&quot;) for the second, and so on. This is called a <i>backreference</i>.</p>

<p>There is no limit to the number of captured substrings that you may use. Groups are numbered with the leftmost open parenthesis being number 1, <i>etc</i>. If a group did not match, the associated backreference won't match either. (This can happen if the group is optional, or in a different branch of an alternation.) You can omit the &quot;g&quot;, and write &quot;\1&quot;, <i>etc</i>, but there are some issues with this form, described below.</p>
<p>You can also refer to capture groups relatively, by using a negative number, so that &quot;\g-1&quot; and &quot;\g{-1}&quot; both refer to the immediately preceding capture group, and &quot;\g-2&quot; and &quot;\g{-2}&quot; both refer to the group before it. For example:</p>

<pre>        /
         (Y)            # group 1
         (              # group 2
            (X)         # group 3
            \g{-1}      # backref to group 3
            \g{-3}      # backref to group 1
         )
        /x
</pre>
<p>would match the same as &quot;/(Y) ( (X) \g3 \g1 )/x&quot;. This allows you to interpolate regexes into larger regexes and not have to worry about the capture groups being renumbered.</p>
<p>You can dispense with numbers altogether and create named capture groups. The notation is &quot;(?&lt;<i>name</i>&gt;...)&quot; to declare and &quot;\g{<i>name</i>}&quot; to reference. (To be compatible with .Net regular expressions, &quot;\g{<i>name</i>}&quot; may also be written as &quot;\k{<i>name</i>}&quot;, &quot;\k&lt;<i>name</i>&gt;&quot; or &quot;\k'<i>name</i>'&quot;.) <i>name</i> must not begin with a number, nor contain hyphens. When different groups within the same pattern have the same name, any reference to that name assumes the leftmost defined group. Named groups count in absolute and relative numbering, and so can also be referred to by those numbers. (It's possible to do things with named capture groups that would otherwise require &quot;(??{})&quot;.)</p>
<p>Capture group contents are dynamically scoped and available to you outside the pattern until the end of the enclosing block or until the next successful match in the same scope, whichever comes first. See &quot;Compound Statements&quot; in perlsyn and &quot;Scoping Rules of Regex Variables&quot; in perlvar for more details.</p>
<p>You can access the contents of a capture group by absolute number (using &quot;$1&quot; instead of &quot;\g1&quot;, <i>etc</i>); or by name via the &quot;%+&quot; hash, using &quot;$+{<i>name</i>}&quot;.</p>
<p>Braces are required in referring to named capture groups, but are optional for absolute or relative numbered ones. Braces are safer when creating a regex by concatenating smaller strings. For example if you have &quot;qr/$x$y/&quot;, and $x contained &quot;\g1&quot;, and $y contained &quot;37&quot;, you would get &quot;/\g137/&quot; which is probably not what you intended.</p>
<p>If you use braces, you may also optionally add any number of blank (space or tab) characters within but adjacent to the braces, like &quot;\g{ -1 }&quot;, or &quot;\k{ <i>name</i> }&quot;.</p>
<p>The &quot;\g&quot; and &quot;\k&quot; notations were introduced in Perl 5.10.0. Prior to that there were no named nor relative numbered capture groups. Absolute numbered groups were referred to using &quot;\1&quot;, &quot;\2&quot;, <i>etc</i>., and this notation is still accepted (and likely always will be). But it leads to some ambiguities if there are more than 9 capture groups, as &quot;\10&quot; could mean either the tenth capture group, or the character whose ordinal in octal is 010 (a backspace in ASCII). Perl resolves this ambiguity by interpreting &quot;\10&quot; as a backreference only if at least 10 left parentheses have opened before it. Likewise &quot;\11&quot; is a backreference only if at least 11 left parentheses have opened before it. And so on. &quot;\1&quot; through &quot;\9&quot; are always interpreted as backreferences. There are several examples below that illustrate these perils. You can avoid the ambiguity by always using &quot;\g{}&quot; or &quot;\g&quot; if you mean capturing groups; and for octal constants always using &quot;\o{}&quot;, or for &quot;\077&quot; and below, using 3 digits padded with leading zeros, since a leading zero implies an octal constant.</p>
<p>The &quot;\<i>digit</i>&quot; notation also works in certain circumstances outside the pattern. See &quot;Warning on \1 Instead of $1&quot; below for details.</p>
<p>Examples:</p>

<pre>    s/^([^ ]*) *([^ ]*)/$2 $1/;     # swap first two words
    /(.)\g1/                        # find first doubled char
         and print &quot;'$1' is the first doubled character\n&quot;;
    /(?&lt;char&gt;.)\k&lt;char&gt;/            # ... a different way
         and print &quot;'$+{char}' is the first doubled character\n&quot;;
    /(?'char'.)\g1/                 # ... mix and match
         and print &quot;'$1' is the first doubled character\n&quot;;
    if (/Time: (..):(..):(..)/) {   # parse out values
        $hours = $1;
        $minutes = $2;
        $seconds = $3;
    }
    /(.)(.)(.)(.)(.)(.)(.)(.)(.)\g10/   # \g10 is a backreference
    /(.)(.)(.)(.)(.)(.)(.)(.)(.)\10/    # \10 is octal
    /((.)(.)(.)(.)(.)(.)(.)(.)(.))\10/  # \10 is a backreference
    /((.)(.)(.)(.)(.)(.)(.)(.)(.))\010/ # \010 is octal
    $x = '(.)\1';        # Creates problems when concatenated.
    $y = '(.)\g{1}';     # Avoids the problems.
    &quot;aa&quot; =~ /${x}/;      # True
    &quot;aa&quot; =~ /${y}/;      # True
    &quot;aa0&quot; =~ /${x}0/;    # False!
    &quot;aa0&quot; =~ /${y}0/;    # True
    &quot;aa\x08&quot; =~ /${x}0/;  # True!
    &quot;aa\x08&quot; =~ /${y}0/;  # False
</pre>
<p>Several special variables also refer back to portions of the previous match. $+ returns whatever the last bracket match matched. $&amp; returns the entire matched string. (At one point $0 did also, but now it returns the name of the program.) &quot;$`&quot; returns everything before the matched string. &quot;$'&quot; returns everything after the matched string. And $^N contains whatever was matched by the most-recently closed group (submatch). $^N can be used in extended patterns (see below), for example to assign a submatch to a variable.</p>
<p>These special variables, like the &quot;%+&quot; hash and the numbered match variables ($1, $2, $3, <i>etc</i>.) are dynamically scoped until the end of the enclosing block or until the next successful match, whichever comes first. (See &quot;Compound Statements&quot; in perlsyn.)</p>
<p>The &quot;@{^CAPTURE}&quot; array may be used to access ALL of the capture buffers as an array without needing to know how many there are. For instance</p>

<pre>    $string=~/$pattern/ and @captured = @{^CAPTURE};
</pre>
<p>will place a copy of each capture variable, $1, $2 etc, into the @captured array.</p>
<p>Be aware that when interpolating a subscript of the &quot;@{^CAPTURE}&quot; array you must use demarcated curly brace notation:</p>

<pre>    print &quot;${^CAPTURE[0]}&quot;;
</pre>
<p>See &quot;Demarcated variable names using braces&quot; in perldata for more on this notation.</p>
<p><b>NOTE</b>: Failed matches in Perl do not reset the match variables, which makes it easier to write code that tests for a series of more specific cases and remembers the best match.</p>
<p><b>WARNING</b>: If your code is to run on Perl 5.16 or earlier, beware that once Perl sees that you need one of $&amp;, &quot;$`&quot;, or &quot;$'&quot; anywhere in the program, it has to provide them for every pattern match. This may substantially slow your program.</p>
<p>Perl uses the same mechanism to produce $1, $2, <i>etc</i>, so you also pay a price for each pattern that contains capturing parentheses. (To avoid this cost while retaining the grouping behaviour, use the extended regular expression &quot;(?: ... )&quot; instead.) But if you never use $&amp;, &quot;$`&quot; or &quot;$'&quot;, then patterns <i>without</i> capturing parentheses will not be penalized. So avoid $&amp;, &quot;$'&quot;, and &quot;$`&quot; if you can, but if you can't (and some algorithms really appreciate them), once you've used them once, use them at will, because you've already paid the price.</p>
<p>Perl 5.16 introduced a slightly more efficient mechanism that notes separately whether each of &quot;$`&quot;, $&amp;, and &quot;$'&quot; have been seen, and thus may only need to copy part of the string. Perl 5.20 introduced a much more efficient copy-on-write mechanism which eliminates any slowdown.</p>
<p>As another workaround for this problem, Perl 5.10.0 introduced &quot;${^PREMATCH}&quot;, &quot;${^MATCH}&quot; and &quot;${^POSTMATCH}&quot;, which are equivalent to &quot;$`&quot;, $&amp; and &quot;$'&quot;, <b>except</b> that they are only guaranteed to be defined after a successful match that was executed with the &quot;/p&quot; (preserve) modifier. The use of these variables incurs no global performance penalty, unlike their punctuation character equivalents, however at the trade-off that you have to tell perl when you want to use them.</p> <h3>Quoting (escaping) metacharacters</h3>
<p>To cause a metacharacter to match its literal self, you precede it with a backslash. Unlike some other regular expression languages, any sequence consisting of a backslash followed by a non-alphanumeric matches that non-alphanumeric, literally. So things like &quot;\\&quot;, &quot;\(&quot;, &quot;\)&quot;, &quot;\[&quot;, &quot;\]&quot;, &quot;\{&quot;, or &quot;\}&quot; are always interpreted as the literal character that follows the backslash.</p>
<p>(That's not true when an alphanumeric character is preceded by a backslash. There are a few such &quot;escape sequences&quot;, like &quot;\w&quot;, which have special matching behaviors in Perl. All such are currently limited to ASCII-range alphanumerics.)</p>
<p>The best method to escape metacharacters is to use the quotemeta() function, or the equivalent, but the more flexible, and often more convenient, &quot;\Q&quot; metaquoting escape sequence</p>

<pre>    quotemeta $pattern;
</pre>
<p>This changes $pattern so that the metacharacters are quoted. You can then do</p>

<pre>    $string =~ s/$pattern/foo/;
</pre>
<p>and be assured that any metacharacters in $pattern will match their literal selves. If you instead use &quot;\Q&quot;, like:</p>

<pre>    $string =~ s/\Qpattern/foo/;
</pre>
<p>you don't have to have a separate $pattern variable. Further, there is an additional escape sequence, &quot;\E&quot; that can be combined with &quot;\Q&quot; to allow you to escape whatever portions of the pattern you desire:</p>

<pre>    $string =~ s/$unquoted\Q$quoted\E$unquoted/foo/;
</pre>
<p>Beware that if you put literal backslashes (those not inside interpolated variables) between &quot;\Q&quot; and &quot;\E&quot;, double-quotish backslash interpolation may lead to confusing results. If you <i>need</i> to use literal backslashes within &quot;\Q...\E&quot;, consult &quot;Gory details of parsing quoted constructs&quot; in perlop.</p>
<p>In older code, you may see something like this:</p>

<pre>    $pattern =~ s/(\W)/\\$1/g;
    $string =~ s/$pattern/foo/;
</pre>
<p>This simply adds backslashes before all non-&quot;word&quot; characters to disable any special meanings they might have. (If &quot;use locale&quot; is in effect, the current locale can affect the results.) This paradigm is inadequate for Unicode.</p>
<p>quotemeta() and &quot;\Q&quot; are more fully described in &quot;quotemeta&quot; in perlfunc.</p> <h3>Extended Patterns</h3>
<p>Perl also defines a consistent extension syntax for features not found in standard tools like <b>awk</b> and <b>lex</b>. The syntax for most of these is a pair of parentheses with a question mark as the first thing within the parentheses. The character after the question mark indicates the extension.</p>
<p>A question mark was chosen for this and for the minimal-matching construct because 1) question marks are rare in older regular expressions, and 2) whenever you see one, you should stop and &quot;question&quot; exactly what is going on. That's psychology....</p>
<dl> 
<dt>&quot;(?#<i>text</i>)&quot;</dt> 
<dd>A comment. The <i>text</i> is ignored. Note that Perl closes the comment as soon as it sees a &quot;)&quot;, so there is no way to put a literal &quot;)&quot; in the comment. The pattern's closing delimiter must be escaped by a backslash if it appears in the comment. <p>See &quot;/x&quot; for another way to have comments in patterns.</p> <p>Note that a comment can go just about anywhere, except in the middle of an escape sequence. Examples:</p>  <pre> qr/foo(?#comment)bar/'  # Matches 'foobar'
 # The pattern below matches 'abcd', 'abccd', or 'abcccd'
 qr/abc(?#comment between literal and its quantifier){1,3}d/
 # The pattern below generates a syntax error, because the '\p' must
 # be followed immediately by a '{'.
 qr/\p(?#comment between \p and its property name){Any}/
 # The pattern below generates a syntax error, because the initial
 # '\(' is a literal opening parenthesis, and so there is nothing
 # for the  closing ')' to match
 qr/\(?#the backslash means this isn't a comment)p{Any}/
 # Comments can be used to fold long patterns into multiple lines
 qr/First part of a long regex(?#
   )remaining part/
    </pre> </dd> 
<dt>&quot;(?adlupimnsx-imnsx)&quot;</dt> 
 
<dt>&quot;(?^alupimnsx)&quot;</dt> 
<dd>Zero or more embedded pattern-match modifiers, to be turned on (or turned off if preceded by &quot;-&quot;) for the remainder of the pattern or the remainder of the enclosing pattern group (if any). <p>This is particularly useful for dynamically-generated patterns, such as those read in from a configuration file, taken from an argument, or specified in a table somewhere. Consider the case where some patterns want to be case-sensitive and some do not: The case-insensitive ones merely need to include &quot;(?i)&quot; at the front of the pattern. For example:</p>  <pre>    $pattern = &quot;foobar&quot;;
    if ( /$pattern/i ) { }
    # more flexible:
    $pattern = &quot;(?i)foobar&quot;;
    if ( /$pattern/ ) { }
    </pre> <p>These modifiers are restored at the end of the enclosing group. For example,</p>  <pre>    ( (?i) blah ) \s+ \g1
    </pre> <p>will match &quot;blah&quot; in any case, some spaces, and an exact (<i>including the case</i>!) repetition of the previous word, assuming the &quot;/x&quot; modifier, and no &quot;/i&quot; modifier outside this group.</p> <p>These modifiers do not carry over into named subpatterns called in the enclosing group. In other words, a pattern such as &quot;((?i)(?&amp;<i>NAME</i>))&quot; does not change the case-sensitivity of the <i>NAME</i> pattern.</p> <p>A modifier is overridden by later occurrences of this construct in the same scope containing the same modifier, so that</p>  <pre>    /((?im)foo(?-m)bar)/
    </pre> <p>matches all of &quot;foobar&quot; case insensitively, but uses &quot;/m&quot; rules for only the &quot;foo&quot; portion. The &quot;a&quot; flag overrides &quot;aa&quot; as well; likewise &quot;aa&quot; overrides &quot;a&quot;. The same goes for &quot;x&quot; and &quot;xx&quot;. Hence, in</p>  <pre>    /(?-x)foo/xx
    </pre> <p>both &quot;/x&quot; and &quot;/xx&quot; are turned off during matching &quot;foo&quot;. And in</p>  <pre>    /(?x)foo/x
    </pre> <p>&quot;/x&quot; but NOT &quot;/xx&quot; is turned on for matching &quot;foo&quot;. (One might mistakenly think that since the inner &quot;(?x)&quot; is already in the scope of &quot;/x&quot;, that the result would effectively be the sum of them, yielding &quot;/xx&quot;. It doesn't work that way.) Similarly, doing something like &quot;(?xx-x)foo&quot; turns off all &quot;x&quot; behavior for matching &quot;foo&quot;, it is not that you subtract 1 &quot;x&quot; from 2 to get 1 &quot;x&quot; remaining.</p> <p>Any of these modifiers can be set to apply globally to all regular expressions compiled within the scope of a &quot;use re&quot;. See &quot;'/flags' mode&quot; in re.</p> <p>Starting in Perl 5.14, a &quot;^&quot; (caret or circumflex accent) immediately after the &quot;?&quot; is a shorthand equivalent to &quot;d-imnsx&quot;. Flags (except &quot;d&quot;) may follow the caret to override it. But a minus sign is not legal with it.</p> <p>Note that the &quot;a&quot;, &quot;d&quot;, &quot;l&quot;, &quot;p&quot;, and &quot;u&quot; modifiers are special in that they can only be enabled, not disabled, and the &quot;a&quot;, &quot;d&quot;, &quot;l&quot;, and &quot;u&quot; modifiers are mutually exclusive: specifying one de-specifies the others, and a maximum of one (or two &quot;a&quot;'s) may appear in the construct. Thus, for example, &quot;(?-p)&quot; will warn when compiled under &quot;use warnings&quot;; &quot;(?-d:...)&quot; and &quot;(?dl:...)&quot; are fatal errors.</p> <p>Note also that the &quot;p&quot; modifier is special in that its presence anywhere in a pattern has a global effect.</p> <p>Having zero modifiers makes this a no-op (so why did you specify it, unless it's generated code), and starting in v5.30, warns under &quot;use re 'strict'&quot;.</p> </dd> 
<dt>&quot;(?:<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(?adluimnsx-imnsx:<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(?^aluimnsx:<i>pattern</i>)&quot;</dt> 
<dd>This is for clustering, not capturing; it groups subexpressions like &quot;()&quot;, but doesn't make backreferences as &quot;()&quot; does. So  <pre>    @fields = split(/\b(?:a|b|c)\b/)
    </pre> <p>matches the same field delimiters as</p>  <pre>    @fields = split(/\b(a|b|c)\b/)
    </pre> <p>but doesn't spit out the delimiters themselves as extra fields (even though that's the behaviour of &quot;split&quot; in perlfunc when its pattern contains capturing groups). It's also cheaper not to capture characters if you don't need to.</p> <p>Any letters between &quot;?&quot; and &quot;:&quot; act as flags modifiers as with &quot;(?adluimnsx-imnsx)&quot;. For example,</p>  <pre>    /(?s-i:more.*than).*million/i
    </pre> <p>is equivalent to the more verbose</p>  <pre>    /(?:(?s-i)more.*than).*million/i
    </pre> <p>Note that any &quot;()&quot; constructs enclosed within this one will still capture unless the &quot;/n&quot; modifier is in effect.</p> <p>Like the &quot;(?adlupimnsx-imnsx)&quot; construct, &quot;aa&quot; and &quot;a&quot; override each other, as do &quot;xx&quot; and &quot;x&quot;. They are not additive. So, doing something like &quot;(?xx-x:foo)&quot; turns off all &quot;x&quot; behavior for matching &quot;foo&quot;.</p> <p>Starting in Perl 5.14, a &quot;^&quot; (caret or circumflex accent) immediately after the &quot;?&quot; is a shorthand equivalent to &quot;d-imnsx&quot;. Any positive flags (except &quot;d&quot;) may follow the caret, so</p>  <pre>    (?^x:foo)
    </pre> <p>is equivalent to</p>  <pre>    (?x-imns:foo)
    </pre> <p>The caret tells Perl that this cluster doesn't inherit the flags of any surrounding pattern, but uses the system defaults (&quot;d-imnsx&quot;), modified by any flags specified.</p> <p>The caret allows for simpler stringification of compiled regular expressions. These look like</p>  <pre>    (?^:pattern)
    </pre> <p>with any non-default flags appearing between the caret and the colon. A test that looks at such stringification thus doesn't need to have the system default flags hard-coded in it, just the caret. If new flags are added to Perl, the meaning of the caret's expansion will change to include the default for those flags, so the test will still work, unchanged.</p> <p>Specifying a negative flag after the caret is an error, as the flag is redundant.</p> <p>Mnemonic for &quot;(?^...)&quot;: A fresh beginning since the usual use of a caret is to match at the beginning.</p> </dd> 
<dt>&quot;(?|<i>pattern</i>)&quot;</dt> 
<dd>This is the &quot;branch reset&quot; pattern, which has the special property that the capture groups are numbered from the same starting point in each alternation branch. It is available starting from perl 5.10.0. <p>Capture groups are numbered from left to right, but inside this construct the numbering is restarted for each branch.</p> <p>The numbering within each branch will be as normal, and any groups following this construct will be numbered as though the construct contained only one branch, that being the one with the most capture groups in it.</p> <p>This construct is useful when you want to capture one of a number of alternative matches.</p> <p>Consider the following pattern. The numbers underneath show in which group the captured content will be stored.</p>  <pre>    # before  ---------------branch-reset----------- after
    / ( a )  (?| x ( y ) z | (p (q) r) | (t) u (v) ) ( z ) /x
    # 1            2         2  3        2     3     4
    </pre> <p>Be careful when using the branch reset pattern in combination with named captures. Named captures are implemented as being aliases to numbered groups holding the captures, and that interferes with the implementation of the branch reset pattern. If you are using named captures in a branch reset pattern, it's best to use the same names, in the same order, in each of the alternations:</p>  <pre>   /(?|  (?&lt;a&gt; x ) (?&lt;b&gt; y )
      |  (?&lt;a&gt; z ) (?&lt;b&gt; w )) /x
    </pre> <p>Not doing so may lead to surprises:</p>  <pre>  &quot;12&quot; =~ /(?| (?&lt;a&gt; \d+ ) | (?&lt;b&gt; \D+))/x;
  say $+{a};    # Prints '12'
  say $+{b};    # *Also* prints '12'.
    </pre> <p>The problem here is that both the group named &quot;a&quot; and the group named &quot;b&quot; are aliases for the group belonging to $1.</p> </dd> 
<dt>Lookaround Assertions</dt> 
<dd>Lookaround assertions are zero-width patterns which match a specific pattern without including it in $&amp;. Positive assertions match when their subpattern matches, negative assertions match when their subpattern fails. Lookbehind matches text up to the current match position, lookahead matches text following the current match position.</dd>
</dl> <dl> 
<dt>&quot;(?=<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*pla:<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*positive_lookahead:<i>pattern</i>)&quot;</dt> 
<dd>A zero-width positive lookahead assertion. For example, &quot;/\w+(?=\t)/&quot; matches a word followed by a tab, without including the tab in $&amp;.</dd> 
<dt>&quot;(?!<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*nla:<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*negative_lookahead:<i>pattern</i>)&quot;</dt> 
<dd>A zero-width negative lookahead assertion. For example &quot;/foo(?!bar)/&quot; matches any occurrence of &quot;foo&quot; that isn't followed by &quot;bar&quot;. Note however that lookahead and lookbehind are NOT the same thing. You cannot use this for lookbehind. <p>If you are looking for a &quot;bar&quot; that isn't preceded by a &quot;foo&quot;, &quot;/(?!foo)bar/&quot; will not do what you want. That's because the &quot;(?!foo)&quot; is just saying that the next thing cannot be &quot;foo&quot;--and it's not, it's a &quot;bar&quot;, so &quot;foobar&quot; will match. Use lookbehind instead (see below).</p> </dd> 
<dt>&quot;(?&lt;=<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;\K&quot;</dt> 
 
<dt>&quot;(*plb:<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*positive_lookbehind:<i>pattern</i>)&quot;</dt> 
<dd>A zero-width positive lookbehind assertion. For example, &quot;/(?&lt;=\t)\w+/&quot; matches a word that follows a tab, without including the tab in $&amp;. <p>Prior to Perl 5.30, it worked only for fixed-width lookbehind, but starting in that release, it can handle variable lengths from 1 to 255 characters as an experimental feature. The feature is enabled automatically if you use a variable length positive lookbehind assertion.</p> <p>In Perl 5.35.10 the scope of the experimental nature of this construct has been reduced, and experimental warnings will only be produced when the construct contains capturing parentheses. The warnings will be raised at pattern compilation time, unless turned off, in the &quot;experimental::vlb&quot; category. This is to warn you that the exact contents of capturing buffers in a variable length positive lookbehind is not well defined and is subject to change in a future release of perl.</p> <p>Currently if you use capture buffers inside of a positive variable length lookbehind the result will be the longest and thus leftmost match possible. This means that</p>  <pre>    &quot;aax&quot; =~ /(?=x)(?&lt;=(a|aa))/
    &quot;aax&quot; =~ /(?=x)(?&lt;=(aa|a))/
    &quot;aax&quot; =~ /(?=x)(?&lt;=(a{1,2}?)/
    &quot;aax&quot; =~ /(?=x)(?&lt;=(a{1,2})/
    </pre> <p>will all result in $1 containing &quot;aa&quot;. It is possible in a future release of perl we will change this behavior.</p> <p>There is a special form of this construct, called &quot;\K&quot; (available since Perl 5.10.0), which causes the regex engine to &quot;keep&quot; everything it had matched prior to the &quot;\K&quot; and not include it in $&amp;. This effectively provides non-experimental variable-length lookbehind of any length.</p> <p>And, there is a technique that can be used to handle variable length lookbehinds on earlier releases, and longer than 255 characters. It is described in &lt;http://www.drregex.com/2019/02/variable-length-lookbehinds-actually.html&gt;.</p> <p>Note that under &quot;/i&quot;, a few single characters match two or three other characters. This makes them variable length, and the 255 length applies to the maximum number of characters in the match. For example &quot;qr/\N{LATIN SMALL LETTER SHARP S}/i&quot; matches the sequence &quot;ss&quot;. Your lookbehind assertion could contain 127 Sharp S characters under &quot;/i&quot;, but adding a 128th would generate a compilation error, as that could match 256 &quot;s&quot; characters in a row.</p> <p>The use of &quot;\K&quot; inside of another lookaround assertion is allowed, but the behaviour is currently not well defined.</p> <p>For various reasons &quot;\K&quot; may be significantly more efficient than the equivalent &quot;(?&lt;=...)&quot; construct, and it is especially useful in situations where you want to efficiently remove something following something else in a string. For instance</p>  <pre>  s/(foo)bar/$1/g;
    </pre> <p>can be rewritten as the much more efficient</p>  <pre>  s/foo\Kbar//g;
    </pre> <p>Use of the non-greedy modifier &quot;?&quot; may not give you the expected results if it is within a capturing group within the construct.</p> </dd> 
<dt>&quot;(?&lt;!<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*nlb:<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*negative_lookbehind:<i>pattern</i>)&quot;</dt> 
<dd>A zero-width negative lookbehind assertion. For example &quot;/(?&lt;!bar)foo/&quot; matches any occurrence of &quot;foo&quot; that does not follow &quot;bar&quot;. <p>Prior to Perl 5.30, it worked only for fixed-width lookbehind, but starting in that release, it can handle variable lengths from 1 to 255 characters as an experimental feature. The feature is enabled automatically if you use a variable length negative lookbehind assertion.</p> <p>In Perl 5.35.10 the scope of the experimental nature of this construct has been reduced, and experimental warnings will only be produced when the construct contains capturing parentheses. The warnings will be raised at pattern compilation time, unless turned off, in the &quot;experimental::vlb&quot; category. This is to warn you that the exact contents of capturing buffers in a variable length negative lookbehind is not well defined and is subject to change in a future release of perl.</p> <p>Currently if you use capture buffers inside of a negative variable length lookbehind the result may not be what you expect, for instance:</p>  <pre>    say &quot;axfoo&quot;=~/(?=foo)(?&lt;!(a|ax)(?{ say $1 }))/ ? &quot;y&quot; : &quot;n&quot;;
    </pre> <p>will output the following:</p>  <pre>    a
    no
    </pre> <p>which does not make sense as this should print out &quot;ax&quot; as the &quot;a&quot; does not line up at the correct place. Another example would be:</p>  <pre>    say &quot;yes: '$1-$2'&quot; if &quot;aayfoo&quot;=~/(?=foo)(?&lt;!(a|aa)(a|aa)x)/;
    </pre> <p>will output the following:</p>  <pre>    yes: 'aa-a'
    </pre> <p>It is possible in a future release of perl we will change this behavior so both of these examples produced more reasonable output.</p> <p>Note that we are confident that the construct will match and reject patterns appropriately, the undefined behavior strictly relates to the value of the capture buffer during or after matching.</p> <p>There is a technique that can be used to handle variable length lookbehind on earlier releases, and longer than 255 characters. It is described in &lt;http://www.drregex.com/2019/02/variable-length-lookbehinds-actually.html&gt;.</p> <p>Note that under &quot;/i&quot;, a few single characters match two or three other characters. This makes them variable length, and the 255 length applies to the maximum number of characters in the match. For example &quot;qr/\N{LATIN SMALL LETTER SHARP S}/i&quot; matches the sequence &quot;ss&quot;. Your lookbehind assertion could contain 127 Sharp S characters under &quot;/i&quot;, but adding a 128th would generate a compilation error, as that could match 256 &quot;s&quot; characters in a row.</p> <p>Use of the non-greedy modifier &quot;?&quot; may not give you the expected results if it is within a capturing group within the construct.</p> </dd>
</dl> 
<dl> 
<dt>&quot;(?&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(?'<i>NAME</i>'<i>pattern</i>)&quot;</dt> 
<dd>A named capture group. Identical in every respect to normal capturing parentheses &quot;()&quot; but for the additional fact that the group can be referred to by name in various regular expression constructs (like &quot;\g{<i>NAME</i>}&quot;) and can be accessed by name after a successful match via &quot;%+&quot; or &quot;%-&quot;. See perlvar for more details on the &quot;%+&quot; and &quot;%-&quot; hashes. <p>If multiple distinct capture groups have the same name, then $+{<i>NAME</i>} will refer to the leftmost defined group in the match.</p> <p>The forms &quot;(?'<i>NAME</i>'<i>pattern</i>)&quot; and &quot;(?&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot; are equivalent.</p> <p><b>NOTE:</b> While the notation of this construct is the same as the similar function in .NET regexes, the behavior is not. In Perl the groups are numbered sequentially regardless of being named or not. Thus in the pattern</p>  <pre>  /(x)(?&lt;foo&gt;y)(z)/
    </pre> <p>$+{foo} will be the same as $2, and $3 will contain 'z' instead of the opposite which is what a .NET regex hacker might expect.</p> <p>Currently <i>NAME</i> is restricted to simple identifiers only. In other words, it must match &quot;/^[_A-Za-z][_A-Za-z0-9]*\z/&quot; or its Unicode extension (see utf8), though it isn't extended by the locale (see perllocale).</p> <p><b>NOTE:</b> In order to make things easier for programmers with experience with the Python or PCRE regex engines, the pattern &quot;(?P&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot; may be used instead of &quot;(?&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot;; however this form does not support the use of single quotes as a delimiter for the name.</p> </dd> 
<dt>&quot;\k&lt;<i>NAME</i>&gt;&quot;</dt> 
 
<dt>&quot;\k'<i>NAME</i>'&quot;</dt> 
 
<dt>&quot;\k{<i>NAME</i>}&quot;</dt> 
<dd>Named backreference. Similar to numeric backreferences, except that the group is designated by name and not number. If multiple groups have the same name then it refers to the leftmost defined group in the current match. <p>It is an error to refer to a name not defined by a &quot;(?&lt;<i>NAME</i>&gt;)&quot; earlier in the pattern.</p> <p>All three forms are equivalent, although with &quot;\k{ <i>NAME</i> }&quot;, you may optionally have blanks within but adjacent to the braces, as shown.</p> <p><b>NOTE:</b> In order to make things easier for programmers with experience with the Python or PCRE regex engines, the pattern &quot;(?P=<i>NAME</i>)&quot; may be used instead of &quot;\k&lt;<i>NAME</i>&gt;&quot;.</p> </dd> 
<dt>&quot;(?{ <i>code</i> })&quot;</dt> 
<dd><b>WARNING</b>: Using this feature safely requires that you understand its limitations. Code executed that has side effects may not perform identically from version to version due to the effect of future optimisations in the regex engine. For more information on this, see &quot;Embedded Code Execution Frequency&quot;. <p>This zero-width assertion executes any embedded Perl code. It always succeeds, and its return value is set as $^R.</p> <p>In literal patterns, the code is parsed at the same time as the surrounding code. While within the pattern, control is passed temporarily back to the perl parser, until the logically-balancing closing brace is encountered. This is similar to the way that an array index expression in a literal string is handled, for example</p>  <pre>    &quot;abc$array[ 1 + f('[') + g()]def&quot;
    </pre> <p>In particular, braces do not need to be balanced:</p>  <pre>    s/abc(?{ f('{'); })/def/
    </pre> <p>Even in a pattern that is interpolated and compiled at run-time, literal code blocks will be compiled once, at perl compile time; the following prints &quot;ABCD&quot;:</p>  <pre>    print &quot;D&quot;;
    my $qr = qr/(?{ BEGIN { print &quot;A&quot; } })/;
    my $foo = &quot;foo&quot;;
    /$foo$qr(?{ BEGIN { print &quot;B&quot; } })/;
    BEGIN { print &quot;C&quot; }
    </pre> <p>In patterns where the text of the code is derived from run-time information rather than appearing literally in a source code /pattern/, the code is compiled at the same time that the pattern is compiled, and for reasons of security, &quot;use re 'eval'&quot; must be in scope. This is to stop user-supplied patterns containing code snippets from being executable.</p> <p>In situations where you need to enable this with &quot;use re 'eval'&quot;, you should also have taint checking enabled, if your perl supports it. Better yet, use the carefully constrained evaluation within a Safe compartment. See perlsec for details about both these mechanisms.</p> <p>From the viewpoint of parsing, lexical variable scope and closures,</p>  <pre>    /AAA(?{ BBB })CCC/
    </pre> <p>behaves approximately like</p>  <pre>    /AAA/ &amp;&amp; do { BBB } &amp;&amp; /CCC/
    </pre> <p>Similarly,</p>  <pre>    qr/AAA(?{ BBB })CCC/
    </pre> <p>behaves approximately like</p>  <pre>    sub { /AAA/ &amp;&amp; do { BBB } &amp;&amp; /CCC/ }
    </pre> <p>In particular:</p>  <pre>    { my $i = 1; $r = qr/(?{ print $i })/ }
    my $i = 2;
    /$r/; # prints &quot;1&quot;
    </pre> <p>Inside a &quot;(?{...})&quot; block, $_ refers to the string the regular expression is matching against. You can also use pos() to know what is the current position of matching within this string.</p> <p>The code block introduces a new scope from the perspective of lexical variable declarations, but <b>not</b> from the perspective of &quot;local&quot; and similar localizing behaviours. So later code blocks within the same pattern will still see the values which were localized in earlier blocks. These accumulated localizations are undone either at the end of a successful match, or if the assertion is backtracked (compare &quot;Backtracking&quot;). For example,</p>  <pre>  $_ = 'a' x 8;
  m&lt;
     (?{ $cnt = 0 })               # Initialize $cnt.
     (
       a
       (?{
           local $cnt = $cnt + 1;  # Update $cnt,
                                   # backtracking-safe.
       })
     )*
     aaaa
     (?{ $res = $cnt })            # On success copy to
                                   # non-localized location.
   &gt;x;
    </pre> <p>will initially increment $cnt up to 8; then during backtracking, its value will be unwound back to 4, which is the value assigned to $res. At the end of the regex execution, $cnt will be wound back to its initial value of 0.</p> <p>This assertion may be used as the condition in a</p>  <pre>    (?(condition)yes-pattern|no-pattern)
    </pre> <p>switch. If <i>not</i> used in this way, the result of evaluation of <i>code</i> is put into the special variable $^R. This happens immediately, so $^R can be used from other &quot;(?{ <i>code</i> })&quot; assertions inside the same regular expression.</p> <p>The assignment to $^R above is properly localized, so the old value of $^R is restored if the assertion is backtracked; compare &quot;Backtracking&quot;.</p> <p>Note that the special variable $^N is particularly useful with code blocks to capture the results of submatches in variables without having to keep track of the number of nested parentheses. For example:</p>  <pre>  $_ = &quot;The brown fox jumps over the lazy dog&quot;;
  /the (\S+)(?{ $color = $^N }) (\S+)(?{ $animal = $^N })/i;
  print &quot;color = $color, animal = $animal\n&quot;;
    </pre> <p>The use of this construct disables some optimisations globally in the pattern, and the pattern may execute much slower as a consequence. Use a &quot;*&quot; instead of the &quot;?&quot; block to create an optimistic form of this construct. &quot;(*{ ... })&quot; should not disable any optimisations.</p> </dd> 
<dt>&quot;(*{ <i>code</i> })&quot;</dt> 
<dd>This is *exactly* the same as &quot;(?{ <i>code</i> })&quot; with the exception that it does not disable <b>any</b> optimisations at all in the regex engine. How often it is executed may vary from perl release to perl release. In a failing match it may not even be executed at all.</dd> 
<dt>&quot;(??{ <i>code</i> })&quot;</dt> 
<dd><b>WARNING</b>: Using this feature safely requires that you understand its limitations. Code executed that has side effects may not perform identically from version to version due to the effect of future optimisations in the regex engine. For more information on this, see &quot;Embedded Code Execution Frequency&quot;. <p>This is a &quot;postponed&quot; regular subexpression. It behaves in <i>exactly</i> the same way as a &quot;(?{ <i>code</i> })&quot; code block as described above, except that its return value, rather than being assigned to $^R, is treated as a pattern, compiled if it's a string (or used as-is if it's a qr// object), then matched as if it were inserted instead of this construct.</p> <p>During the matching of this sub-pattern, it has its own set of captures which are valid during the sub-match, but are discarded once control returns to the main pattern. For example, the following matches, with the inner pattern capturing &quot;B&quot; and matching &quot;BB&quot;, while the outer pattern captures &quot;A&quot;;</p>  <pre>    my $inner = '(.)\1';
    &quot;ABBA&quot; =~ /^(.)(??{ $inner })\1/;
    print $1; # prints &quot;A&quot;;
    </pre> <p>Note that this means that there is no way for the inner pattern to refer to a capture group defined outside. (The code block itself can use $1, <i>etc</i>., to refer to the enclosing pattern's capture groups.) Thus, although</p>  <pre>    ('a' x 100)=~/(??{'(.)' x 100})/
    </pre> <p><i>will</i> match, it will <i>not</i> set $1 on exit.</p> <p>The following pattern matches a parenthesized group:</p>  <pre> $re = qr{
            \(
            (?:
               (?&gt; [^()]+ )  # Non-parens without backtracking
             |
               (??{ $re })   # Group with matching parens
            )*
            \)
         }x;
    </pre> <p>See also &quot;(?<i>PARNO</i>)&quot; for a different, more efficient way to accomplish the same task.</p> <p>Executing a postponed regular expression too many times without consuming any input string will also result in a fatal error. The depth at which that happens is compiled into perl, so it can be changed with a custom build.</p> <p>The use of this construct disables some optimisations globally in the pattern, and the pattern may execute much slower as a consequence.</p> </dd> 
<dt>&quot;(?<i>PARNO</i>)&quot; &quot;(?-<i>PARNO</i>)&quot; &quot;(?+<i>PARNO</i>)&quot; &quot;(?R)&quot; &quot;(?0)&quot;</dt> 
<dd>Recursive subpattern. Treat the contents of a given capture buffer in the current pattern as an independent subpattern and attempt to match it at the current position in the string. Information about capture state from the caller for things like backreferences is available to the subpattern, but capture buffers set by the subpattern are not visible to the caller. <p>Similar to &quot;(??{ <i>code</i> })&quot; except that it does not involve executing any code or potentially compiling a returned pattern string; instead it treats the part of the current pattern contained within a specified capture group as an independent pattern that must match at the current position. Also different is the treatment of capture buffers, unlike &quot;(??{ <i>code</i> })&quot; recursive patterns have access to their caller's match state, so one can use backreferences safely.</p> <p><i>PARNO</i> is a sequence of digits (not starting with 0) whose value reflects the paren-number of the capture group to recurse to. &quot;(?R)&quot; recurses to the beginning of the whole pattern. &quot;(?0)&quot; is an alternate syntax for &quot;(?R)&quot;. If <i>PARNO</i> is preceded by a plus or minus sign then it is assumed to be relative, with negative numbers indicating preceding capture groups and positive ones following. Thus &quot;(?-1)&quot; refers to the most recently declared group, and &quot;(?+1)&quot; indicates the next group to be declared. Note that the counting for relative recursion differs from that of relative backreferences, in that with recursion unclosed groups <b>are</b> included.</p> <p>The following pattern matches a function foo() which may contain balanced parentheses as the argument.</p>  <pre>  $re = qr{ (                   # paren group 1 (full function)
              foo
              (                 # paren group 2 (parens)
                \(
                  (             # paren group 3 (contents of parens)
                  (?:
                   (?&gt; [^()]+ ) # Non-parens without backtracking
                  |
                   (?2)         # Recurse to start of paren group 2
                  )*
                  )
                \)
              )
            )
          }x;
    </pre> <p>If the pattern was used as follows</p>  <pre>    'foo(bar(baz)+baz(bop))'=~/$re/
        and print &quot;\$1 = $1\n&quot;,
                  &quot;\$2 = $2\n&quot;,
                  &quot;\$3 = $3\n&quot;;
    </pre> <p>the output produced should be the following:</p>  <pre>    $1 = foo(bar(baz)+baz(bop))
    $2 = (bar(baz)+baz(bop))
    $3 = bar(baz)+baz(bop)
    </pre> <p>If there is no corresponding capture group defined, then it is a fatal error. Recursing deeply without consuming any input string will also result in a fatal error. The depth at which that happens is compiled into perl, so it can be changed with a custom build.</p> <p>The following shows how using negative indexing can make it easier to embed recursive patterns inside of a &quot;qr//&quot; construct for later use:</p>  <pre>    my $parens = qr/(\((?:[^()]++|(?-1))*+\))/;
    if (/foo $parens \s+ \+ \s+ bar $parens/x) {
       # do something here...
    }
    </pre> <p><b>Note</b> that this pattern does not behave the same way as the equivalent PCRE or Python construct of the same form. In Perl you can backtrack into a recursed group, in PCRE and Python the recursed into group is treated as atomic. Also, modifiers are resolved at compile time, so constructs like &quot;(?i:(?1))&quot; or &quot;(?:(?i)(?1))&quot; do not affect how the sub-pattern will be processed.</p> </dd> 
<dt>&quot;(?&amp;<i>NAME</i>)&quot;</dt> 
<dd>Recurse to a named subpattern. Identical to &quot;(?<i>PARNO</i>)&quot; except that the parenthesis to recurse to is determined by name. If multiple parentheses have the same name, then it recurses to the leftmost. <p>It is an error to refer to a name that is not declared somewhere in the pattern.</p> <p><b>NOTE:</b> In order to make things easier for programmers with experience with the Python or PCRE regex engines the pattern &quot;(?P&gt;<i>NAME</i>)&quot; may be used instead of &quot;(?&amp;<i>NAME</i>)&quot;.</p> </dd> 
<dt>&quot;(?(<i>condition</i>)<i>yes-pattern</i>|<i>no-pattern</i>)&quot;</dt> 
 
<dt>&quot;(?(<i>condition</i>)<i>yes-pattern</i>)&quot;</dt> 
<dd>Conditional expression. Matches <i>yes-pattern</i> if <i>condition</i> yields a true value, matches <i>no-pattern</i> otherwise. A missing pattern always matches. <p>&quot;(<i>condition</i>)&quot; should be one of:</p> </dd>
</dl> <dl> 
<dt>an integer in parentheses</dt> 
<dd>(which is valid if the corresponding pair of parentheses matched);</dd> 
<dt>a lookahead/lookbehind/evaluate zero-width assertion;</dt> 
 
<dt>a name in angle brackets or single quotes</dt> 
<dd>(which is valid if a group with the given name matched);</dd> 
<dt>the special symbol &quot;(R)&quot;</dt> 
<dd>(true when evaluated inside of recursion or eval). Additionally the &quot;R&quot; may be followed by a number, (which will be true when evaluated when recursing inside of the appropriate group), or by &quot;&amp;<i>NAME</i>&quot;, in which case it will be true only when evaluated during recursion in the named group.</dd>
</dl> <p>Here's a summary of the possible predicates:</p>
<dl> 
<dt>&quot;(1)&quot; &quot;(2)&quot; ...</dt> 
<dd>Checks if the numbered capturing group has matched something. Full syntax: &quot;(?(1)then|else)&quot;</dd> 
<dt>&quot;(&lt;<i>NAME</i>&gt;)&quot; &quot;('<i>NAME</i>')&quot;</dt> 
<dd>Checks if a group with the given name has matched something. Full syntax: &quot;(?(&lt;name&gt;)then|else)&quot;</dd> 
<dt>&quot;(?=...)&quot; &quot;(?!...)&quot; &quot;(?&lt;=...)&quot; &quot;(?&lt;!...)&quot;</dt> 
<dd>Checks whether the pattern matches (or does not match, for the &quot;!&quot; variants). Full syntax: &quot;(?(?=<i>lookahead</i>)<i>then</i>|<i>else</i>)&quot;</dd> 
<dt>&quot;(?{ <i>CODE</i> })&quot;</dt> 
<dd>Treats the return value of the code block as the condition. Full syntax: &quot;(?(?{ <i>CODE</i> })<i>then</i>|<i>else</i>)&quot; <p>Note use of this construct may globally affect the performance of the pattern. Consider using &quot;(*{ <i>CODE</i> })&quot;</p> </dd> 
<dt>&quot;(*{ <i>CODE</i> })&quot;</dt> 
<dd>Treats the return value of the code block as the condition. Full syntax: &quot;(?(*{ <i>CODE</i> })<i>then</i>|<i>else</i>)&quot;</dd> 
<dt>&quot;(R)&quot;</dt> 
<dd>Checks if the expression has been evaluated inside of recursion. Full syntax: &quot;(?(R)<i>then</i>|<i>else</i>)&quot;</dd> 
<dt>&quot;(R1)&quot; &quot;(R2)&quot; ...</dt> 
<dd>Checks if the expression has been evaluated while executing directly inside of the n-th capture group. This check is the regex equivalent of  <pre>  if ((caller(0))[3] eq 'subname') { ... }
    </pre> <p>In other words, it does not check the full recursion stack.</p> <p>Full syntax: &quot;(?(R1)<i>then</i>|<i>else</i>)&quot;</p> </dd> 
<dt>&quot;(R&amp;<i>NAME</i>)&quot;</dt> 
<dd>Similar to &quot;(R1)&quot;, this predicate checks to see if we're executing directly inside of the leftmost group with a given name (this is the same logic used by &quot;(?&amp;<i>NAME</i>)&quot; to disambiguate). It does not check the full stack, but only the name of the innermost active recursion. Full syntax: &quot;(?(R&amp;<i>name</i>)<i>then</i>|<i>else</i>)&quot;</dd> 
<dt>&quot;(DEFINE)&quot;</dt> 
<dd>In this case, the yes-pattern is never directly executed, and no no-pattern is allowed. Similar in spirit to &quot;(?{0})&quot; but more efficient. See below for details. Full syntax: &quot;(?(DEFINE)<i>definitions</i>...)&quot;</dd>
</dl> <p>For example:</p>

<pre>    m{ ( \( )?
       [^()]+
       (?(1) \) )
     }x
</pre>
<p>matches a chunk of non-parentheses, possibly included in parentheses themselves.</p>
<p>A special form is the &quot;(DEFINE)&quot; predicate, which never executes its yes-pattern directly, and does not allow a no-pattern. This allows one to define subpatterns which will be executed only by the recursion mechanism. This way, you can define a set of regular expression rules that can be bundled into any pattern you choose.</p>
<p>It is recommended that for this usage you put the DEFINE block at the end of the pattern, and that you name any subpatterns defined within it.</p>
<p>Also, it's worth noting that patterns defined this way probably will not be as efficient, as the optimizer is not very clever about handling them.</p>
<p>An example of how this might be used is as follows:</p>

<pre>  /(?&lt;NAME&gt;(?&amp;NAME_PAT))(?&lt;ADDR&gt;(?&amp;ADDRESS_PAT))
   (?(DEFINE)
     (?&lt;NAME_PAT&gt;....)
     (?&lt;ADDRESS_PAT&gt;....)
   )/x
</pre>
<p>Note that capture groups matched inside of recursion are not accessible after the recursion returns, so the extra layer of capturing groups is necessary. Thus $+{NAME_PAT} would not be defined even though $+{NAME} would be.</p>
<p>Finally, keep in mind that subpatterns created inside a DEFINE block count towards the absolute and relative number of captures, so this:</p>

<pre>    my @captures = &quot;a&quot; =~ /(.)                  # First capture
                           (?(DEFINE)
                               (?&lt;EXAMPLE&gt; 1 )  # Second capture
                           )/x;
    say scalar @captures;
</pre>
<p>Will output 2, not 1. This is particularly important if you intend to compile the definitions with the &quot;qr//&quot; operator, and later interpolate them in another pattern.</p> <dl> 
<dt>&quot;(?&gt;<i>pattern</i>)&quot;</dt> 
 
<dt>&quot;(*atomic:<i>pattern</i>)&quot;</dt> 
<dd>An &quot;independent&quot; subexpression, one which matches the substring that a standalone <i>pattern</i> would match if anchored at the given position, and it matches <i>nothing other than this substring</i>. This construct is useful for optimizations of what would otherwise be &quot;eternal&quot; matches, because it will not backtrack (see &quot;Backtracking&quot;). It may also be useful in places where the &quot;grab all you can, and do not give anything back&quot; semantic is desirable. <p>For example: &quot;^(?&gt;a*)ab&quot; will never match, since &quot;(?&gt;a*)&quot; (anchored at the beginning of string, as above) will match <i>all</i> characters &quot;a&quot; at the beginning of string, leaving no &quot;a&quot; for &quot;ab&quot; to match. In contrast, &quot;a*ab&quot; will match the same as &quot;a+b&quot;, since the match of the subgroup &quot;a*&quot; is influenced by the following group &quot;ab&quot; (see &quot;Backtracking&quot;). In particular, &quot;a*&quot; inside &quot;a*ab&quot; will match fewer characters than a standalone &quot;a*&quot;, since this makes the tail match.</p> <p>&quot;(?&gt;<i>pattern</i>)&quot; does not disable backtracking altogether once it has matched. It is still possible to backtrack past the construct, but not into it. So &quot;((?&gt;a*)|(?&gt;b*))ar&quot; will still match &quot;bar&quot;.</p> <p>An effect similar to &quot;(?&gt;<i>pattern</i>)&quot; may be achieved by writing &quot;(?=(<i>pattern</i>))\g{-1}&quot;. This matches the same substring as a standalone &quot;a+&quot;, and the following &quot;\g{-1}&quot; eats the matched string; it therefore makes a zero-length assertion into an analogue of &quot;(?&gt;...)&quot;. (The difference between these two constructs is that the second one uses a capturing group, thus shifting ordinals of backreferences in the rest of a regular expression.)</p> <p>Consider this pattern:</p>  <pre>    m{ \(
          (
            [^()]+           # x+
          |
            \( [^()]* \)
          )+
       \)
     }x
    </pre> <p>That will efficiently match a nonempty group with matching parentheses two levels deep or less. However, if there is no such group, it will take virtually forever on a long string. That's because there are so many different ways to split a long string into several substrings. This is what &quot;(.+)+&quot; is doing, and &quot;(.+)+&quot; is similar to a subpattern of the above pattern. Consider how the pattern above detects no-match on &quot;((()aaaaaaaaaaaaaaaaaa&quot; in several seconds, but that each extra letter doubles this time. This exponential performance will make it appear that your program has hung. However, a tiny change to this pattern</p>  <pre>    m{ \(
          (
            (?&gt; [^()]+ )        # change x+ above to (?&gt; x+ )
          |
            \( [^()]* \)
          )+
       \)
     }x
    </pre> <p>which uses &quot;(?&gt;...)&quot; matches exactly when the one above does (verifying this yourself would be a productive exercise), but finishes in a fourth the time when used on a similar string with 1000000 &quot;a&quot;s. Be aware, however, that, when this construct is followed by a quantifier, it currently triggers a warning message under the &quot;use warnings&quot; pragma or <b>-w</b> switch saying it &quot;matches null string many times in regex&quot;.</p> <p>On simple groups, such as the pattern &quot;(?&gt; [^()]+ )&quot;, a comparable effect may be achieved by negative lookahead, as in &quot;[^()]+ (?! [^()] )&quot;. This was only 4 times slower on a string with 1000000 &quot;a&quot;s.</p> <p>The &quot;grab all you can, and do not give anything back&quot; semantic is desirable in many situations where on the first sight a simple &quot;()*&quot; looks like the correct solution. Suppose we parse text with comments being delimited by &quot;#&quot; followed by some optional (horizontal) whitespace. Contrary to its appearance, &quot;#[ \t]*&quot; <i>is not</i> the correct subexpression to match the comment delimiter, because it may &quot;give up&quot; some whitespace if the remainder of the pattern can be made to match that way. The correct answer is either one of these:</p>  <pre>    (?&gt;#[ \t]*)
    #[ \t]*(?![ \t])
    </pre> <p>For example, to grab non-empty comments into $1, one should use either one of these:</p>  <pre>    / (?&gt; \# [ \t]* ) (        .+ ) /x;
    /     \# [ \t]*   ( [^ \t] .* ) /x;
    </pre> <p>Which one you pick depends on which of these expressions better reflects the above specification of comments.</p> <p>In some literature this construct is called &quot;atomic matching&quot; or &quot;possessive matching&quot;.</p> <p>Possessive quantifiers are equivalent to putting the item they are applied to inside of one of these constructs. The following equivalences apply:</p>  <pre>    Quantifier Form     Bracketing Form
    ---------------     ---------------
    PAT*+               (?&gt;PAT*)
    PAT++               (?&gt;PAT+)
    PAT?+               (?&gt;PAT?)
    PAT{min,max}+       (?&gt;PAT{min,max})
    </pre> <p>Nested &quot;(?&gt;...)&quot; constructs are not no-ops, even if at first glance they might seem to be. This is because the nested &quot;(?&gt;...)&quot; can restrict internal backtracking that otherwise might occur. For example,</p>  <pre> &quot;abc&quot; =~ /(?&gt;a[bc]*c)/
    </pre> <p>matches, but</p>  <pre> &quot;abc&quot; =~ /(?&gt;a(?&gt;[bc]*)c)/
    </pre> <p>does not.</p> </dd> 
<dt>&quot;(?[ ])&quot;</dt> 
<dd>See &quot;Extended Bracketed Character Classes&quot; in perlrecharclass.</dd>
</dl> <h3>Backtracking</h3>
<p>NOTE: This section presents an abstract approximation of regular expression behavior. For a more rigorous (and complicated) view of the rules involved in selecting a match among possible alternatives, see &quot;Combining RE Pieces&quot;.</p>
<p>A fundamental feature of regular expression matching involves the notion called <i>backtracking</i>, which is currently used (when needed) by all regular non-possessive expression quantifiers, namely &quot;*&quot;, &quot;*?&quot;, &quot;+&quot;, &quot;+?&quot;, &quot;{n,m}&quot;, and &quot;{n,m}?&quot;. Backtracking is often optimized internally, but the general principle outlined here is valid.</p>
<p>For a regular expression to match, the <i>entire</i> regular expression must match, not just part of it. So if the beginning of a pattern containing a quantifier succeeds in a way that causes later parts in the pattern to fail, the matching engine backs up and recalculates the beginning part--that's why it's called backtracking.</p>
<p>Here is an example of backtracking: Let's say you want to find the word following &quot;foo&quot; in the string &quot;Food is on the foo table.&quot;:</p>

<pre>    $_ = &quot;Food is on the foo table.&quot;;
    if ( /\b(foo)\s+(\w+)/i ) {
        print &quot;$2 follows $1.\n&quot;;
    }
</pre>
<p>When the match runs, the first part of the regular expression (&quot;\b(foo)&quot;) finds a possible match right at the beginning of the string, and loads up $1 with &quot;Foo&quot;. However, as soon as the matching engine sees that there's no whitespace following the &quot;Foo&quot; that it had saved in $1, it realizes its mistake and starts over again one character after where it had the tentative match. This time it goes all the way until the next occurrence of &quot;foo&quot;. The complete regular expression matches this time, and you get the expected output of &quot;table follows foo.&quot;</p>
<p>Sometimes minimal matching can help a lot. Imagine you'd like to match everything between &quot;foo&quot; and &quot;bar&quot;. Initially, you write something like this:</p>

<pre>    $_ =  &quot;The food is under the bar in the barn.&quot;;
    if ( /foo(.*)bar/ ) {
        print &quot;got &lt;$1&gt;\n&quot;;
    }
</pre>
<p>Which perhaps unexpectedly yields:</p>

<pre>  got &lt;d is under the bar in the &gt;
</pre>
<p>That's because &quot;.*&quot; was greedy, so you get everything between the <i>first</i> &quot;foo&quot; and the <i>last</i> &quot;bar&quot;. Here it's more effective to use minimal matching to make sure you get the text between a &quot;foo&quot; and the first &quot;bar&quot; thereafter.</p>

<pre>    if ( /foo(.*?)bar/ ) { print &quot;got &lt;$1&gt;\n&quot; }
  got &lt;d is under the &gt;
</pre>
<p>Here's another example. Let's say you'd like to match a number at the end of a string, and you also want to keep the preceding part of the match. So you write this:</p>

<pre>    $_ = &quot;I have 2 numbers: 53147&quot;;
    if ( /(.*)(\d*)/ ) {                                # Wrong!
        print &quot;Beginning is &lt;$1&gt;, number is &lt;$2&gt;.\n&quot;;
    }
</pre>
<p>That won't work at all, because &quot;.*&quot; was greedy and gobbled up the whole string. As &quot;\d*&quot; can match on an empty string the complete regular expression matched successfully.</p>

<pre>    Beginning is &lt;I have 2 numbers: 53147&gt;, number is &lt;&gt;.
</pre>
<p>Here are some variants, most of which don't work:</p>

<pre>    $_ = &quot;I have 2 numbers: 53147&quot;;
    @pats = qw{
        (.*)(\d*)
        (.*)(\d+)
        (.*?)(\d*)
        (.*?)(\d+)
        (.*)(\d+)$
        (.*?)(\d+)$
        (.*)\b(\d+)$
        (.*\D)(\d+)$
    };
    for $pat (@pats) {
        printf &quot;%-12s &quot;, $pat;
        if ( /$pat/ ) {
            print &quot;&lt;$1&gt; &lt;$2&gt;\n&quot;;
        } else {
            print &quot;FAIL\n&quot;;
        }
    }
</pre>
<p>That will print out:</p>

<pre>    (.*)(\d*)    &lt;I have 2 numbers: 53147&gt; &lt;&gt;
    (.*)(\d+)    &lt;I have 2 numbers: 5314&gt; &lt;7&gt;
    (.*?)(\d*)   &lt;&gt; &lt;&gt;
    (.*?)(\d+)   &lt;I have &gt; &lt;2&gt;
    (.*)(\d+)$   &lt;I have 2 numbers: 5314&gt; &lt;7&gt;
    (.*?)(\d+)$  &lt;I have 2 numbers: &gt; &lt;53147&gt;
    (.*)\b(\d+)$ &lt;I have 2 numbers: &gt; &lt;53147&gt;
    (.*\D)(\d+)$ &lt;I have 2 numbers: &gt; &lt;53147&gt;
</pre>
<p>As you see, this can be a bit tricky. It's important to realize that a regular expression is merely a set of assertions that gives a definition of success. There may be 0, 1, or several different ways that the definition might succeed against a particular string. And if there are multiple ways it might succeed, you need to understand backtracking to know which variety of success you will achieve.</p>
<p>When using lookahead assertions and negations, this can all get even trickier. Imagine you'd like to find a sequence of non-digits not followed by &quot;123&quot;. You might try to write that as</p>

<pre>    $_ = &quot;ABC123&quot;;
    if ( /^\D*(?!123)/ ) {                # Wrong!
        print &quot;Yup, no 123 in $_\n&quot;;
    }
</pre>
<p>But that isn't going to match; at least, not the way you're hoping. It claims that there is no 123 in the string. Here's a clearer picture of why that pattern matches, contrary to popular expectations:</p>

<pre>    $x = 'ABC123';
    $y = 'ABC445';
    print &quot;1: got $1\n&quot; if $x =~ /^(ABC)(?!123)/;
    print &quot;2: got $1\n&quot; if $y =~ /^(ABC)(?!123)/;
    print &quot;3: got $1\n&quot; if $x =~ /^(\D*)(?!123)/;
    print &quot;4: got $1\n&quot; if $y =~ /^(\D*)(?!123)/;
</pre>
<p>This prints</p>

<pre>    2: got ABC
    3: got AB
    4: got ABC
</pre>
<p>You might have expected test 3 to fail because it seems to a more general purpose version of test 1. The important difference between them is that test 3 contains a quantifier (&quot;\D*&quot;) and so can use backtracking, whereas test 1 will not. What's happening is that you've asked &quot;Is it true that at the start of $x, following 0 or more non-digits, you have something that's not 123?&quot; If the pattern matcher had let &quot;\D*&quot; expand to &quot;ABC&quot;, this would have caused the whole pattern to fail.</p>
<p>The search engine will initially match &quot;\D*&quot; with &quot;ABC&quot;. Then it will try to match &quot;(?!123)&quot; with &quot;123&quot;, which fails. But because a quantifier (&quot;\D*&quot;) has been used in the regular expression, the search engine can backtrack and retry the match differently in the hope of matching the complete regular expression.</p>
<p>The pattern really, <i>really</i> wants to succeed, so it uses the standard pattern back-off-and-retry and lets &quot;\D*&quot; expand to just &quot;AB&quot; this time. Now there's indeed something following &quot;AB&quot; that is not &quot;123&quot;. It's &quot;C123&quot;, which suffices.</p>
<p>We can deal with this by using both an assertion and a negation. We'll say that the first part in $1 must be followed both by a digit and by something that's not &quot;123&quot;. Remember that the lookaheads are zero-width expressions--they only look, but don't consume any of the string in their match. So rewriting this way produces what you'd expect; that is, case 5 will fail, but case 6 succeeds:</p>

<pre>    print &quot;5: got $1\n&quot; if $x =~ /^(\D*)(?=\d)(?!123)/;
    print &quot;6: got $1\n&quot; if $y =~ /^(\D*)(?=\d)(?!123)/;
    6: got ABC
</pre>
<p>In other words, the two zero-width assertions next to each other work as though they're ANDed together, just as you'd use any built-in assertions: &quot;/^$/&quot; matches only if you're at the beginning of the line AND the end of the line simultaneously. The deeper underlying truth is that juxtaposition in regular expressions always means AND, except when you write an explicit OR using the vertical bar. &quot;/ab/&quot; means match &quot;a&quot; AND (then) match &quot;b&quot;, although the attempted matches are made at different positions because &quot;a&quot; is not a zero-width assertion, but a one-width assertion.</p>
<p><b>WARNING</b>: Particularly complicated regular expressions can take exponential time to solve because of the immense number of possible ways they can use backtracking to try for a match. For example, without internal optimizations done by the regular expression engine, this will take a painfully long time to run:</p>

<pre>    'aaaaaaaaaaaa' =~ /((a{0,5}){0,5})*[c]/
</pre>
<p>And if you used &quot;*&quot;'s in the internal groups instead of limiting them to 0 through 5 matches, then it would take forever--or until you ran out of stack space. Moreover, these internal optimizations are not always applicable. For example, if you put &quot;{0,5}&quot; instead of &quot;*&quot; on the external group, no current optimization is applicable, and the match takes a long time to finish.</p>
<p>A powerful tool for optimizing such beasts is what is known as an &quot;independent group&quot;, which does not backtrack (see &quot;(?&gt;pattern)&quot;). Note also that zero-length lookahead/lookbehind assertions will not backtrack to make the tail match, since they are in &quot;logical&quot; context: only whether they match is considered relevant. For an example where side-effects of lookahead <i>might</i> have influenced the following match, see &quot;(?&gt;pattern)&quot;.</p> <h3>Script Runs</h3>
<p>A script run is basically a sequence of characters, all from the same Unicode script (see &quot;Scripts&quot; in perlunicode), such as Latin or Greek. In most places a single word would never be written in multiple scripts, unless it is a spoofing attack. An infamous example, is</p>

<pre> paypal.com
</pre>
<p>Those letters could all be Latin (as in the example just above), or they could be all Cyrillic (except for the dot), or they could be a mixture of the two. In the case of an internet address the &quot;.com&quot; would be in Latin, And any Cyrillic ones would cause it to be a mixture, not a script run. Someone clicking on such a link would not be directed to the real PayPal website, but an attacker would craft a look-alike one to attempt to gather sensitive information from the person.</p>
<p>Starting in Perl 5.28, it is now easy to detect strings that aren't script runs. Simply enclose just about any pattern like either of these:</p>

<pre> (*script_run:pattern)
 (*sr:pattern)
</pre>
<p>What happens is that after <i>pattern</i> succeeds in matching, it is subjected to the additional criterion that every character in it must be from the same script (see exceptions below). If this isn't true, backtracking occurs until something all in the same script is found that matches, or all possibilities are exhausted. This can cause a lot of backtracking, but generally, only malicious input will result in this, though the slow down could cause a denial of service attack. If your needs permit, it is best to make the pattern atomic to cut down on the amount of backtracking. This is so likely to be what you want, that instead of writing this:</p>

<pre> (*script_run:(?&gt;pattern))
</pre>
<p>you can write either of these:</p>

<pre> (*atomic_script_run:pattern)
 (*asr:pattern)
</pre>
<p>(See &quot;(?&gt;<i>pattern</i>)&quot;.)</p>
<p>In Taiwan, Japan, and Korea, it is common for text to have a mixture of characters from their native scripts and base Chinese. Perl follows Unicode's UTS 39 (&lt;https://unicode.org/reports/tr39/&gt;) Unicode Security Mechanisms in allowing such mixtures. For example, the Japanese scripts Katakana and Hiragana are commonly mixed together in practice, along with some Chinese characters, and hence are treated as being in a single script run by Perl.</p>
<p>The rules used for matching decimal digits are slightly stricter. Many scripts have their own sets of digits equivalent to the Western 0 through 9 ones. A few, such as Arabic, have more than one set. For a string to be considered a script run, all digits in it must come from the same set of ten, as determined by the first digit encountered. As an example,</p>

<pre> qr/(*script_run: \d+ \b )/x
</pre>
<p>guarantees that the digits matched will all be from the same set of 10. You won't get a look-alike digit from a different script that has a different value than what it appears to be.</p>
<p>Unicode has three pseudo scripts that are handled specially.</p>
<p>&quot;Unknown&quot; is applied to code points whose meaning has yet to be determined. Perl currently will match as a script run, any single character string consisting of one of these code points. But any string longer than one code point containing one of these will not be considered a script run.</p>
<p>&quot;Inherited&quot; is applied to characters that modify another, such as an accent of some type. These are considered to be in the script of the master character, and so never cause a script run to not match.</p>
<p>The other one is &quot;Common&quot;. This consists of mostly punctuation, emoji, characters used in mathematics and music, the ASCII digits 0 through 9, and full-width forms of these digits. These characters can appear intermixed in text in many of the world's scripts. These also don't cause a script run to not match. But like other scripts, all digits in a run must come from the same set of 10.</p>
<p>This construct is non-capturing. You can add parentheses to <i>pattern</i> to capture, if desired. You will have to do this if you plan to use &quot;(*ACCEPT) (*ACCEPT:arg)&quot; and not have it bypass the script run checking.</p>
<p>The &quot;Script_Extensions&quot; property as modified by UTS 39 (&lt;https://unicode.org/reports/tr39/&gt;) is used as the basis for this feature.</p>
<p>To summarize,</p>
<ul> <li>All length 0 or length 1 sequences are script runs.</li> <li>A longer sequence is a script run if and only if <b>all</b> of the following conditions are met:   </li>
</ul> <dl> 
<dt>1.</dt> 
<dd>No code point in the sequence has the &quot;Script_Extension&quot; property of &quot;Unknown&quot;. <p>This currently means that all code points in the sequence have been assigned by Unicode to be characters that aren't private use nor surrogate code points.</p> </dd> 
<dt>2.</dt> 
<dd>All characters in the sequence come from the Common script and/or the Inherited script and/or a single other script. <p>The script of a character is determined by the &quot;Script_Extensions&quot; property as modified by UTS 39 (&lt;https://unicode.org/reports/tr39/&gt;), as described above.</p> </dd> 
<dt>3.</dt> 
<dd>All decimal digits in the sequence come from the same block of 10 consecutive digits.</dd>
</dl>  <h3>Special Backtracking Control Verbs</h3>
<p>These special patterns are generally of the form &quot;(*<i>VERB</i>:<i>arg</i>)&quot;. Unless otherwise stated the <i>arg</i> argument is optional; in some cases, it is mandatory.</p>
<p>Any pattern containing a special backtracking verb that allows an argument has the special behaviour that when executed it sets the current package's $REGERROR and $REGMARK variables. When doing so the following rules apply:</p>
<p>On failure, the $REGERROR variable will be set to the <i>arg</i> value of the verb pattern, if the verb was involved in the failure of the match. If the <i>arg</i> part of the pattern was omitted, then $REGERROR will be set to the name of the last &quot;(*MARK:<i>NAME</i>)&quot; pattern executed, or to TRUE if there was none. Also, the $REGMARK variable will be set to FALSE.</p>
<p>On a successful match, the $REGERROR variable will be set to FALSE, and the $REGMARK variable will be set to the name of the last &quot;(*MARK:<i>NAME</i>)&quot; pattern executed. See the explanation for the &quot;(*MARK:<i>NAME</i>)&quot; verb below for more details.</p>
<p><b>NOTE:</b> $REGERROR and $REGMARK are not magic variables like $1 and most other regex-related variables. They are not local to a scope, nor readonly, but instead are volatile package variables similar to $AUTOLOAD. They are set in the package containing the code that <i>executed</i> the regex (rather than the one that compiled it, where those differ). If necessary, you can use &quot;local&quot; to localize changes to these variables to a specific scope before executing a regex.</p>
<p>If a pattern does not contain a special backtracking verb that allows an argument, then $REGERROR and $REGMARK are not touched at all.</p>
<dl> 
<dt>Verbs</dt> 

</dl> <dl> 
<dt>&quot;(*PRUNE)&quot; &quot;(*PRUNE:<i>NAME</i>)&quot;</dt> 
<dd>This zero-width pattern prunes the backtracking tree at the current point when backtracked into on failure. Consider the pattern &quot;/<i>A</i> (*PRUNE) <i>B</i>/&quot;, where <i>A</i> and <i>B</i> are complex patterns. Until the &quot;(*PRUNE)&quot; verb is reached, <i>A</i> may backtrack as necessary to match. Once it is reached, matching continues in <i>B</i>, which may also backtrack as necessary; however, should B not match, then no further backtracking will take place, and the pattern will fail outright at the current starting position. <p>The following example counts all the possible matching strings in a pattern (without actually matching any of them).</p>  <pre>    'aaab' =~ /a+b?(?{print &quot;$&amp;\n&quot;; $count++})(*FAIL)/;
    print &quot;Count=$count\n&quot;;
    </pre> <p>which produces:</p>  <pre>    aaab
    aaa
    aa
    a
    aab
    aa
    a
    ab
    a
    Count=9
    </pre> <p>If we add a &quot;(*PRUNE)&quot; before the count like the following</p>  <pre>    'aaab' =~ /a+b?(*PRUNE)(?{print &quot;$&amp;\n&quot;; $count++})(*FAIL)/;
    print &quot;Count=$count\n&quot;;
    </pre> <p>we prevent backtracking and find the count of the longest matching string at each matching starting point like so:</p>  <pre>    aaab
    aab
    ab
    Count=3
    </pre> <p>Any number of &quot;(*PRUNE)&quot; assertions may be used in a pattern.</p> <p>See also &quot;(?&gt;<i>pattern</i>)&quot; and possessive quantifiers for other ways to control backtracking. In some cases, the use of &quot;(*PRUNE)&quot; can be replaced with a &quot;(?&gt;pattern)&quot; with no functional difference; however, &quot;(*PRUNE)&quot; can be used to handle cases that cannot be expressed using a &quot;(?&gt;pattern)&quot; alone.</p> </dd> 
<dt>&quot;(*SKIP)&quot; &quot;(*SKIP:<i>NAME</i>)&quot;</dt> 
<dd>This zero-width pattern is similar to &quot;(*PRUNE)&quot;, except that on failure it also signifies that whatever text that was matched leading up to the &quot;(*SKIP)&quot; pattern being executed cannot be part of <i>any</i> match of this pattern. This effectively means that the regex engine &quot;skips&quot; forward to this position on failure and tries to match again, (assuming that there is sufficient room to match). <p>The name of the &quot;(*SKIP:<i>NAME</i>)&quot; pattern has special significance. If a &quot;(*MARK:<i>NAME</i>)&quot; was encountered while matching, then it is that position which is used as the &quot;skip point&quot;. If no &quot;(*MARK)&quot; of that name was encountered, then the &quot;(*SKIP)&quot; operator has no effect. When used without a name the &quot;skip point&quot; is where the match point was when executing the &quot;(*SKIP)&quot; pattern.</p> <p>Compare the following to the examples in &quot;(*PRUNE)&quot;; note the string is twice as long:</p>  <pre> 'aaabaaab' =~ /a+b?(*SKIP)(?{print &quot;$&amp;\n&quot;; $count++})(*FAIL)/;
 print &quot;Count=$count\n&quot;;
    </pre> <p>outputs</p>  <pre>    aaab
    aaab
    Count=2
    </pre> <p>Once the 'aaab' at the start of the string has matched, and the &quot;(*SKIP)&quot; executed, the next starting point will be where the cursor was when the &quot;(*SKIP)&quot; was executed.</p> </dd> 
<dt>&quot;(*MARK:<i>NAME</i>)&quot; &quot;(*:<i>NAME</i>)&quot;</dt> 
<dd>This zero-width pattern can be used to mark the point reached in a string when a certain part of the pattern has been successfully matched. This mark may be given a name. A later &quot;(*SKIP)&quot; pattern will then skip forward to that point if backtracked into on failure. Any number of &quot;(*MARK)&quot; patterns are allowed, and the <i>NAME</i> portion may be duplicated. <p>In addition to interacting with the &quot;(*SKIP)&quot; pattern, &quot;(*MARK:<i>NAME</i>)&quot; can be used to &quot;label&quot; a pattern branch, so that after matching, the program can determine which branches of the pattern were involved in the match.</p> <p>When a match is successful, the $REGMARK variable will be set to the name of the most recently executed &quot;(*MARK:<i>NAME</i>)&quot; that was involved in the match.</p> <p>This can be used to determine which branch of a pattern was matched without using a separate capture group for each branch, which in turn can result in a performance improvement, as perl cannot optimize &quot;/(?:(x)|(y)|(z))/&quot; as efficiently as something like &quot;/(?:x(*MARK:x)|y(*MARK:y)|z(*MARK:z))/&quot;.</p> <p>When a match has failed, and unless another verb has been involved in failing the match and has provided its own name to use, the $REGERROR variable will be set to the name of the most recently executed &quot;(*MARK:<i>NAME</i>)&quot;.</p> <p>See &quot;(*SKIP)&quot; for more details.</p> <p>As a shortcut &quot;(*MARK:<i>NAME</i>)&quot; can be written &quot;(*:<i>NAME</i>)&quot;.</p> </dd> 
<dt>&quot;(*THEN)&quot; &quot;(*THEN:<i>NAME</i>)&quot;</dt> 
<dd>This is similar to the &quot;cut group&quot; operator &quot;::&quot; from Raku. Like &quot;(*PRUNE)&quot;, this verb always matches, and when backtracked into on failure, it causes the regex engine to try the next alternation in the innermost enclosing group (capturing or otherwise) that has alternations. The two branches of a &quot;(?(<i>condition</i>)<i>yes-pattern</i>|<i>no-pattern</i>)&quot; do not count as an alternation, as far as &quot;(*THEN)&quot; is concerned. <p>Its name comes from the observation that this operation combined with the alternation operator (&quot;|&quot;) can be used to create what is essentially a pattern-based if/then/else block:</p>  <pre>  ( COND (*THEN) FOO | COND2 (*THEN) BAR | COND3 (*THEN) BAZ )
    </pre> <p>Note that if this operator is used and NOT inside of an alternation then it acts exactly like the &quot;(*PRUNE)&quot; operator.</p>  <pre>  / A (*PRUNE) B /
    </pre> <p>is the same as</p>  <pre>  / A (*THEN) B /
    </pre> <p>but</p>  <pre>  / ( A (*THEN) B | C ) /
    </pre> <p>is not the same as</p>  <pre>  / ( A (*PRUNE) B | C ) /
    </pre> <p>as after matching the <i>A</i> but failing on the <i>B</i> the &quot;(*THEN)&quot; verb will backtrack and try <i>C</i>; but the &quot;(*PRUNE)&quot; verb will simply fail.</p> </dd> 
<dt>&quot;(*COMMIT)&quot; &quot;(*COMMIT:<i>arg</i>)&quot;</dt> 
<dd>This is the Raku &quot;commit pattern&quot; &quot;&lt;commit&gt;&quot; or &quot;:::&quot;. It's a zero-width pattern similar to &quot;(*SKIP)&quot;, except that when backtracked into on failure it causes the match to fail outright. No further attempts to find a valid match by advancing the start pointer will occur again. For example,  <pre> 'aaabaaab' =~ /a+b?(*COMMIT)(?{print &quot;$&amp;\n&quot;; $count++})(*FAIL)/;
 print &quot;Count=$count\n&quot;;
    </pre> <p>outputs</p>  <pre>    aaab
    Count=1
    </pre> <p>In other words, once the &quot;(*COMMIT)&quot; has been entered, and if the pattern does not match, the regex engine will not try any further matching on the rest of the string.</p> </dd> 
<dt>&quot;(*FAIL)&quot; &quot;(*F)&quot; &quot;(*FAIL:<i>arg</i>)&quot;</dt> 
<dd>This pattern matches nothing and always fails. It can be used to force the engine to backtrack. It is equivalent to &quot;(?!)&quot;, but easier to read. In fact, &quot;(?!)&quot; gets optimised into &quot;(*FAIL)&quot; internally. You can provide an argument so that if the match fails because of this &quot;FAIL&quot; directive the argument can be obtained from $REGERROR. <p>It is probably useful only when combined with &quot;(?{})&quot; or &quot;(??{})&quot;.</p> </dd> 
<dt>&quot;(*ACCEPT)&quot; &quot;(*ACCEPT:<i>arg</i>)&quot;</dt> 
<dd>This pattern matches nothing and causes the end of successful matching at the point at which the &quot;(*ACCEPT)&quot; pattern was encountered, regardless of whether there is actually more to match in the string. When inside of a nested pattern, such as recursion, or in a subpattern dynamically generated via &quot;(??{})&quot;, only the innermost pattern is ended immediately. <p>If the &quot;(*ACCEPT)&quot; is inside of capturing groups then the groups are marked as ended at the point at which the &quot;(*ACCEPT)&quot; was encountered. For instance:</p>  <pre>  'AB' =~ /(A (A|B(*ACCEPT)|C) D)(E)/x;
    </pre> <p>will match, and $1 will be &quot;AB&quot; and $2 will be &quot;B&quot;, $3 will not be set. If another branch in the inner parentheses was matched, such as in the string 'ACDE', then the &quot;D&quot; and &quot;E&quot; would have to be matched as well.</p> <p>You can provide an argument, which will be available in the var $REGMARK after the match completes.</p> </dd>
</dl>  <h3>Warning on &quot;\1&quot; Instead of $1</h3>
<p>Some people get too used to writing things like:</p>

<pre>    $pattern =~ s/(\W)/\\\1/g;
</pre>
<p>This is grandfathered (for \1 to \9) for the RHS of a substitute to avoid shocking the <b>sed</b> addicts, but it's a dirty habit to get into. That's because in PerlThink, the righthand side of an &quot;s///&quot; is a double-quoted string. &quot;\1&quot; in the usual double-quoted string means a control-A. The customary Unix meaning of &quot;\1&quot; is kludged in for &quot;s///&quot;. However, if you get into the habit of doing that, you get yourself into trouble if you then add an &quot;/e&quot; modifier.</p>

<pre>    s/(\d+)/ \1 + 1 /eg;            # causes warning under -w
</pre>
<p>Or if you try to do</p>

<pre>    s/(\d+)/\1000/;
</pre>
<p>You can't disambiguate that by saying &quot;\{1}000&quot;, whereas you can fix it with &quot;${1}000&quot;. The operation of interpolation should not be confused with the operation of matching a backreference. Certainly they mean two different things on the <i>left</i> side of the &quot;s///&quot;.</p> <h3>Repeated Patterns Matching a Zero-length Substring</h3>
<p><b>WARNING</b>: Difficult material (and prose) ahead. This section needs a rewrite.</p>
<p>Regular expressions provide a terse and powerful programming language. As with most other power tools, power comes together with the ability to wreak havoc.</p>
<p>A common abuse of this power stems from the ability to make infinite loops using regular expressions, with something as innocuous as:</p>

<pre>    'foo' =~ m{ ( o? )* }x;
</pre>
<p>The &quot;o?&quot; matches at the beginning of &quot;&quot;foo&quot;&quot;, and since the position in the string is not moved by the match, &quot;o?&quot; would match again and again because of the &quot;*&quot; quantifier. Another common way to create a similar cycle is with the looping modifier &quot;/g&quot;:</p>

<pre>    @matches = ( 'foo' =~ m{ o? }xg );
</pre>
<p>or</p>

<pre>    print &quot;match: &lt;$&amp;&gt;\n&quot; while 'foo' =~ m{ o? }xg;
</pre>
<p>or the loop implied by split().</p>
<p>However, long experience has shown that many programming tasks may be significantly simplified by using repeated subexpressions that may match zero-length substrings. Here's a simple example being:</p>

<pre>    @chars = split //, $string;           # // is not magic in split
    ($whitewashed = $string) =~ s/()/ /g; # parens avoid magic s// /
</pre>
<p>Thus Perl allows such constructs, by <i>forcefully breaking</i> <i>the infinite loop</i>. The rules for this are different for lower-level loops given by the greedy quantifiers &quot;*+{}&quot;, and for higher-level ones like the &quot;/g&quot; modifier or split() operator.</p>
<p>The lower-level loops are <i>interrupted</i> (that is, the loop is broken) when Perl detects that a repeated expression matched a zero-length substring. Thus</p>

<pre>   m{ (?: NON_ZERO_LENGTH | ZERO_LENGTH )* }x;
</pre>
<p>is made equivalent to</p>

<pre>   m{ (?: NON_ZERO_LENGTH )* (?: ZERO_LENGTH )? }x;
</pre>
<p>For example, this program</p>

<pre>   #!perl -l
   &quot;aaaaab&quot; =~ /
     (?:
        a                 # non-zero
        |                 # or
       (?{print &quot;hello&quot;}) # print hello whenever this
                          #    branch is tried
       (?=(b))            # zero-width assertion
     )*  # any number of times
    /x;
   print $&amp;;
   print $1;
</pre>
<p>prints</p>

<pre>   hello
   aaaaa
   b
</pre>
<p>Notice that &quot;hello&quot; is only printed once, as when Perl sees that the sixth iteration of the outermost &quot;(?:)*&quot; matches a zero-length string, it stops the &quot;*&quot;.</p>
<p>The higher-level loops preserve an additional state between iterations: whether the last match was zero-length. To break the loop, the following match after a zero-length match is prohibited to have a length of zero. This prohibition interacts with backtracking (see &quot;Backtracking&quot;), and so the <i>second best</i> match is chosen if the <i>best</i> match is of zero length.</p>
<p>For example:</p>

<pre>    $_ = 'bar';
    s/\w??/&lt;$&amp;&gt;/g;
</pre>
<p>results in &quot;&lt;&gt;&lt;b&gt;&lt;&gt;&lt;a&gt;&lt;&gt;&lt;r&gt;&lt;&gt;&quot;. At each position of the string the best match given by non-greedy &quot;??&quot; is the zero-length match, and the <i>second</i> <i>best</i> match is what is matched by &quot;\w&quot;. Thus zero-length matches alternate with one-character-long matches.</p>
<p>Similarly, for repeated &quot;m/()/g&quot; the second-best match is the match at the position one notch further in the string.</p>
<p>The additional state of being <i>matched with zero-length</i> is associated with the matched string, and is reset by each assignment to pos(). Zero-length matches at the end of the previous match are ignored during &quot;split&quot;.</p> <h3>Combining RE Pieces</h3>
<p>Each of the elementary pieces of regular expressions which were described before (such as &quot;ab&quot; or &quot;\Z&quot;) could match at most one substring at the given position of the input string. However, in a typical regular expression these elementary pieces are combined into more complicated patterns using combining operators &quot;ST&quot;, &quot;S|T&quot;, &quot;S*&quot; <i>etc</i>. (in these examples &quot;S&quot; and &quot;T&quot; are regular subexpressions).</p>
<p>Such combinations can include alternatives, leading to a problem of choice: if we match a regular expression &quot;a|ab&quot; against &quot;abc&quot;, will it match substring &quot;a&quot; or &quot;ab&quot;? One way to describe which substring is actually matched is the concept of backtracking (see &quot;Backtracking&quot;). However, this description is too low-level and makes you think in terms of a particular implementation.</p>
<p>Another description starts with notions of &quot;better&quot;/&quot;worse&quot;. All the substrings which may be matched by the given regular expression can be sorted from the &quot;best&quot; match to the &quot;worst&quot; match, and it is the &quot;best&quot; match which is chosen. This substitutes the question of &quot;what is chosen?&quot; by the question of &quot;which matches are better, and which are worse?&quot;.</p>
<p>Again, for elementary pieces there is no such question, since at most one match at a given position is possible. This section describes the notion of better/worse for combining operators. In the description below &quot;S&quot; and &quot;T&quot; are regular subexpressions.</p>
<dl> 
<dt>&quot;ST&quot;</dt> 
<dd>Consider two possible matches, &quot;AB&quot; and &quot;A'B'&quot;, &quot;A&quot; and &quot;A'&quot; are substrings which can be matched by &quot;S&quot;, &quot;B&quot; and &quot;B'&quot; are substrings which can be matched by &quot;T&quot;. <p>If &quot;A&quot; is a better match for &quot;S&quot; than &quot;A'&quot;, &quot;AB&quot; is a better match than &quot;A'B'&quot;.</p> <p>If &quot;A&quot; and &quot;A'&quot; coincide: &quot;AB&quot; is a better match than &quot;AB'&quot; if &quot;B&quot; is a better match for &quot;T&quot; than &quot;B'&quot;.</p> </dd> 
<dt>&quot;S|T&quot;</dt> 
<dd>When &quot;S&quot; can match, it is a better match than when only &quot;T&quot; can match. <p>Ordering of two matches for &quot;S&quot; is the same as for &quot;S&quot;. Similar for two matches for &quot;T&quot;.</p> </dd> 
<dt>&quot;S{REPEAT_COUNT}&quot;</dt> 
<dd>Matches as &quot;SSS...S&quot; (repeated as many times as necessary).</dd> 
<dt>&quot;S{min,max}&quot;</dt> 
<dd>Matches as &quot;S{max}|S{max-1}|...|S{min+1}|S{min}&quot;.</dd> 
<dt>&quot;S{min,max}?&quot;</dt> 
<dd>Matches as &quot;S{min}|S{min+1}|...|S{max-1}|S{max}&quot;.</dd> 
<dt>&quot;S?&quot;, &quot;S*&quot;, &quot;S+&quot;</dt> 
<dd>Same as &quot;S{0,1}&quot;, &quot;S{0,BIG_NUMBER}&quot;, &quot;S{1,BIG_NUMBER}&quot; respectively.</dd> 
<dt>&quot;S??&quot;, &quot;S*?&quot;, &quot;S+?&quot;</dt> 
<dd>Same as &quot;S{0,1}?&quot;, &quot;S{0,BIG_NUMBER}?&quot;, &quot;S{1,BIG_NUMBER}?&quot; respectively.</dd> 
<dt>&quot;(?&gt;S)&quot;</dt> 
<dd>Matches the best match for &quot;S&quot; and only that.</dd> 
<dt>&quot;(?=S)&quot;, &quot;(?&lt;=S)&quot;</dt> 
<dd>Only the best match for &quot;S&quot; is considered. (This is important only if &quot;S&quot; has capturing parentheses, and backreferences are used somewhere else in the whole regular expression.)</dd> 
<dt>&quot;(?!S)&quot;, &quot;(?&lt;!S)&quot;</dt> 
<dd>For this grouping operator there is no need to describe the ordering, since only whether or not &quot;S&quot; can match is important.</dd> 
<dt>&quot;(??{ <i>EXPR</i> })&quot;, &quot;(?<i>PARNO</i>)&quot;</dt> 
<dd>The ordering is the same as for the regular expression which is the result of <i>EXPR</i>, or the pattern contained by capture group <i>PARNO</i>.</dd> 
<dt>&quot;(?(<i>condition</i>)<i>yes-pattern</i>|<i>no-pattern</i>)&quot;</dt> 
<dd>Recall that which of <i>yes-pattern</i> or <i>no-pattern</i> actually matches is already determined. The ordering of the matches is the same as for the chosen subexpression.</dd>
</dl>
<p>The above recipes describe the ordering of matches <i>at a given position</i>. One more rule is needed to understand how a match is determined for the whole regular expression: a match at an earlier position is always better than a match at a later position.</p> <h3>Creating Custom RE Engines</h3>
<p>As of Perl 5.10.0, one can create custom regular expression engines. This is not for the faint of heart, as they have to plug in at the C level. See perlreapi for more details.</p>
<p>As an alternative, overloaded constants (see overload) provide a simple way to extend the functionality of the RE engine, by substituting one pattern for another.</p>
<p>Suppose that we want to enable a new RE escape-sequence &quot;\Y|&quot; which matches at a boundary between whitespace characters and non-whitespace characters. Note that &quot;(?=\S)(?&lt;!\S)|(?!\S)(?&lt;=\S)&quot; matches exactly at these positions, so we want to have each &quot;\Y|&quot; in the place of the more complicated version. We can create a module &quot;customre&quot; to do this:</p>

<pre>    package customre;
    use overload;
    sub import {
      shift;
      die &quot;No argument to customre::import allowed&quot; if @_;
      overload::constant 'qr' =&gt; \&amp;convert;
    }
    sub invalid { die &quot;/$_[0]/: invalid escape '\\$_[1]'&quot;}
    # We must also take care of not escaping the legitimate \\Y|
    # sequence, hence the presence of '\\' in the conversion rules.
    my %rules = ( '\\' =&gt; '\\\\',
                  'Y|' =&gt; qr/(?=\S)(?&lt;!\S)|(?!\S)(?&lt;=\S)/ );
    sub convert {
      my $re = shift;
      $re =~ s{
                \\ ( \\ | Y . )
              }
              { $rules{$1} or invalid($re,$1) }sgex;
      return $re;
    }
</pre>
<p>Now &quot;use customre&quot; enables the new escape in constant regular expressions, <i>i.e.</i>, those without any runtime variable interpolations. As documented in overload, this conversion will work only over literal parts of regular expressions. For &quot;\Y|$re\Y|&quot; the variable part of this regular expression needs to be converted explicitly (but only if the special meaning of &quot;\Y|&quot; should be enabled inside $re):</p>

<pre>    use customre;
    $re = &lt;&gt;;
    chomp $re;
    $re = customre::convert $re;
    /\Y|$re\Y|/;
</pre> <h3>Embedded Code Execution Frequency</h3>
<p>The exact rules for how often &quot;(?{})&quot; and &quot;(??{})&quot; are executed in a pattern are unspecified, and this is even more true of &quot;(*{})&quot;. In the case of a successful match you can assume that they DWIM and will be executed in left to right order the appropriate number of times in the accepting path of the pattern as would any other meta-pattern. How non- accepting pathways and match failures affect the number of times a pattern is executed is specifically unspecified and may vary depending on what optimizations can be applied to the pattern and is likely to change from version to version.</p>
<p>For instance in</p>

<pre>  &quot;aaabcdeeeee&quot;=~/a(?{print &quot;a&quot;})b(?{print &quot;b&quot;})cde/;
</pre>
<p>the exact number of times &quot;a&quot; or &quot;b&quot; are printed out is unspecified for failure, but you may assume they will be printed at least once during a successful match, additionally you may assume that if &quot;b&quot; is printed, it will be preceded by at least one &quot;a&quot;.</p>
<p>In the case of branching constructs like the following:</p>

<pre>  /a(b|(?{ print &quot;a&quot; }))c(?{ print &quot;c&quot; })/;
</pre>
<p>you can assume that the input &quot;ac&quot; will output &quot;ac&quot;, and that &quot;abc&quot; will output only &quot;c&quot;.</p>
<p>When embedded code is quantified, successful matches will call the code once for each matched iteration of the quantifier. For example:</p>

<pre>  &quot;good&quot; =~ /g(?:o(?{print &quot;o&quot;}))*d/;
</pre>
<p>will output &quot;o&quot; twice.</p>
<p>For historical and consistency reasons the use of normal code blocks anywhere in a pattern will disable certain optimisations. As of 5.37.7 you can use an &quot;optimistic&quot; codeblock, &quot;(*{ ... })&quot; as a replacement for &quot;(?{ ... })&quot;, if you do *not* wish to disable these optimisations. This may result in the code block being called less often than it might have been had they not been optimistic.</p> <h3>PCRE/Python Support</h3>
<p>As of Perl 5.10.0, Perl supports several Python/PCRE-specific extensions to the regex syntax. While Perl programmers are encouraged to use the Perl-specific syntax, the following are also accepted:</p>
<dl> 
<dt>&quot;(?P&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot;</dt> 
<dd>Define a named capture group. Equivalent to &quot;(?&lt;<i>NAME</i>&gt;<i>pattern</i>)&quot;.</dd> 
<dt>&quot;(?P=<i>NAME</i>)&quot;</dt> 
<dd>Backreference to a named capture group. Equivalent to &quot;\g{<i>NAME</i>}&quot;.</dd> 
<dt>&quot;(?P&gt;<i>NAME</i>)&quot;</dt> 
<dd>Subroutine call to a named capture group. Equivalent to &quot;(?&amp;<i>NAME</i>)&quot;.</dd>
</dl> <h3>Quoting metacharacters</h3>
<p>This section has been replaced by &quot;Quoting (escaping) metacharacters&quot;.</p> <h2>BUGS</h2>
<p>There are a number of issues with regard to case-insensitive matching in Unicode rules. See &quot;i&quot; under &quot;Modifiers&quot; above.</p>
<p>This document varies from difficult to understand to completely and utterly opaque. The wandering prose riddled with jargon is hard to fathom in several places.</p>
<p>This document needs a rewrite that separates the tutorial content from the reference content.</p> <h2>SEE ALSO</h2>
<p>The syntax of patterns used in Perl pattern matching evolved from those supplied in the Bell Labs Research Unix 8th Edition (Version 8) regex routines. (The code is actually derived (distantly) from Henry Spencer's freely redistributable reimplementation of those V8 routines.)</p>
<p>perlrequick.</p>
<p>perlretut.</p>
<p>&quot;Regexp Quote-Like Operators&quot; in perlop.</p>
<p>&quot;Gory details of parsing quoted constructs&quot; in perlop.</p>
<p>perlfaq6.</p>
<p>&quot;pos&quot; in perlfunc.</p>
<p>perllocale.</p>
<p>perlebcdic.</p>
<p><i>Mastering Regular Expressions</i> by Jeffrey Friedl, published by O'Reilly and Associates.</p>
