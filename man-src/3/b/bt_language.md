---
title: "bt_language(3)"
name: "bt_language"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bt_language/"
description: "bt_language – the BibTeX data language, as recognized by btparse"
---

<p>bt_language – the BibTeX data language, as recognized by btparse</p> <h2>SYNOPSIS</h2>
<pre><code>   # Lexical grammar, mode 1: top-level
   AT                    \@
   NEWLINE               \n
   COMMENT               \%~[\n]*\n
   WHITESPACE            [\ \r\t]+
   JUNK                  ~[\@\n\ \r\t]+
   # Lexical grammar, mode 2: in-entry
   NEWLINE               \n
   COMMENT               \%~[\n]*\n
   WHITESPACE            [\ \r\t]+
   NUMBER                [0-9]+
   NAME                  [a-z0-9\!\$\&amp;\*\+\-\.\/\:\;\&lt;\&gt;\?\[\]\^\_\`\|]+
   LBRACE                \{
   RBRACE                \}
   LPAREN                \(
   RPAREN                \)
   EQUALS                =
   HASH                  \#
   COMMA                 ,
   QUOTE                 \"
   # Lexical grammar, mode 3: strings
   # (very hairy -- see text)
   # Syntactic grammar:
   bibfile : ( entry )*
   entry : AT NAME body
   body : STRING                    # for comment entries
        | ENTRY_OPEN contents ENTRY_CLOSE
   contents : ( NAME | NUMBER ) COMMA fields   # for regular entries
            | fields                # for macro definition entries
            | value                 # for preamble entries
   fields : field { COMMA fields }
          | 
   field : NAME EQUALS value
   value : simple_value ( HASH simple_value )*
   simple_value : STRING
                | NUMBER
                | NAME</code></pre><h2>DESCRIPTION</h2>
<p>One of the problems with BibTeX is that there is no formal specification of the language. This means that users exploring the arcane corners of the language are largely on their own, and programmers implementing their own parsers are completely on their own---except for observing the behaviour of the original implementation.</p>
<p>Other parser implementors (Nelson Beebe of &quot;bibclean&quot; fame, in particular) have taken the trouble to explain the language accepted by their parser, and in that spirit the following is presented.</p>
<p>If you are unfamiliar with the arcana of regular and context-free languages, you will not have any easy time understanding this. This is <i>not</i> an introduction to the BibTeX language; any LaTeX book would be more suitable for learning the data language itself.</p> <h2>LEXICAL GRAMMAR</h2>
<p>The lexical scanner has three distinct modes: top-level, in-entry, and string. Roughly speaking, top-level is the initial mode; we enter in-entry mode on seeing an &quot;@&quot; at top-level; and on seeing the &quot;}&quot; or &quot;)&quot; that ends the entry, we return to top-level. We enter string mode on seeing a &quot;&quot;&quot; or non-entry-delimiting &quot;{&quot; from in-entry mode. Note that the lexical language is both non-regular (because braces must balance) and context-sensitive (because &quot;{&quot; can mean different things depending on its syntactic context). That said, we will use regular expressions to describe the lexical elements, because they are the starting point used by the lexical scanner itself. The rest of the lexical grammar will be informally explained in the text.</p>
<p>From top-level, the following tokens are recognized according to the regular expressions on the right:</p>

<pre>   AT                    \@
   NEWLINE               \n
   COMMENT               \%~[\n]*\n
   WHITESPACE            [\ \r\t]+
   JUNK                  ~[\@\n\ \r\t]+
</pre>
<p>(Note that this is PCCTS regular expression syntax, which should be fairly familiar to users of other regex engines. One oddity is that a character class is negated as &quot;~[...]&quot; rather than &quot;[^...]&quot;.)</p>
<p>On seeing &quot;at&quot; at top-level, we enter in-entry mode. Whitespace, junk, newlines, and comments are all skipped, with the latter two incrementing a line counter. (Junk is explicitly recognized to allow for &quot;bibtex&quot;'s &quot;implicit comment&quot; scheme.)</p>
<p>From in-entry mode, we recognize newline, comment, and whitespace identically to top-level mode. In addition, the following tokens are recognized:</p>

<pre>   NUMBER                [0-9]+
   NAME                  [a-z0-9\!\$\&amp;\*\+\-\.\/\:\;\&lt;\&gt;\?\[\]\^\_\`\|]+
   LBRACE                \{
   RBRACE                \}
   LPAREN                \(
   RPAREN                \)
   EQUALS                =
   HASH                  \#
   COMMA                 ,
   QUOTE                 \&quot;
</pre>
<p>At this point, the lexical scanner starts to sound suspiciously like a context-free grammar, rather than a collection of independent regular expressions. However, it is necessary to keep this complexity in the scanner because certain characters (&quot;{&quot; and &quot;(&quot; in particular) have very different lexical meanings depending on the tokens that have preceded them in the input stream.</p>
<p>In particular, &quot;{&quot; and &quot;(&quot; are treated as &quot;entry openers&quot; if they follow one &quot;at&quot; and one &quot;name&quot; token, unless the value of the &quot;name&quot; token is &quot;comment&quot;. (Note the switch from top-level to in-entry between the two tokens.) In the @comment case, the delimiter is considered as starting a string, and we enter string mode. Otherwise, the delimiter is saved, and when we see a corresponding &quot;}&quot; or &quot;)&quot; it is considered an &quot;entry closer&quot;. (Braces are balanced for free here because the string lexer takes care of counting brace-depth.)</p>
<p>Anywhere else, &quot;{&quot; is considered as starting a string, and we enter string mode. &quot;&quot;&quot; always starts a string, regardless of context. The other tokens (&quot;name&quot;, &quot;number&quot;, &quot;equals&quot;, &quot;hash&quot;, and &quot;comma&quot;) are recognized unconditionally.</p>
<p>Note that &quot;name&quot; is a catch-all token used for entry types, citation keys, field names, and macro names; because BibTeX has slightly different (largely undocumented) rules for these various elements, a bit of trickery is needed to make things work. As a starting point, consider BibTeX's definition of what's allowed for an entry key: a sequence of any characters <i>except</i></p>

<pre>   &quot; # % ' ( ) , = { }
</pre>
<p>plus space. There are a couple of problems with this scheme. First, without specifying the character set from which those &quot;magic 10&quot; characters are drawn, it's a bit hard to know just what is allowed. Second, allowing &quot;@&quot; characters could lead to confusing BibTeX syntax (it doesn't confuse BibTeX, but it might confuse a human reader). Finally, allowing certain characters that are special to TeX means that BibTeX can generate bogus TeX code: try putting a backslash (&quot;\&quot;) or tilde (&quot;~&quot;) in a citation key. (This last exception is rather specific to the &quot;generating (La)TeX code from a BibTeX database&quot; application, but since that's the major application for BibTeX databases, then it will presumably be the major application for <b>btparse</b>, at least initially. Thus, it makes sense to pay attention to this problem.)</p>
<p>In <b>btparse</b>, then, a name is defined as any sequence of letters, digits, underscores, and the following characters:</p>

<pre>   ! $ &amp; * + - . / : ; &lt; &gt; ? [ ] ^ _ ` |
</pre>
<p>This list was derived by removing BibTeX's &quot;magic 10&quot; from the set of printable 7-bit ASCII characters (32-126), and then further removing &quot;@&quot;, &quot;\&quot;, and &quot;~&quot;. This means that <b>btparse</b> disallows some of the weirder entry keys that BibTeX would accept, such as &quot;\foo@bar&quot;, but still allows a string with initial digits. In fact, from the above definition it appears that <b>btparse</b> would accept a string of all digits as a &quot;name;&quot; this is not the case, though, as the lexical scanner recognizes such a digit string as a number first. There are two problems here: BibTeX entry keys may in fact be entirely numeric, and field names may not begin with a digit. (Those are two of the not-so-obvious differences in BibTeX's handling of keys and field names.) The tricks used to deal with these problems are implemented in the parser rather than the lexical scanner, so are described in &quot;SYNTACTIC GRAMMAR&quot; below.</p>
<p>The string lexer recognizes &quot;lbrace&quot;, &quot;rbrace&quot;, &quot;lparen&quot;, and &quot;rparen&quot; tokens in order to count brace- or parenthesis-depth. This is necessary so it knows when to accept a string delimited by braces or parentheses. (Note that a parenthesis-delimited string is only allowed after @comment---this is not a normal BibTeX construct.) In addition, it converts each non-space whitespace character (newline, carriage-return, and tab) to a single space. (Sequences of whitespace are not collapsed; that's the domain of string post-processing, which is well removed from the scanner or parser.) Finally, it accepts &quot;&quot;&quot; to delimit quote-delimited strings. Apart from those restrictions, the string lexer accepts anything up to the end-of-string delimiter.</p> <h2>SYNTACTIC GRAMMAR</h2>
<p>(The language used to describe the grammar here is the extended Backus-Naur Form (EBNF) used by PCCTS. Terminals are represented by uppercase strings, non-terminals by lowercase strings; terminal names are the same as those given in the lexical grammar above. &quot;( foo )*&quot; means zero or more repetitions of the &quot;foo&quot; production, and &quot;{ foo }&quot; means an optional &quot;foo&quot;.)</p>
<p>A file is just a sequence of zero or more entries:</p>

<pre>   bibfile : ( entry )*
</pre>
<p>An entry is an at-sign, a name (the &quot;entry type&quot;), and the entry body:</p>

<pre>   entry : AT NAME body
</pre>
<p>A body is either a string (this alternative is only tried if the entry type is &quot;comment&quot;) or the entry contents:</p>

<pre>   body : STRING                    # for comment entries
        | ENTRY_OPEN contents ENTRY_CLOSE
</pre>
<p>(&quot;ENTRY_OPEN&quot; and &quot;ENTRY_CLOSE&quot; are either &quot;{&quot; and &quot;}&quot; or &quot;(&quot; and &quot;)&quot;, depending what is seen in the input for a particular entry.)</p>
<p>There are three possible productions for the &quot;contents&quot; non-terminal. Only one applies to any given entry, depending on the entry metatype (which in turn depends on the entry type). Currently, <b>btparse</b> supports four entry metatypes: comment, preamble, macro definition, and regular. The first two correspond to @comment and @preamble entries; &quot;macro definition&quot; is for @string entries; and &quot;regular&quot; is for all other entry types. (The library will be extended to handle @modify and @alias entry types, and corresponding &quot;modify&quot; and &quot;alias&quot; metatypes, when BibTeX 1.0 is released and the exact syntax is known.) The &quot;metatype&quot; concept is necessary so that all entry types that aren't specifically recognized fall into the &quot;regular&quot; metatype. It's also convenient not to have to &quot;strcmp&quot; the entry type all the time.</p>

<pre>   contents : ( NAME | NUMBER ) COMMA fields     # for regular entries
            | fields                # for macro definition entries
            | value                 # for preamble entries
</pre>
<p>Note that the entry key is not just a &quot;NAME&quot;, but &quot;( NAME | NUMBER)&quot;. This is necessary because BibTeX allows all-numeric entry keys, but <b>btparse</b>'s lexical scanner recognizes such digit strings as &quot;NUMBER&quot; tokens.</p>
<p>&quot;fields&quot; is a comma-separated list of fields, with an optional single trailing comma:</p>

<pre>   fields : field { COMMA fields }
          |
</pre>
<p>A &quot;field&quot; is a single &quot;field = value&quot; assignment:</p>

<pre>   field : NAME EQUALS value
</pre>
<p>Note that &quot;NAME&quot; here is a restricted version of the &quot;name&quot; token described in &quot;LEXICAL GRAMMAR&quot; above. Any &quot;name&quot; token will be accepted by the parser, but it is immediately checked to ensure that it doesn't begin with a digit; if so, an artificial syntax error is triggered. (This is for compatibility with BibTeX, which doesn't allow field names to start with a digit.)</p>
<p>A &quot;value&quot; is a series of simple values joined by '#' characters:</p>

<pre>   value : simple_value ( HASH simple_value )*
</pre>
<p>A simple value is a string, number, or name (for macro invocations):</p>

<pre>   simple_value : STRING
                | NUMBER
                | NAME
</pre> <h2>SEE ALSO</h2>
<p>btparse</p> <h2>AUTHOR</h2>
<p>Greg Ward &lt;gward@python.net&gt;</p>
