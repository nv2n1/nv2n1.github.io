---
title: "Marpa::R2::Scanless::DSL(3)"
name: "marpa-r2-scanless-dsl"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marpa-r2-scanless-dsl/"
description: "Marpa::R2::Scanless::DSL – The DSL for the Scanless interface"
---

<p>Marpa::R2::Scanless::DSL - The DSL for the Scanless interface</p> <h2>Synopsis</h2>
<pre><code>    use Marpa::R2;
    my $grammar = Marpa::R2::Scanless::G-&gt;new(
        {   bless_package =&gt; 'My_Nodes',
            source        =&gt; \(&lt;&lt;'END_OF_SOURCE'),
    :default ::= action =&gt; [values] bless =&gt; ::lhs
    lexeme default = action =&gt; [ start, length, value ]
        bless =&gt; ::name latm =&gt; 1
    :start ::= Script
    Script ::= Expression+ separator =&gt; comma
    comma ~ [,]
    Expression ::=
        Number bless =&gt; primary
        | '(' Expression ')' bless =&gt; paren assoc =&gt; group
       || Expression '**' Expression bless =&gt; exponentiate assoc =&gt; right
       || Expression '*' Expression bless =&gt; multiply
        | Expression '/' Expression bless =&gt; divide
       || Expression '+' Expression bless =&gt; add
        | Expression '-' Expression bless =&gt; subtract
    Number ~ [\d]+
    :discard ~ whitespace
    whitespace ~ [\s]+
    # allow comments
    :discard ~ &lt;hash comment&gt;
    &lt;hash comment&gt; ~ &lt;terminated hash comment&gt; | &lt;unterminated
       final hash comment&gt;
    &lt;terminated hash comment&gt; ~ '#' &lt;hash comment body&gt; &lt;vertical space char&gt;
    &lt;unterminated final hash comment&gt; ~ '#' &lt;hash comment body&gt;
    &lt;hash comment body&gt; ~ &lt;hash comment char&gt;*
    &lt;vertical space char&gt; ~ [\x{A}\x{B}\x{C}\x{D}\x{2028}\x{2029}]
    &lt;hash comment char&gt; ~ [^\x{A}\x{B}\x{C}\x{D}\x{2028}\x{2029}]
    END_OF_SOURCE
        }
    );</code></pre><h2>About this document</h2>
<p>This is the reference document for the domain-specific language (DSL) of Marpa's Scanless interface (SLIF). The SLIF's DSL is an extension of BNF. The SLIF DSL is used to specify other DSL's, and is therefore a &quot;meta-DSL&quot;.</p> <h2>Lexical conventions</h2>
<p>The SLIF source string consists of a series of rules, pseudo-rules and statements. Whitespace separates tokens, but is otherwise ignored.</p> <h3>Comment</h3>
<p>A hash (&quot;&quot;#&quot;&quot;) character starts a comment, which continues to the end of the line. Comments are equivalent to whitespace.</p> <h3>Symbol names</h3>
<p>Symbol names can be either &quot;bare&quot; or enclosed in angle brackets. Bare symbol names must consist entirely of Perl word characters (alphanumerics, plus the underscore). Symbol names are case-sensitive.</p>
<p>The angle brackets, if used, serve to &quot;quote&quot; the symbol name, and will not be part of the explicit symbol name.</p>
<p>If angle brackets are used, symbol names may also contain whitespace, as in</p>

<pre>    &lt;op comma&gt;
</pre>
<p>A whitespace sequence inside angle brackets can include any whitespace character that is legal in Perl, including newlines. This allows very long symbol names to be line wrapped, if necessary.</p>
<p>Unlike the angle brackets, the whitespace in a bracketed symbol token <b>does</b> become part of the explicit symbol name, but it does so in a &quot;normalized&quot; form. Leading and trailing whitespace in the name is discarded, and all other whitespace sequences are converted to a single ASCII space character. This means that</p>

<pre>    &lt; op comma  &gt;
    &lt;op   comma&gt;
    &lt;     op comma&gt;
</pre>
<p>and even</p>

<pre>    &lt;op
    comma&gt;
</pre>
<p>will all be regarded as the same symbol name. The explicit form of that symbol name is &quot;&lt;op comma&gt;&quot;, except that, again, the angle brackets are for clarity, and are not part of the explicit name.</p>
<p>Explicit, reserved and internal symbol names are often displayed between angle brackets, regardless of whether the symbol was originally specified in bracketed form.</p>
<p>When a SLIF symbol needs to be referred to by name in Perl code, it is the symbol's explicit name that is used.</p> <h3>Single-quoted strings</h3>
<pre>    Expression ::=
        Number bless =&gt; primary
        | '(' Expression ')' bless =&gt; paren assoc =&gt; group
       || Expression '**' Expression bless =&gt; exponentiate assoc =&gt; right
       || Expression '*' Expression bless =&gt; multiply
        | Expression '/' Expression bless =&gt; divide
       || Expression '+' Expression bless =&gt; add
        | Expression '-' Expression bless =&gt; subtract
</pre>

<pre>    Child ~ 'cHILd':i
</pre>
<p>Single quotes can be used in prioritized rules to indicate character strings. The characters inside the single quote will be matched in the input, literally and one-for-one. Single-quoted strings can contain any characters with the exception of single quotes and vertical whitespace.</p>
<p>Single-quoted strings do not allow &quot;escaped&quot; characters. A backslash (&quot;&quot;\&quot;&quot;) represents itself and has no effect on the interpretation of the next character. If a rule needs to match one of the forbidden characters (single quote or vertical whitespace), it must use a character class.</p>
<p>Single-quoted strings are always interpreted at the L0 level, but they may be used in either structural or lexical rules. When a single-quoted string is used in a structural rule, Marpa creates a virtual L0 rule on behalf of the application. This is handy, but it does have a real disadvantage -- the name of the virtual rule's LHS will be one assigned automatically by Marpa. When tracing and debugging parses and grammars, these virtual LHS's can be harder for a programmer to interpret.</p>
<p>A modifier can appear after the string. It must appear immediately after the string, with no intervening whitespace. Currently only the &quot;&quot;:ic&quot;&quot; and &quot;&quot;:i&quot;&quot; modifier are availables. These have exactly the same effect -- they make the string match case-insensitive.</p> <h3>Character classes</h3>
<pre>    &lt;vertical space char&gt; ~ [\x{A}\x{B}\x{C}\x{D}\x{2028}\x{2029}]
</pre>

<pre>    word ~ [\w]:ic +
</pre>
<p>A character class in square brackets (&quot;&quot;[]&quot;&quot;) can be used in a RHS alternative of a prioritized rule, a quantified rule or a discard pseudo-rule. Marpa character classes may contain anything acceptable to Perl, and follow the same escaping conventions as Perl's character classes.</p>
<p>Character classes are always interpreted at the L0 level, but they may be used in either structural or lexical rules. When a character class is used in a structural rule, Marpa creates a virtual L0 rule on behalf of the application. This is handy, but it does have a real disadvantage -- the name of the virtual rule's LHS will be one assigned automatically by Marpa. When tracing and debugging parses and grammars, these virtual LHS's can be harder for a programmer to interpret.</p>
<p>An implementation note: character classes are interpreted by Perl, but this involves minimal overhead when the parse is of any length. Each character class is passed to Perl to interpret exactly once and the result is memoized in a C language structure for future use.</p>
<p>The modifiers allowed after single-quoted strings are also allowed allowed after character classes. Modifiers must appear immediately after the closing square bracket, with no intervening whitespace. For more details, see the section on single-quoted strings.</p> <h3>Event name</h3>
<p>The name of an event may be either a bare name, a single-quoted event name, or an event pseudo-name. A bare event name must be one or more word characters, starting with an alphabetic character.</p>
<p>A single-quoted event name may contain any character except a single quote or vertical space. The whitespace in single-quoted event names is normalized in similar fashion to the normalization of symbol names -- leading and trailing whitespace is removed, and all sequences of internal whitespace are changed to a single ASCII space character. Names containing single quotes (which, in any case, are impossible to add using current syntax) are reserved for future use.</p>
<p>A event pseudo-name is a colon, followed by one or more word characters. As present, there is only one event pseudo-name, &quot;:symbol&quot;. The &quot;:symbol&quot; pseudo-name is only allowed in discard pseudo-rules, and in the discard default statement.</p>
<p>If the name of an event is specified as the &quot;:symbol&quot; pseudo-name, an event's name will be based on the RHS of its discard rule. This will always be either a single symbol, or a character class. If the RHS is a single symbol, the actual event name will be the name of that symbol.</p>
<p>If the RHS is a character class, the actual event name will be the string specifying that character class in the DSL. The string specifying the event name for a character class is taken literally from the text specifying the DSL. This means that the character classes &quot;&quot;[\x3B]&quot;&quot; and &quot;&quot;[:]&quot;&quot; will have two different event names, event though both classes specify exactly the same set of characters.</p> <h2>Event initializer</h2>
<pre>    event 'a' = completed A
    event 'b'=off = completed B
    event 'c'=on = completed C
</pre>

<pre>    :discard ~ [,] event =&gt; comma=off
    :discard ~ [;] event =&gt; 'semicolon'=on
    :discard ~ [.] event =&gt; period
</pre>

<pre>    event '!a' = nulled A
    event '!b'=off = nulled B
    event '!c'=on = nulled C
</pre>
<p>An event initializer is an event name, optionally with an explicit initialization. If there is an explicit initialization, it consists of the equal sign ('&quot;=&quot;') followed by a value indicating the event's initial activation setting (&quot;on&quot; or &quot;off&quot;).</p>
<p>If the initialization value is &quot;on&quot;, or if there is no explicit initialization, the event's activation setting is initially on. If the initialization value is &quot;off&quot;, the event's activation setting is initially off.</p> <h2>L0, G1 and lexemes</h2>
<p>In reading this document, it is important to keep in mind the distinction, on one hand, between L0 and G1 rules and, on the other hand, between rules and lexemes. G1 rules have a semantics, which can be specified as described in this document. L0 rules simply recognize symbols in the input. L0 rules do not have a semantics.</p>
<p>Top-level L0 rules correspond to a string in the input. The top-level L0 rules are seen by G1 as lexemes, and the string to which a top-level L0 rule corresponds becomes the default value of the lexeme. The L0 grammar can be thought of as similar in behavior to a set of regular expressions with the lexemes being seen as similar to named captures.</p>
<p>Lexemes are the symbols which form the interface between G1 and L0. Lexemes, like G1 rules, have a semantics. The semantics of lexemes is specified separately from the semantics of G1 rules, as described below.</p> <h2>Statements</h2>
<p>The SLIF DSL consists of a series of statements. The statements are of three kinds, as indicated by their declarator:</p>
<ul> <li>G1 rule <p>The BNF operator (&quot;&quot;::=&quot;&quot;), coming between the LHS and the first RHS alternative of a rule, indicates that the rule is a G1 rule.</p> </li> <li>L0 rule <p>The match operator (&quot;&quot;~&quot;&quot;), coming between the LHS and the first RHS alternative of a rule, indicates a L0 rule.</p> </li> <li>Global statements <p>Global statements are signified by the assignment operator (&quot;&quot;=&quot;&quot;). The location of a statement in the DSL source will never affect the result.</p> </li>
</ul>
<p>Rules differ from statements in that the effect of a rule is sometimes lexical -- that is, the effect may vary depending on the position of the rule in the DSL source. Some rules are called pseudo-rules. Pseudo-rules do not correspond to BNF rules, but instead use the rule format as a convenient way to express other information.</p> <h3>The structure of rules</h3>
<p>Every rule declaration consists of, in order:</p>
<ul> <li>A left hand side (LHS). This will be a symbol or a pseudo-symbol.</li> <li>A declaration operator (&quot;&quot;::=&quot;&quot; or &quot;&quot;~&quot;&quot;).</li> <li>A right side declaration, which contains one or more RHS alternatives. Details of the right side declaration vary by the type of rule. For each type of rule, the right side declaration is described in detail below.</li>
</ul> <h3>RHS alternatives</h3>
<p>The right side declaration of a rule will often contain one or more RHS alternatives. A RHS alternative is a series of RHS primaries, where a RHS primary may be a symbol name, a character class, or a single-quoted string. A list of one or more adverbs is often associated with the RHS alternatives. Each adverb consists of a keyword, the adverb operator (&quot;&quot;=&gt;&quot;&quot;), and the adverb's value.</p>
<p>Within an alternative, primaries may be enclosed in parentheses. A primary enclosed in parentheses is hidden from Marpa's semantics. A set of parentheses may contain more than one primary, in which case the entire sequence of primaries is hidden, as if they had been enclosed in parentheses individually. &quot;Hiding&quot; primaries in this way can be convenient for primaries whose values the semantics will ignore, perhaps because the value is constant.</p>
<p>For example, in the following rule</p>

<pre>    a ::= b (',' c) d action =&gt; ::first
</pre>
<p>there is</p>
<ul> <li>A LHS, in this case the symbol &quot;&quot;a&quot;&quot;.</li> <li>A declarator, &quot;&quot;::=&quot;&quot;, which indicates this is a G1 rule.</li> <li>A RHS alternative consisting of four RHS primaries. The first RHS primary is the symbol &quot;&quot;b&quot;&quot;. The second RHS primary is a short single-quoted string ','. The third and fourth RHS primaries are symbols: &quot;&quot;c&quot;&quot; and &quot;&quot;d&quot;&quot;. The parentheses around the second and third RHS primaries &quot;hide&quot; them from the semantics. Marpa's semantics will see this as a rule with only two RHS values.</li> <li>The adverb list associated with the RHS alternative, consisting of a single adverb. The adverb consists of its keyword &quot;&quot;action&quot;&quot;, followed by the adverb operator (&quot;&quot;=&gt;&quot;&quot;), and the adverb's value &quot;&quot;::first&quot;&quot;.</li>
</ul>
<p>The rule in the above example is one of a very common type: a trivial prioritized rule. A prioritized rule is one that contains one or more prioritized RHS alternatives. Prioritized rules are the only rules which may contain more than one RHS alternative, but even prioritized rules usually have only one RHS alternative. If there is only one RHS alternative, as in this case, the prioritization is <b>trivial</b> -- there is only one priority.</p> <h3>Start rule</h3>
<pre>    :start ::= Script
</pre>
<p>By default, the start symbol of the grammar is the LHS of the first G1 rule. This default can be make explicit or overriden by using an explicit start rule. The LHS of this rule is the &quot;:start&quot; pseudo-symbol. Only one RHS alternative is allowed. This RHS alternative must contain only one symbol name, and that symbol will be the start symbol of the G1 grammar. No adverbs should be associated with the RHS alternative. Start rules must be G1 rules.</p> <h3>Empty rule</h3>
<p>An empty rule is a rule with an empty RHS. The empty RHS, technically, is a RHS alternative, one with zero RHS primaries. The &quot;action&quot; and &quot;bless&quot; adverbs are allowed for the empty RHS alternative, but no others. A empty rule makes its LHS symbol a nullable symbol.</p> <h3>Quantified rule</h3>
<pre>    Script ::= Expression+ separator =&gt; comma
</pre>
<p>A quantified rule has only one RHS alternative, which is followed by a quantifier. The RHS alternative must consist of a single RHS primary. This RHS primary must be a symbol name or a character class. The quantifer is either a star (&quot;&quot;*&quot;&quot;), or a plus sign (&quot;&quot;+&quot;&quot;) indicating, respectively, that the sequence rule has a minimum length of 0 or 1.</p>
<p>Adverbs may be associated with the RHS alternative. The adverb list must follow the quantifier. The adverbs allowed are &quot;action&quot;, &quot;bless&quot;, &quot;proper&quot; and &quot;separator&quot;.</p> <h3>Prioritized rule</h3>
<pre>    Expression ::=
        Number bless =&gt; primary
        | '(' Expression ')' bless =&gt; paren assoc =&gt; group
       || Expression '**' Expression bless =&gt; exponentiate assoc =&gt; right
       || Expression '*' Expression bless =&gt; multiply
        | Expression '/' Expression bless =&gt; divide
       || Expression '+' Expression bless =&gt; add
        | Expression '-' Expression bless =&gt; subtract
</pre>
<p>A prioritized rule contains a series of one or more RHS alternatives, separated by either the alternation operator (&quot;&quot;|&quot;&quot;) or the loosen operators (&quot;&quot;||&quot;&quot;). In a typical grammar, most rules are prioritized rules, but they are often trivially prioritized, consisting of only one RHS alternative. For brevity, RHS alternatives are often called <b>alternatives</b>.</p>
<p>Each alternative may be followed by a list of associated adverbs. The &quot;action&quot;, &quot;assoc&quot; and &quot;bless&quot; adverbs are allowed.</p>
<p>The RHS alternatives in a prioritized right hand side proceed from tightest (highest) priority to loosest. The double &quot;or&quot; symbol (&quot;&quot;||&quot;&quot;) is the &quot;loosen&quot; operator -- the alternatives after it have a looser (lower) priority than the alternatives before it. The single &quot;or&quot; symbol (&quot;&quot;|&quot;&quot;) is the ordinary &quot;alternative&quot; operator -- alternatives on each side of it have the same priority. Associativity is specified using adverbs, as described below.</p>
<p>These rules are also called &quot;precedenced&quot; rules. The term &quot;precedenced&quot; has an advantage -- it is much less overloaded than the term &quot;prioritized&quot;.</p>
<p>By design, a precedenced rule expresses precedence for all rules with the same LHS. Accordingly, if a symbol appears on the LHS of a precedenced rule, it should not be the LHS of any other rule. If two precedenced rules have the same LHS, they will be considered to be duplicate rules, and that duplication will be reported as a fatal error.</p> <h3>Discard pseudo-rule</h3>
<pre>    :discard ~ whitespace
</pre>

<pre>    :discard ~ whitespace event =&gt; ws
</pre>
<p>A discard pseudo-rule is a rule whose LHS is the &quot;:discard&quot; pseudo-symbol, and which has only one RHS alternative. The RHS alternative must contain</p>
<ul> <li>exactly one symbol name, or</li> <li>exactly one character class.</li>
</ul>
<p>The symbol specified by the RHS of a discard pseudo-rule is called the <b>discarded symbol</b>. Discard pseudo-rules indicate that the discarded symbol is a top-level L0 symbol, but one which is not a lexeme. When a discarded symbol is recognized, it is not passed as a lexeme to the G1 parser, but is (as the name suggests) discarded. Discard pseudo-rules must be L0 rules.</p>
<p>Only the &quot;event&quot; adverb is allowed. Its value must be an event initializer. The format of an event initializer is described above. If present, it defines a discard event, as described in the document on SLIF parse events.</p> <h3>Default pseudo-rule</h3>
<pre>    :default ::= action =&gt; [values] bless =&gt; ::lhs
</pre>

<pre>    :default ::= action =&gt; [ name, values ]
</pre>
<p>The purpose of the default pseudo-rule is to change the defaults for rule adverbs. Technically, it has one RHS alternative, but this must always contain zero RHS primaries. Default pseudo-rules do not affect the defaults for L0 rules or for lexemes. There may be more than one default pseudo-rule. The scope of default pseudo-rules is lexical, applying only to rules that appear afterwards in the DSL source.</p>
<p>Currently only the &quot;action&quot; and &quot;bless&quot; adverbs can be specified in a default pseudo-rule. Each default pseudo-rule creates a completely new set of defaults -- if an adverb is not specified, the default is reset to its implicit value, the value which it had prior to any explicit settings.</p> <h3>Lexeme pseudo-rule</h3>
<pre>    :lexeme ~ &lt;say keyword&gt; priority =&gt; 1
</pre>
<p>The purpose of the &quot;:lexeme&quot; pseudo-rule is to allow adverbs to change the treatment of a lexeme. This pseudo-rule always has exactly one RHS alternative, and that RHS alternative must contain exactly one symbol. This RHS symbol identifies the lexeme which the adverbs will affect. The only adverbs allowed in a &quot;:lexeme&quot; rule are &quot;event&quot;, &quot;pause&quot;, and &quot;priority&quot;.</p>
<p>As a side effect, a &quot;:lexeme&quot; pseudo-rule declares that its RHS symbol is expected to be a lexeme. This declaration does not &quot;force&quot; lexeme status -- if the symbol does not meet the criteria for a lexeme based on its use in L0 and G1 rules, the result will be a fatal error. Applications may find this ability to &quot;declare&quot; lexemes useful for debugging, and for documenting grammars.</p> <h3>Discard default statement</h3>
<pre>    discard default = event =&gt; :symbol=on
</pre>

<pre>    discard default = event =&gt; :symbol
</pre>
<p>The discard default statement changes the defaults for discard pseudo-rules. Only the default for the &quot;event&quot; adverb can be specified in a lexeme default statement. Only one discard default statement is allowed in a grammar.</p>
<p>Typically in a discard default statement, the event name will be the pseudo-name &quot;:symbol&quot;. For details about event pseudo-names, see the section on event names.</p> <h3>Lexeme default statement</h3>
<pre>    lexeme default = action =&gt; [ start, length, value ]
        bless =&gt; ::name latm =&gt;
</pre>

<pre>    lexeme default = action =&gt; [ name, value ]
</pre>
<p>The lexeme default statement changes the defaults for lexeme adverbs. It only changes the defaults for lexemes, and does not affect rules. Only the defaults for the &quot;action&quot;, &quot;bless&quot;, and &quot;latm&quot; adverbs can be specified in a lexeme default statement. Only one lexeme default statement is allowed in a grammar.</p> <h3>Named event statement</h3>
<pre>    event 'a' = completed A
    event 'b'=off = completed B
    event 'c'=on = completed C
    event 'd' = completed D
</pre>

<pre>    event '!a' = nulled A
    event '!b'=off = nulled B
    event '!c'=on = nulled C
    event '!d' = nulled D
</pre>

<pre>    event '^a' = predicted A
    event '^b'=off = predicted B
    event '^c'=on = predicted C
    event '^d' = predicted D
</pre>
<p>The named event statement sets up a SLIF parse event. A named event statement consists of, in order</p>
<ul> <li>The &quot;event&quot; keyword.</li> <li>An event initializer, as described in the section on event initializers.</li> <li>An equal sign ('&quot;=&quot;').</li> <li>A keyword, which is one of &quot;completed&quot;, &quot;nulled&quot;, or &quot;predicted&quot;, to indicate the event type.</li> <li>A symbol name.</li>
</ul>
<p>The SLIF's event-triggering methods are the Scanless recognizer's <b>read()</b>, <b>resume()</b>, <b>lexeme_complete()</b>, and <b>lexeme_read()</b>. If the condition described by the named event statement occurs during an event-triggering method, the method will return immediately, with the current location at the trigger location. Once triggered, named events may be queried using the Scanless recognizer's <b>events()</b> method. For details, see the document on SLIF parse events.</p> <h3>Inaccessible symbol statement</h3>
<pre>    inaccessible is ok by default
</pre>

<pre>    inaccessible is fatal by default
</pre>
<p>Inaccessible symbols are symbols which cannot be reached from the start symbol. Often, they are the result of an error in grammar writing. But inaccessible symbols can also occur for legitimate reasons -- for example, you may have rules and symbols in grammar intended for future use.</p>
<p>The default can be specified or changed with a statement of the form:</p>

<pre>    inaccessible is TREATMENT by default
</pre>
<p>where &quot;TREATMENT&quot; is one of &quot;warn&quot;, &quot;ok&quot;, or &quot;fatal&quot;.</p>
<p>&quot;fatal&quot; indicates that an inaccessible symbol should be a fatal error. &quot;warn&quot; indicates that Marpa should print a warning message, but proceed with the parse. &quot;warn&quot; is the default. &quot;ok&quot; indicates that the parse should proceed without warning messages.</p> <h2>Ambiguity</h2>
<p>Marpa parses ambiguous grammars and the design of the SLIF exploits this. A flexible, but potentially ambiguous, syntax is used. Actual ambiguities are obvious to the human eye, and users will create them, so that the techniques of this section will rarely be needed.</p>
<p>If and when an actual ambiguity does occur, an error message reports the ambiguity and its exact location. It will always be possible to disambiguate a SLIF DSL, and there will always be more than one way to do this.</p> <h3>Separating statements with semicolons</h3>
<pre>        :default ::= action =&gt; ::array
        quartet  ::= a a a a;
        inaccessible is warn by default
        a ~ 'a'
</pre>
<p>A statement may be terminated with a semicolon (&quot;&quot;;&quot;&quot;).</p> <h3>Grouping statements in curly braces</h3>
<pre>      {
          :default ::= action =&gt; ::array
          quartet  ::= a a a a
      }
      inaccessible is warn by default
      a ~ 'a'
</pre>
<p>Statements can be grouped, using curly braces. These do <b>not</b> create scopes -- the curly braces serve merely to group and to separate groups of statements.</p> <h3>Other ways to disambiguate</h3>
<p>There are many other ways to disambiguate SLIF statements. If the ambiguity is between keywords and symbol names, enclosing a symbol name in angle brackets will force it to be treated only as a symbol name. And while it is never necessary, statements can be re-ordered.</p> <h2>Adverbs</h2>
<p>Adverbs consist of a keyword, the adverb operator (&quot;&quot;=&gt;&quot;&quot;), and the adverb's value. The keyword must be one of those described in this section. The adverb's value must be as described for each keyword.</p> <h3>action</h3>
<p>The &quot;action&quot; adverb is allowed for</p>
<ul> <li>An RHS alternative, in which the action is for the alternative.</li> <li>The default pseudo-rule, in which case the action is for all rules which do not have their own action explicitly specified.</li> <li>The lexeme default statement, in which case the action is for all lexemes.</li>
</ul>
<p>The &quot;action&quot; adverb is not allowed for L0 rules. The possible values of actions are described, along with other details of the semantics, in a separate document.</p> <h3>assoc</h3>
<p>The &quot;assoc&quot; adverb is only valid in a prioritized rule. Its value must be one of &quot;left&quot;, &quot;right&quot; or &quot;group&quot;. &quot;left&quot; is the default. The effect of the &quot;assoc&quot; adverb will be as described below.</p> <h3>bless</h3>
<p>The &quot;bless&quot; adverb causes the result of the semantics to be blessed into the class indicated by the value of the adverb. Details of its use may be found in the semantics document.</p> <h3>event</h3>
<pre>    :lexeme ~ &lt;a&gt; pause =&gt; before event =&gt; 'before a'
    :lexeme ~ &lt;b&gt; pause =&gt; after event =&gt; 'after b'=on
    :lexeme ~ &lt;c&gt; pause =&gt; before event =&gt; 'before c'=off
    :lexeme ~ &lt;d&gt; pause =&gt; after event =&gt; 'after d'
</pre>
<p>The &quot;event&quot; adverb applies only to lexemes and is only allowed in a &quot;:lexeme&quot; pseudo-rule. It names the event specified by the &quot;pause&quot; adverb. It is a fatal error to specify the &quot;event&quot; adverb if the &quot;pause&quot; adverb is not also specified.</p>
<p>The value of the &quot;event&quot; adverb is an event initializer. Event initializers are as described above.</p>
<p>When an event declared with the the &quot;pause&quot; adverb is not named using the &quot;event&quot; adverb, an <b>unnamed event</b> results. An unnamed event cannot be accessed by normal methods and the use of unnamed events is strongly discouraged. SLIF parse events are described in detail in a separate document.</p> <h3>forgiving</h3>
<pre>    :lexeme ~ &lt;name&gt; forgiving =&gt; 1
</pre>
<p>The forgiving adverb is a synonym for the &quot;latm&quot; adverb.</p> <h3>latm</h3>
<pre>    :lexeme ~ value latm =&gt; 1
</pre>
<p>The &quot;latm&quot; adverb applies only to lexemes and is only allowed in a &quot;:lexeme&quot; pseudo-rule and a &quot;lexeme default&quot; statement. Its value is a boolean. If the boolean is set it indicates that a token is LATM. A value of 1 is recommended, which indicates that a token is LATM. The default value is 0, for reasons of backward compatibility.</p>
<p>LATM means &quot;longest acceptable tokens match&quot;. In this, the lexer find those tokens that are the longest that would be accepted by the G1 grammar. There may be more than one such &quot;longest&quot; acceptable token, in which case, the lexing will be ambiguous, and the parse will use all of the matching tokens.</p>
<p>The alternative to LATM, and the default, is the &quot;longest tokens match&quot; (LTM) discipline. LTM is similar to LATM, except that it takes no account of whether a token would be acceptable to the G1 grammar. This makes it possible that LTM will find one or more lexemes that are a longest match, and none of them will be acceptable to G1. When that happens, the parse fails with an error message. This failure occurs even if shorter lexemes would have been found using LATM, lexemes which would have been acceptable to the G1 grammar. This means that matching succeeds more often under LATM than under LTM.</p>
<p>Intuitively, LATM is a longest tokens match that considers context, while LTM is a longest tokens match that ignores context. LATM is usually preferable. Usually if LATM is chosen, a parse will want to use the a &quot;lexeme default&quot; statement and use LATM globally. It is possible to use LATM adverb on a lexeme by lexeme basis. When that is done, the lexemes marked LATM will match only if acceptable to the G1 grammar, and the lexemes not marked LATM will match regardless of their acceptability to the G1 grammar.</p>
<p>Whichever token discipline is chosen, all tokens matched will be of the same length. Shorter tokens will not be considered.</p>
<p>LTM is the default for historical reasons. LTM was the SLIF's original token matching discipline because it more closely models traditional lexing. Also for historical reasons, LATM lexemes are sometimes called &quot;forgiving&quot; -- in the original implementation, an LTM search was always done for all lexemes, and LATM was implemented by &quot;forgiving&quot; rejection by the G1 grammar, and backing up over the input to find acceptable lexemes. Marpa now does LATM far more efficiently -- the G1 grammar indicates to the lexer, in advance, which lexemes are acceptable, and the lexer searches only for those.</p> <h3>name</h3>
<pre>    start ::= number1 number2 name =&gt; top
    number1 ::= &lt;forty two&gt; name =&gt; 'number 1'
    number2 ::= &lt;forty three&gt; name =&gt; 'number 2'
</pre>
<p>The &quot;name&quot; adverb applies only to rules and rule alternatives. When specified, it defines a name for that rule alternative.</p> <h3>null-ranking</h3>
<pre>    S ::= A A A A null-ranking =&gt; high
</pre>
<p>The &quot;null-ranking&quot; adverb applies only to G1 rules (L0 rules do not have a semantics) and is ignored unless the SLIF recognizer's &quot;ranking_method&quot; named argument is set to something other than its default. Some rule alternatives can match the same input in several ways, depending on which symbols are nulled. These different ways of nulling symbols in a rule are called its null variants. The &quot;null-ranking&quot; named argument allows the application to control the order in which null variants are returned by the value() method.</p>
<p>If &quot;null-ranking&quot; is undefined, the order of the null variants will be arbitrary. This is the default, and is acceptable to most applications. For details on using the &quot;null-ranking&quot; adverb, see the document on parse order.</p> <h3>pause</h3>
<pre>    :lexeme ~ &lt;a&gt; pause =&gt; before event =&gt; 'before a'
    :lexeme ~ &lt;b&gt; pause =&gt; after event =&gt; 'after b'=on
    :lexeme ~ &lt;c&gt; pause =&gt; before event =&gt; 'before c'=off
    :lexeme ~ &lt;d&gt; pause =&gt; after event =&gt; 'after d'
</pre>
<p>The &quot;pause&quot; adverb applies only to lexemes and is only allowed in a &quot;:lexeme&quot; pseudo-rule. The &quot;pause&quot; adverb declares a SLIF parse event. The event adverb names the SLIF parse event declared by the &quot;pause&quot; adverb.</p>
<p>When an event declared with the the &quot;pause&quot; adverb is not named using the &quot;event&quot; adverb, an <b>unnamed event</b> results. An unnamed event cannot be accessed by normal methods and the use of unnamed events is strongly discouraged.</p> <h3>priority</h3>
<p>The &quot;priority&quot; adverb is only allowed in a &quot;:lexeme&quot; pseudo-rule. It sets the lexeme priority for the lexeme. The priority must be an integer, but it may be negative. An increase in numerical value means a higher priority. For example, a priority of 1 is greater than a priority of 0. A priority of 0, in turn, is greater than a priority of -1. The default priority is zero.</p>
<p>Where more than one lexeme can be accepted at a location, the lexeme priority limits the lexemes that will be considered. Only lexemes with the highest priority are considered. If several lexemes have the same priority, all of them will be accepted.</p>
<p>The only effect of the lexeme priority is on the choice of lexemes when</p>
<ul> <li>all of them would be accepted;</li> <li>all started at the same string location;</li> <li>all end at the same string location; and therefore</li> <li>all have the same length.</li>
</ul>
<p>Lexeme priorities only have an effect when lexemes are accepted. The intent of this scheme is to avoid situations where a lexeme with a high priority is rejected, and causes a parse to fail, even though another lower priority lexeme is acceptable and would allow the parse to continue.</p>
<p>For example, suppose that &quot;&quot;say&quot;&quot; can be both a keyword (&quot;&lt;say keyword&gt;&quot;), and a variable name (&quot;&lt;variable&gt;&quot;). Suppose further that the grammar specifies that &quot;&lt;say keyword&gt;&quot; has a priority of 1, and &quot;&lt;variable&gt;&quot; is left at the default priority of 0. When L0 finds a occurrence of &quot;&quot;say&quot;&quot;, where both the &quot;say&quot; keyword and a variable name would be accepted by G1, then only the &quot;say&quot; keyword is read by G1, because of the priorities.</p>
<p>But, suppose instead that the parse is at a location where G1 is not accepting the &quot;&lt;say keyword&gt;&quot;. Since only lexeme priorites of acceptable lexemes are considered, &quot;&lt;variable&gt;&quot; lexeme has the highest priority, and the literal string &quot;&quot;say&quot;&quot; will be read as a &quot;&lt;variable&gt;&quot; token.</p> <h3>proper</h3>
<p>The &quot;proper&quot; keyword is only valid for a quantified right side, and its value must be a boolean, in the form of a binary digit (0 or 1). It is only relevant if a separator is defined and is 1 if proper separation is required, and 0 if Perl separation is allowed. &quot;Perl separation&quot; allows a final separator. &quot;Proper separation&quot; is so called, because it requires that separators be &quot;proper&quot; in the sense that they must actually separate sequence items.</p> <h3>rank</h3>
<pre>    unspecial ::= ('I' 'am' 'special') words ('--' 'NOT!' ';') rank =&gt; 1
    special ::= words (';') rank =&gt; -1
</pre>
<p>&quot;rank&quot; is ignored unless the recognizer's &quot;ranking_method&quot; named argument is set to something other than its default. The range allowed for &quot;rank&quot; is implementation-defined, but numbers in the range between -134,217,727 and 134,217,727 will always be allowed. &quot;rank&quot; is 0 by default. For details on using the &quot;rank&quot; named argument, see the document on parse order.</p> <h3>separator</h3>
<p>The &quot;separator&quot; keyword is only valid for a quantified right side, and its value must be a single symbol -- either a single symbol name, or a character class. If specified, the separator must separate items of the sequence. A separator may not be nullable.</p> <h2>Precedence</h2>
<p>Marpa's precedence is the traditional one, but generalized. Traditional precedence parsing required the classification of operators as postfix, infix, etc. Marpa's precedence parsing is NOT based on the special treatment of operators.</p>
<p>For the purpose of precedence, an operand is an occurrence in a RHS alternative of the LHS symbol. An operator is considered to be anything that is not an operand. The arity of an alternative is the number of operands that it contains. All arities are allowed, from zero to the arbitrary number imposed by system limits such as memory and file size.</p>
<p>For example, in the synopsis, the LHS symbol is &quot;Expression&quot;. The alternative</p>

<pre>        (&lt;op lparen&gt;) Expression (&lt;op rparen&gt;)
</pre>
<p>contains one occurrence of &quot;Expression&quot; and therefore has an arity of one. The &quot;&lt;op lparen&gt;&quot; and &quot;&lt;op rparen&gt;&quot; are considered to be operators.</p>
<p>In the RHS alternative</p>

<pre>       Expression (&lt;op pow&gt;) Expression
</pre>
<p>&quot;Expression&quot; occurs twice, and therefore the arity is 2. &quot;&lt;op pow&gt;&quot; is considered to be an operator.</p>
<p>Because for this purpose an operator is defined as anything that is not an operand, Marpa treats some symbols as operators that would not be considered operators in the traditional approach. For example, in the RHS alternative</p>

<pre>       Number
</pre>
<p>there are no occurrences of &quot;Expression&quot;, so that the alternative has an arity of zero -- it is nullary. The symbol &quot;Number&quot; is considered to be an operator.</p>
<p>An alternative with arity 0 is nullary. Precedence and associativity are meaningless in this case and will be ignored.</p>
<p>An alternative with arity 1 is unary. Precedence will have effect, but left and right associativity will not.</p>
<p>An alternative with arity 2 is binary. Precedence will have effect, and left and right associativity will behave in the traditional way. The traditional behavior for binary alternatives is exactly as described next for the <i>N</i>-ary case.</p>
<p>An alternative with an arity of <i>N</i>, where <i>N</i> is 2 or greater, is <i>N</i>-ary. Precedence will have effect. For left associativity, only the leftmost operand of an <i>N</i>-ary alternative associates -- operands after the first will have the next-tightest priority level. For right associativity, only the rightmost operand of an <i>N</i>-ary alternative associates -- all operands except the last will have the next-tightest priority level.</p>
<p>Marpa also allows &quot;group&quot; associativity. In &quot;group&quot; associativity, all operands associate at the loosest (lowest) priority. That is, in an alternative with group associativity, each operand may be a full expression of the kind defined by the prioritized rule. &quot;Group&quot; associativity is used, for example, in implementing the traditional function of parentheses in Marpa. Group associativity is meaningless for nullary alternatives, and is ignored.</p> <h3>Precedence and ambiguous grammars</h3>
<p>Marpa's generalization of precedence works for all grammars that can be defined by prioritized rules. It is efficient (linear) for all grammars that could be parsed by the traditional precedence parsing methods. Marpa also allows you to define alternatives not allowed by traditional methods. Many of these are useful, and most of the useful ones can be parsed efficiently.</p>
<p>Because of the many forms of recursion allowed, it is possible to define highly ambiguous grammars using the precedence mechanism. This can occur even by accident.</p>
<p>The user should especially be careful with right hand side alternatives in which all the symbols are operands. These can be useful. For example, an implicit operation can be defined using a binary alternative with no non-operands, and this could implement, for example, the standard notation for concatenation or multiplication. But to do this efficiently requires either avoiding ambiguity, or controlling its use carefully.</p>
<p>Marpa does catch the case where an alternative consists only of a single operand -- a &quot;unit rule&quot;. This causes a fatal error. Unit rules are easy to define by accident in the SLIF. The author knows of no practical use for them, and their presence in a grammar is usually unintentional. Note that, in the event an application does find a use for a grammar with unit rules, Libmarpa itself and the Thin interface can parse it.</p> <h2>Copyright and License</h2>
<pre>  Copyright 2022 Jeffrey Kegler
  This file is part of Marpa::R2.  Marpa::R2 is free software: you can
  redistribute it and/or modify it under the terms of the GNU Lesser
  General Public License as published by the Free Software Foundation,
  either version 3 of the License, or (at your option) any later version.
  Marpa::R2 is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
  Lesser General Public License for more details.
  You should have received a copy of the GNU Lesser
  General Public License along with Marpa::R2.  If not, see
  http://www.gnu.org/licenses/.
</pre>
