---

title: "perlrequick(1)"
name: "perlrequick"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlrequick/"
description: "perlrequick – Perl regular expressions quick start"
---

<p>perlrequick – Perl regular expressions quick start</p> <h2>DESCRIPTION</h2>
<p>This page covers the very basics of understanding, creating and using regular expressions ('regexes') in Perl.</p> <h2>The Guide</h2>
<p>This page assumes you already know things, like what a &quot;pattern&quot; is, and the basic syntax of using them. If you don't, see perlretut.</p> <h3>Simple word matching</h3>
<p>The simplest regex is simply a word, or more generally, a string of characters. A regex consisting of a word matches any string that contains that word:</p>

<pre>    &quot;Hello World&quot; =~ /World/;  # matches
</pre>
<p>In this statement, &quot;World&quot; is a regex and the &quot;//&quot; enclosing &quot;/World/&quot; tells Perl to search a string for a match. The operator &quot;=~&quot; associates the string with the regex match and produces a true value if the regex matched, or false if the regex did not match. In our case, &quot;World&quot; matches the second word in &quot;Hello World&quot;, so the expression is true. This idea has several variations.</p>
<p>Expressions like this are useful in conditionals:</p>

<pre>    print &quot;It matches\n&quot; if &quot;Hello World&quot; =~ /World/;
</pre>
<p>The sense of the match can be reversed by using &quot;!~&quot; operator:</p>

<pre>    print &quot;It doesn't match\n&quot; if &quot;Hello World&quot; !~ /World/;
</pre>
<p>The literal string in the regex can be replaced by a variable:</p>

<pre>    $greeting = &quot;World&quot;;
    print &quot;It matches\n&quot; if &quot;Hello World&quot; =~ /$greeting/;
</pre>
<p>If you're matching against $_, the &quot;$_ =~&quot; part can be omitted:</p>

<pre>    $_ = &quot;Hello World&quot;;
    print &quot;It matches\n&quot; if /World/;
</pre>
<p>Finally, the &quot;//&quot; default delimiters for a match can be changed to arbitrary delimiters by putting an 'm' out front:</p>

<pre>    &quot;Hello World&quot; =~ m!World!;   # matches, delimited by '!'
    &quot;Hello World&quot; =~ m{World};   # matches, note the matching '{}'
    &quot;/usr/bin/perl&quot; =~ m&quot;/perl&quot;; # matches after '/usr/bin',
                                 # '/' becomes an ordinary char
</pre>
<p>Regexes must match a part of the string <i>exactly</i> in order for the statement to be true:</p>

<pre>    &quot;Hello World&quot; =~ /world/;  # doesn't match, case sensitive
    &quot;Hello World&quot; =~ /o W/;    # matches, ' ' is an ordinary char
    &quot;Hello World&quot; =~ /World /; # doesn't match, no ' ' at end
</pre>
<p>Perl will always match at the earliest possible point in the string:</p>

<pre>    &quot;Hello World&quot; =~ /o/;       # matches 'o' in 'Hello'
    &quot;That hat is red&quot; =~ /hat/; # matches 'hat' in 'That'
</pre>
<p>Not all characters can be used 'as is' in a match. Some characters, called <b>metacharacters</b>, are considered special, and reserved for use in regex notation. The metacharacters are</p>

<pre>    {}[]()^$.|*+?\
</pre>
<p>A metacharacter can be matched literally by putting a backslash before it:</p>

<pre>    &quot;2+2=4&quot; =~ /2+2/;    # doesn't match, + is a metacharacter
    &quot;2+2=4&quot; =~ /2\+2/;   # matches, \+ is treated like an ordinary +
    'C:\WIN32' =~ /C:\\WIN/;                       # matches
    &quot;/usr/bin/perl&quot; =~ /\/usr\/bin\/perl/;  # matches
</pre>
<p>In the last regex, the forward slash '/' is also backslashed, because it is used to delimit the regex.</p>
<p>Most of the metacharacters aren't always special, and other characters (such as the ones delimiting the pattern) become special under various circumstances. This can be confusing and lead to unexpected results. &quot;use re 'strict'&quot; can notify you of potential pitfalls.</p>
<p>Non-printable ASCII characters are represented by <b>escape sequences</b>. Common examples are &quot;\t&quot; for a tab, &quot;\n&quot; for a newline, and &quot;\r&quot; for a carriage return. Arbitrary bytes are represented by octal escape sequences, e.g., &quot;\033&quot;, or hexadecimal escape sequences, e.g., &quot;\x1B&quot;:</p>

<pre>    &quot;1000\t2000&quot; =~ m(0\t2)  # matches
    &quot;cat&quot; =~ /\143\x61\x74/  # matches in ASCII, but
                             # a weird way to spell cat
</pre>
<p>Regexes are treated mostly as double-quoted strings, so variable substitution works:</p>

<pre>    $foo = 'house';
    'cathouse' =~ /cat$foo/;   # matches
    'housecat' =~ /${foo}cat/; # matches
</pre>
<p>With all of the regexes above, if the regex matched anywhere in the string, it was considered a match. To specify <i>where</i> it should match, we would use the <b>anchor</b> metacharacters &quot;^&quot; and &quot;$&quot;. The anchor &quot;^&quot; means match at the beginning of the string and the anchor &quot;$&quot; means match at the end of the string, or before a newline at the end of the string. Some examples:</p>

<pre>    &quot;housekeeper&quot; =~ /keeper/;         # matches
    &quot;housekeeper&quot; =~ /^keeper/;        # doesn't match
    &quot;housekeeper&quot; =~ /keeper$/;        # matches
    &quot;housekeeper\n&quot; =~ /keeper$/;      # matches
    &quot;housekeeper&quot; =~ /^housekeeper$/;  # matches
</pre> <h3>Using character classes</h3>
<p>A <b>character class</b> allows a set of possible characters, rather than just a single character, to match at a particular point in a regex. There are a number of different types of character classes, but usually when people use this term, they are referring to the type described in this section, which are technically called &quot;Bracketed character classes&quot;, because they are denoted by brackets &quot;[...]&quot;, with the set of characters to be possibly matched inside. But we'll drop the &quot;bracketed&quot; below to correspond with common usage. Here are some examples of (bracketed) character classes:</p>

<pre>    /cat/;            # matches 'cat'
    /[bcr]at/;        # matches 'bat', 'cat', or 'rat'
    &quot;abc&quot; =~ /[cab]/; # matches 'a'
</pre>
<p>In the last statement, even though 'c' is the first character in the class, the earliest point at which the regex can match is 'a'.</p>

<pre>    /[yY][eE][sS]/; # match 'yes' in a case-insensitive way
                    # 'yes', 'Yes', 'YES', etc.
    /yes/i;         # also match 'yes' in a case-insensitive way
</pre>
<p>The last example shows a match with an 'i' <b>modifier</b>, which makes the match case-insensitive.</p>
<p>Character classes also have ordinary and special characters, but the sets of ordinary and special characters inside a character class are different than those outside a character class. The special characters for a character class are &quot;-]\^$&quot; and are matched using an escape:</p>

<pre>   /[\]c]def/; # matches ']def' or 'cdef'
   $x = 'bcr';
   /[$x]at/;   # matches 'bat, 'cat', or 'rat'
   /[\$x]at/;  # matches '$at' or 'xat'
   /[\\$x]at/; # matches '\at', 'bat, 'cat', or 'rat'
</pre>
<p>The special character '-' acts as a range operator within character classes, so that the unwieldy &quot;[0123456789]&quot; and &quot;[abc...xyz]&quot; become the svelte &quot;[0-9]&quot; and &quot;[a-z]&quot;:</p>

<pre>    /item[0-9]/;  # matches 'item0' or ... or 'item9'
    /[0-9a-fA-F]/;  # matches a hexadecimal digit
</pre>
<p>If '-' is the first or last character in a character class, it is treated as an ordinary character.</p>
<p>The special character &quot;^&quot; in the first position of a character class denotes a <b>negated character class</b>, which matches any character but those in the brackets. Both &quot;[...]&quot; and &quot;[^...]&quot; must match a character, or the match fails. Then</p>

<pre>    /[^a]at/;  # doesn't match 'aat' or 'at', but matches
               # all other 'bat', 'cat, '0at', '%at', etc.
    /[^0-9]/;  # matches a non-numeric character
    /[a^]at/;  # matches 'aat' or '^at'; here '^' is ordinary
</pre>
<p>Perl has several abbreviations for common character classes. (These definitions are those that Perl uses in ASCII-safe mode with the &quot;/a&quot; modifier. Otherwise they could match many more non-ASCII Unicode characters as well. See &quot;Backslash sequences&quot; in perlrecharclass for details.)</p>
<ul> <li>\d is a digit and represents  <pre>    [0-9]
    </pre> </li> <li>\s is a whitespace character and represents  <pre>    [\ \t\r\n\f]
    </pre> </li> <li>\w is a word character (alphanumeric or _) and represents  <pre>    [0-9a-zA-Z_]
    </pre> </li> <li>\D is a negated \d; it represents any character but a digit  <pre>    [^0-9]
    </pre> </li> <li>\S is a negated \s; it represents any non-whitespace character  <pre>    [^\s]
    </pre> </li> <li>\W is a negated \w; it represents any non-word character  <pre>    [^\w]
    </pre> </li> <li>The period '.' matches any character but &quot;\n&quot;</li>
</ul>
<p>The &quot;\d\s\w\D\S\W&quot; abbreviations can be used both inside and outside of character classes. Here are some in use:</p>

<pre>    /\d\d:\d\d:\d\d/; # matches a hh:mm:ss time format
    /[\d\s]/;         # matches any digit or whitespace character
    /\w\W\w/;         # matches a word char, followed by a
                      # non-word char, followed by a word char
    /..rt/;           # matches any two chars, followed by 'rt'
    /end\./;          # matches 'end.'
    /end[.]/;         # same thing, matches 'end.'
</pre>
<p>The <b>word anchor</b>  &quot;\b&quot; matches a boundary between a word character and a non-word character &quot;\w\W&quot; or &quot;\W\w&quot;:</p>

<pre>    $x = &quot;Housecat catenates house and cat&quot;;
    $x =~ /\bcat/;  # matches cat in 'catenates'
    $x =~ /cat\b/;  # matches cat in 'housecat'
    $x =~ /\bcat\b/;  # matches 'cat' at end of string
</pre>
<p>In the last example, the end of the string is considered a word boundary.</p>
<p>For natural language processing (so that, for example, apostrophes are included in words), use instead &quot;\b{wb}&quot;</p>

<pre>    &quot;don't&quot; =~ / .+? \b{wb} /x;  # matches the whole string
</pre> <h3>Matching this or that</h3>
<p>We can match different character strings with the <b>alternation</b> metacharacter '|'. To match &quot;dog&quot; or &quot;cat&quot;, we form the regex &quot;dog|cat&quot;. As before, Perl will try to match the regex at the earliest possible point in the string. At each character position, Perl will first try to match the first alternative, &quot;dog&quot;. If &quot;dog&quot; doesn't match, Perl will then try the next alternative, &quot;cat&quot;. If &quot;cat&quot; doesn't match either, then the match fails and Perl moves to the next position in the string. Some examples:</p>

<pre>    &quot;cats and dogs&quot; =~ /cat|dog|bird/;  # matches &quot;cat&quot;
    &quot;cats and dogs&quot; =~ /dog|cat|bird/;  # matches &quot;cat&quot;
</pre>
<p>Even though &quot;dog&quot; is the first alternative in the second regex, &quot;cat&quot; is able to match earlier in the string.</p>

<pre>    &quot;cats&quot;          =~ /c|ca|cat|cats/; # matches &quot;c&quot;
    &quot;cats&quot;          =~ /cats|cat|ca|c/; # matches &quot;cats&quot;
</pre>
<p>At a given character position, the first alternative that allows the regex match to succeed will be the one that matches. Here, all the alternatives match at the first string position, so the first matches.</p> <h3>Grouping things and hierarchical matching</h3>
<p>The <b>grouping</b> metacharacters &quot;()&quot; allow a part of a regex to be treated as a single unit. Parts of a regex are grouped by enclosing them in parentheses. The regex house(cat|keeper) means match &quot;house&quot; followed by either &quot;cat&quot; or &quot;keeper&quot;. Some more examples are</p>

<pre>    /(a|b)b/;    # matches 'ab' or 'bb'
    /(^a|b)c/;   # matches 'ac' at start of string or 'bc' anywhere
    /house(cat|)/;  # matches either 'housecat' or 'house'
    /house(cat(s|)|)/;  # matches either 'housecats' or 'housecat' or
                        # 'house'.  Note groups can be nested.
    &quot;20&quot; =~ /(19|20|)\d\d/;  # matches the null alternative '()\d\d',
                             # because '20\d\d' can't match
</pre> <h3>Extracting matches</h3>
<p>The grouping metacharacters &quot;()&quot; also allow the extraction of the parts of a string that matched. For each grouping, the part that matched inside goes into the special variables $1, $2, etc. They can be used just as ordinary variables:</p>

<pre>    # extract hours, minutes, seconds
    $time =~ /(\d\d):(\d\d):(\d\d)/;  # match hh:mm:ss format
    $hours = $1;
    $minutes = $2;
    $seconds = $3;
</pre>
<p>In list context, a match &quot;/regex/&quot; with groupings will return the list of matched values &quot;($1,$2,...)&quot;. So we could rewrite it as</p>

<pre>    ($hours, $minutes, $second) = ($time =~ /(\d\d):(\d\d):(\d\d)/);
</pre>
<p>If the groupings in a regex are nested, $1 gets the group with the leftmost opening parenthesis, $2 the next opening parenthesis, etc. For example, here is a complex regex and the matching variables indicated below it:</p>

<pre>    /(ab(cd|ef)((gi)|j))/;
     1  2      34
</pre>
<p>Associated with the matching variables $1, $2, ... are the <b>backreferences</b> &quot;\g1&quot;, &quot;\g2&quot;, ... Backreferences are matching variables that can be used <i>inside</i> a regex:</p>

<pre>    /(\w\w\w)\s\g1/; # find sequences like 'the the' in string
</pre>
<p>$1, $2, ... should only be used outside of a regex, and &quot;\g1&quot;, &quot;\g2&quot;, ... only inside a regex.</p> <h3>Matching repetitions</h3>
<p>The <b>quantifier</b> metacharacters &quot;?&quot;, &quot;*&quot;, &quot;+&quot;, and &quot;{}&quot; allow us to determine the number of repeats of a portion of a regex we consider to be a match. Quantifiers are put immediately after the character, character class, or grouping that we want to specify. They have the following meanings:</p>
<ul> <li>&quot;a?&quot; = match 'a' 1 or 0 times</li> <li>&quot;a*&quot; = match 'a' 0 or more times, i.e., any number of times</li> <li>&quot;a+&quot; = match 'a' 1 or more times, i.e., at least once</li> <li>&quot;a{n,m}&quot; = match at least &quot;n&quot; times, but not more than &quot;m&quot; times.</li> <li>&quot;a{n,}&quot; = match at least &quot;n&quot; or more times</li> <li>&quot;a{,n}&quot; = match &quot;n&quot; times or fewer (Added in v5.34)</li> <li>&quot;a{n}&quot; = match exactly &quot;n&quot; times</li>
</ul>
<p>Here are some examples:</p>

<pre>    /[a-z]+\s+\d*/;  # match a lowercase word, at least some space, and
                     # any number of digits
    /(\w+)\s+\g1/;    # match doubled words of arbitrary length
    $year =~ /^\d{2,4}$/;  # make sure year is at least 2 but not more
                           # than 4 digits
    $year =~ /^\d{ 4 }$|^\d{2}$/; # better match; throw out 3 digit dates
</pre>
<p>These quantifiers will try to match as much of the string as possible, while still allowing the regex to match. So we have</p>

<pre>    $x = 'the cat in the hat';
    $x =~ /^(.*)(at)(.*)$/; # matches,
                            # $1 = 'the cat in the h'
                            # $2 = 'at'
                            # $3 = ''   (0 matches)
</pre>
<p>The first quantifier &quot;.*&quot; grabs as much of the string as possible while still having the regex match. The second quantifier &quot;.*&quot; has no string left to it, so it matches 0 times.</p> <h3>More matching</h3>
<p>There are a few more things you might want to know about matching operators. The global modifier &quot;/g&quot; allows the matching operator to match within a string as many times as possible. In scalar context, successive matches against a string will have &quot;/g&quot; jump from match to match, keeping track of position in the string as it goes along. You can get or set the position with the pos() function. For example,</p>

<pre>    $x = &quot;cat dog house&quot;; # 3 words
    while ($x =~ /(\w+)/g) {
        print &quot;Word is $1, ends at position &quot;, pos $x, &quot;\n&quot;;
    }
</pre>
<p>prints</p>

<pre>    Word is cat, ends at position 3
    Word is dog, ends at position 7
    Word is house, ends at position 13
</pre>
<p>A failed match or changing the target string resets the position. If you don't want the position reset after failure to match, add the &quot;/c&quot;, as in &quot;/regex/gc&quot;.</p>
<p>In list context, &quot;/g&quot; returns a list of matched groupings, or if there are no groupings, a list of matches to the whole regex. So</p>

<pre>    @words = ($x =~ /(\w+)/g);  # matches,
                                # $word[0] = 'cat'
                                # $word[1] = 'dog'
                                # $word[2] = 'house'
</pre> <h3>Search and replace</h3>
<p>Search and replace is performed using &quot;s/regex/replacement/modifiers&quot;. The &quot;replacement&quot; is a Perl double-quoted string that replaces in the string whatever is matched with the &quot;regex&quot;. The operator &quot;=~&quot; is also used here to associate a string with &quot;s///&quot;. If matching against $_, the &quot;$_ =~&quot; can be dropped. If there is a match, &quot;s///&quot; returns the number of substitutions made; otherwise it returns false. Here are a few examples:</p>

<pre>    $x = &quot;Time to feed the cat!&quot;;
    $x =~ s/cat/hacker/;   # $x contains &quot;Time to feed the hacker!&quot;
    $y = &quot;'quoted words'&quot;;
    $y =~ s/^'(.*)'$/$1/;  # strip single quotes,
                           # $y contains &quot;quoted words&quot;
</pre>
<p>With the &quot;s///&quot; operator, the matched variables $1, $2, etc. are immediately available for use in the replacement expression. With the global modifier, &quot;s///g&quot; will search and replace all occurrences of the regex in the string:</p>

<pre>    $x = &quot;I batted 4 for 4&quot;;
    $x =~ s/4/four/;   # $x contains &quot;I batted four for 4&quot;
    $x = &quot;I batted 4 for 4&quot;;
    $x =~ s/4/four/g;  # $x contains &quot;I batted four for four&quot;
</pre>
<p>The non-destructive modifier &quot;s///r&quot; causes the result of the substitution to be returned instead of modifying $_ (or whatever variable the substitute was bound to with &quot;=~&quot;):</p>

<pre>    $x = &quot;I like dogs.&quot;;
    $y = $x =~ s/dogs/cats/r;
    print &quot;$x $y\n&quot;; # prints &quot;I like dogs. I like cats.&quot;
    $x = &quot;Cats are great.&quot;;
    print $x =~ s/Cats/Dogs/r =~ s/Dogs/Frogs/r =~
        s/Frogs/Hedgehogs/r, &quot;\n&quot;;
    # prints &quot;Hedgehogs are great.&quot;
    @foo = map { s/[a-z]/X/r } qw(a b c 1 2 3);
    # @foo is now qw(X X X 1 2 3)
</pre>
<p>The evaluation modifier &quot;s///e&quot; wraps an &quot;eval{...}&quot; around the replacement string and the evaluated result is substituted for the matched substring. Some examples:</p>

<pre>    # reverse all the words in a string
    $x = &quot;the cat in the hat&quot;;
    $x =~ s/(\w+)/reverse $1/ge;   # $x contains &quot;eht tac ni eht tah&quot;
    # convert percentage to decimal
    $x = &quot;A 39% hit rate&quot;;
    $x =~ s!(\d+)%!$1/100!e;       # $x contains &quot;A 0.39 hit rate&quot;
</pre>
<p>The last example shows that &quot;s///&quot; can use other delimiters, such as &quot;s!!!&quot; and &quot;s{}{}&quot;, and even &quot;s{}//&quot;. If single quotes are used &quot;s'''&quot;, then the regex and replacement are treated as single-quoted strings.</p> <h3>The split operator</h3>
<p>&quot;split /regex/, string&quot; splits &quot;string&quot; into a list of substrings and returns that list. The regex determines the character sequence that &quot;string&quot; is split with respect to. For example, to split a string into words, use</p>

<pre>    $x = &quot;Calvin and Hobbes&quot;;
    @word = split /\s+/, $x;  # $word[0] = 'Calvin'
                              # $word[1] = 'and'
                              # $word[2] = 'Hobbes'
</pre>
<p>To extract a comma-delimited list of numbers, use</p>

<pre>    $x = &quot;1.618,2.718,   3.142&quot;;
    @const = split /,\s*/, $x;  # $const[0] = '1.618'
                                # $const[1] = '2.718'
                                # $const[2] = '3.142'
</pre>
<p>If the empty regex &quot;//&quot; is used, the string is split into individual characters. If the regex has groupings, then the list produced contains the matched substrings from the groupings as well:</p>

<pre>    $x = &quot;/usr/bin&quot;;
    @parts = split m!(/)!, $x;  # $parts[0] = ''
                                # $parts[1] = '/'
                                # $parts[2] = 'usr'
                                # $parts[3] = '/'
                                # $parts[4] = 'bin'
</pre>
<p>Since the first character of $x matched the regex, &quot;split&quot; prepended an empty initial element to the list.</p> <h3>&quot;use re 'strict'&quot;</h3>
<p>New in v5.22, this applies stricter rules than otherwise when compiling regular expression patterns. It can find things that, while legal, may not be what you intended.</p>
<p>See 'strict' in re.</p> <h2>BUGS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>This is just a quick start guide. For a more in-depth tutorial on regexes, see perlretut and for the reference page, see perlre.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Copyright (c) 2000 Mark Kvale All rights reserved.</p>
<p>This document may be distributed under the same terms as Perl itself.</p> <h3>Acknowledgments</h3>
<p>The author would like to thank Mark-Jason Dominus, Tom Christiansen, Ilya Zakharevich, Brad Hughes, and Mike Giroux for all their helpful comments.</p>
