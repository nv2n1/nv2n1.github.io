---
title: "peg(1)"
name: "peg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-peg/"
description: "peg, leg – parser generators"
---

<p>peg, leg – parser generators</p> <h2>SYNOPSIS</h2>
<p>peg [-hvV -ooutput] [filename ...]</p><p>leg [-hvV -ooutput] [filename ...]</p><h2>DESCRIPTION</h2>
<p><i>peg</i> and <i>leg</i> are tools for generating recursive-descent parsers: programs that perform pattern matching on text. They process a Parsing Expression Grammar (PEG) [Ford 2004] to produce a program that recognises legal sentences of that grammar. <i>peg</i> processes PEGs written using the original syntax described by Ford; <i>leg</i> processes PEGs written using slightly different syntax and conventions that are intended to make it an attractive replacement for parsers built with <i><a href="/docs/linux/man/1-lex/">lex</a></i>(1) and <i><a href="/docs/linux/man/1-yacc/">yacc</a></i>(1). Unlike <i>lex</i> and <i>yacc</i>, <i>peg</i> and <i>leg</i> support unlimited backtracking, provide ordered choice as a means for disambiguation, and can combine scanning (lexical analysis) and parsing (syntactic analysis) into a single activity.</p>
<p><i>peg</i> reads the specified <i>filename</i>s, or standard input if no <i>filename</i>s are given, for a grammar describing the parser to generate. <i>peg</i> then generates a C source file that defines a function <i>yyparse().</i> This C source file can be included in, or compiled and then linked with, a client program. Each time the client program calls <i>yyparse</i>() the parser consumes input text according to the parsing rules, starting from the first rule in the grammar. <i>yyparse</i>() returns non-zero if the input could be parsed according to the grammar; it returns zero if the input could not be parsed.</p>
<p>The prefix 'yy' or 'YY' is prepended to all externally-visible symbols in the generated parser. This is intended to reduce the risk of namespace pollution in client programs. (The choice of 'yy' is historical; see <i><a href="/docs/linux/man/1-lex/">lex</a></i>(1) and <i><a href="/docs/linux/man/1-yacc/">yacc</a></i>(1), for example.)</p> <h2>OPTIONS</h2>
<p><i>peg</i> and <i>leg</i> provide the following options:</p>
<dl> 
<dt><b>-h</b></dt> 
<dd>prints a summary of available options and then exits.</dd> 
<dt><b>-ooutput</b></dt> 
<dd>writes the generated parser to the file <b>output</b> instead of the standard output.</dd> 
<dt><b>-P</b></dt> 
<dd>suppresses #line directives in the output.</dd> 
<dt><b>-v</b></dt> 
<dd>writes verbose information to standard error while working.</dd> 
<dt><b>-V</b></dt> 
<dd>writes version information to standard error then exits.</dd>
</dl> <h2>A SIMPLE EXAMPLE</h2>
<p>The following <i>peg</i> input specifies a grammar with a single rule (called 'start') that is satisfied when the input contains the string &quot;username&quot;.</p>
<pre>    start &lt;- &quot;username&quot;
</pre>
<p>(The quotation marks are <i>not</i> part of the matched text; they serve to indicate a literal string to be matched.) In other words, <i>yyparse</i>() in the generated C source will return non-zero only if the next eight characters read from the input spell the word &quot;username&quot;. If the input contains anything else, <i>yyparse</i>() returns zero and no input will have been consumed. (Subsequent calls to <i>yyparse</i>() will also return zero, since the parser is effectively blocked looking for the string &quot;username&quot;.) To ensure progress we can add an alternative clause to the 'start' rule that will match any single character if &quot;username&quot; is not found.</p>
<pre>    start &lt;- &quot;username&quot;
           / .
</pre>
<p><i>yyparse</i>() now always returns non-zero (except at the very end of the input). To do something useful we can add actions to the rules. These actions are performed after a complete match is found (starting from the first rule) and are chosen according to the 'path' taken through the grammar to match the input. (Linguists would call this path a 'phrase marker'.)</p>
<pre>    start &lt;- &quot;username&quot;    { printf(&quot;%s\n&quot;, getlogin()); }
           / &lt; . &gt;         { putchar(yytext[0]); }
</pre>
<p>The first line instructs the parser to print the user's login name whenever it sees &quot;username&quot; in the input. If that match fails, the second line tells the parser to echo the next character on the input the standard output. Our parser is now performing useful work: it will copy the input to the output, replacing all occurrences of &quot;username&quot; with the user's account name.</p>
<p>Note the angle brackets ('&lt;' and '&gt;') that were added to the second alternative. These have no effect on the meaning of the rule, but serve to delimit the text made available to the following action in the variable <i>yytext</i>.</p>
<p>If the above grammar is placed in the file <b>username.peg</b>, running the command</p>
<pre>    peg -o username.c username.peg
</pre><p>will save the corresponding parser in the file <b>username.c</b>. To create a complete program this parser could be included by a C program as follows.</p><pre>    #include &lt;stdio.h&gt;      /* printf(), putchar() */
    #include &lt;unistd.h&gt;     /* getlogin() */
    #include &quot;username.c&quot;   /* yyparse() */
    int main()
    {
      while (yyparse())     /* repeat until EOF */
        ;
      return 0;
    }</pre> <h2>PEG GRAMMARS</h2>
<p>A grammar consists of a set of named rules.</p>
<pre>    name &lt;- pattern
</pre>
<p>The <b>pattern</b> contains one or more of the following elements.</p>
<dl> 
<dt><b>name</b></dt> 
<dd>The element stands for the entire pattern in the rule with the given <b>name</b>.</dd> 
<dt><b>&quot;</b>characters<b>&quot;</b></dt> 
<dd>A character or string enclosed in double quotes is matched literally. The ANSI C escape sequences are recognised within the <i>characters</i>.</dd> 
<dt><b>'</b>characters<b>'</b></dt> 
<dd>A character or string enclosed in single quotes is matched literally, as above.</dd> 
<dt><b>[</b>characters<b>]</b></dt> 
<dd>A set of characters enclosed in square brackets matches any single character from the set, with escape characters recognised as above. If the set begins with an uparrow (^) then the set is negated (the element matches any character <i>not</i> in the set). Any pair of characters separated with a dash (-) represents the range of characters from the first to the second, inclusive. A single alphabetic character or underscore is matched by the following set. <pre>    [a-zA-Z_]
    </pre> Similarly, the following matches any single non-digit character. <pre>    [^0-9]
    </pre> </dd> 
<dt><b>.</b></dt> 
<dd>A dot matches any character. Note that the only time this fails is at the end of file, where there is no character to match.</dd> 
<dt><b>(</b> pattern <b>)</b></dt> 
<dd>Parentheses are used for grouping (modifying the precedence of the operators described below).</dd> 
<dt><b>{</b> action <b>}</b></dt> 
<dd>Curly braces surround actions. The action is arbitrary C source code to be executed at the end of matching. Any braces within the action must be properly nested. Any input text that was matched before the action and delimited by angle brackets (see below) is made available within the action as the contents of the character array <i>yytext</i>. The length of (number of characters in) <i>yytext</i> is available in the variable <i>yyleng</i>. (These variable names are historical; see <i><a href="/docs/linux/man/1-lex/">lex</a></i>(1).)</dd> 
<dt><b>&lt;</b></dt> 
<dd>An opening angle bracket always matches (consuming no input) and causes the parser to begin accumulating matched text. This text will be made available to actions in the variable <i>yytext</i>.</dd> 
<dt><b>&gt;</b></dt> 
<dd>A closing angle bracket always matches (consuming no input) and causes the parser to stop accumulating text for <i>yytext</i>.</dd>
</dl>
<p>The above <i>element</i>s can be made optional and/or repeatable with the following suffixes:</p>
<dl> 
<dt>element <b>?</b></dt> 
<dd>The element is optional. If present on the input, it is consumed and the match succeeds. If not present on the input, no text is consumed and the match succeeds anyway.</dd> 
<dt>element <b>+</b></dt> 
<dd>The element is repeatable. If present on the input, one or more occurrences of <i>element</i> are consumed and the match succeeds. If no occurrences of <i>element</i> are present on the input, the match fails.</dd> 
<dt>element <b>*</b></dt> 
<dd>The element is optional and repeatable. If present on the input, one or more occurrences of <i>element</i> are consumed and the match succeeds. If no occurrences of <i>element</i> are present on the input, the match succeeds anyway.</dd>
</dl>
<p>The above elements and suffixes can be converted into predicates (that match arbitrary input text and subsequently succeed or fail <i>without</i> consuming that input) with the following prefixes:</p>
<dl> 
<dt><b>&amp;</b> element</dt> 
<dd>The predicate succeeds only if <i>element</i> can be matched. Input text scanned while matching <i>element</i> is not consumed from the input and remains available for subsequent matching.</dd> 
<dt><b>!</b> element</dt> 
<dd>The predicate succeeds only if <i>element</i> cannot be matched. Input text scanned while matching <i>element</i> is not consumed from the input and remains available for subsequent matching. A popular idiom is <pre>    !.
    </pre> which matches the end of file, after the last character of the input has already been consumed.</dd>
</dl>
<p>A special form of the '&amp;' predicate is provided:</p>
<dl> 
<dt><b>&amp;</b>{ expression }</dt> 
<dd>In this predicate the simple C <i>expression</i> (<b>not</b> statement) is evaluated immediately when the parser reaches the predicate. If the <i>expression</i> yields non-zero (true) the 'match' succeeds and the parser continues with the next element in the pattern. If the <i>expression</i> yields zero (false) the 'match' fails and the parser backs up to look for an alternative parse of the input.</dd>
</dl>
<p>Several elements (with or without prefixes and suffixes) can be combined into a <i>sequence</i> by writing them one after the other. The entire sequence matches only if each individual element within it matches, from left to right.</p>
<p>Sequences can be separated into disjoint alternatives by the alternation operator '/'.</p>
<dl> 
<dt>sequence-1 <b>/</b> sequence-2 <b>/</b> ... <b>/</b> sequence-N</dt> 
<dd>Each sequence is tried in turn until one of them matches, at which time matching for the overall pattern succeeds. If none of the sequences matches then the match of the overall pattern fails.</dd>
</dl>
<p>Finally, the pound sign (#) introduces a comment (discarded) that continues until the end of the line.</p>
<p>To summarise the above, the parser tries to match the input text against a pattern containing literals, names (representing other rules), and various operators (written as prefixes, suffixes, juxtaposition for sequencing and and infix alternation operator) that modify how the elements within the pattern are matched. Matches are made from left to right, 'descending' into named sub-rules as they are encountered. If the matching process fails, the parser 'back tracks' ('rewinding' the input appropriately in the process) to find the nearest alternative 'path' through the grammar. In other words the parser performs a depth-first, left-to-right search for the first successfully-matching path through the rules. If found, the actions along the successful path are executed (in the order they were encountered).</p>
<p>Note that predicates are evaluated <i>immediately</i> during the search for a successful match, since they contribute to the success or failure of the search. Actions, however, are evaluated only after a successful match has been found.</p> <h2>PEG GRAMMAR FOR PEG GRAMMARS</h2>
<p>The grammar for <i>peg</i> grammars is shown below. This will both illustrate and formalise the above description.</p>
<pre>    Grammar         &lt;- Spacing Definition+ EndOfFile
    
    Definition      &lt;- Identifier LEFTARROW Expression
    Expression      &lt;- Sequence ( SLASH Sequence )*
    Sequence        &lt;- Prefix*
    Prefix          &lt;- AND Action
                     / ( AND | NOT )? Suffix
    Suffix          &lt;- Primary ( QUERY / STAR / PLUS )?
    Primary         &lt;- Identifier !LEFTARROW
                     / OPEN Expression CLOSE
                     / Literal
                     / Class
                     / DOT
                     / Action
                     / BEGIN
                     / END
    
    Identifier      &lt;- &lt; IdentStart IdentCont* &gt; Spacing
    IdentStart      &lt;- [a-zA-Z_]
    IdentCont       &lt;- IdentStart / [0-9]
    Literal         &lt;- ['] &lt; ( !['] Char  )* &gt; ['] Spacing
                     / [&quot;] &lt; ( ![&quot;] Char  )* &gt; [&quot;] Spacing
    Class           &lt;- '[' &lt; ( !']' Range )* &gt; ']' Spacing
    Range           &lt;- Char '-' Char / Char
    Char            &lt;- '\\' [abefnrtv'&quot;\[\]\\]
                     / '\\' [0-3][0-7][0-7]
                     / '\\' [0-7][0-7]?
                     / '\\' '-'
                     / !'\\' .
    LEFTARROW       &lt;- '&lt;-' Spacing
    SLASH           &lt;- '/' Spacing
    AND             &lt;- '&amp;' Spacing
    NOT             &lt;- '!' Spacing
    QUERY           &lt;- '?' Spacing
    STAR            &lt;- '*' Spacing
    PLUS            &lt;- '+' Spacing
    OPEN            &lt;- '(' Spacing
    CLOSE           &lt;- ')' Spacing
    DOT             &lt;- '.' Spacing
    Spacing         &lt;- ( Space / Comment )*
    Comment         &lt;- '#' ( !EndOfLine . )* EndOfLine
    Space           &lt;- ' ' / '\t' / EndOfLine
    EndOfLine       &lt;- '\r\n' / '\n' / '\r'
    EndOfFile       &lt;- !.
    Action          &lt;- '{' &lt; [^}]* &gt; '}' Spacing
    BEGIN           &lt;- '&lt;' Spacing
    END             &lt;- '&gt;' Spacing
</pre> <h2>LEG GRAMMARS</h2>
<p><i>leg</i> is a variant of <i>peg</i> that adds some features of <i><a href="/docs/linux/man/1-lex/">lex</a></i>(1) and <i><a href="/docs/linux/man/1-yacc/">yacc</a></i>(1). It differs from <i>peg</i> in the following ways.</p>
<dl> 
<dt><b>%{ </b><i>text...</i><b> %}</b></dt> 
<dd>A declaration section can appear anywhere that a rule definition is expected. The <i>text</i> between the delimiters '%{' and '%}' is copied verbatim to the generated C parser code <i>before</i> the code that implements the parser itself.</dd> 
<dt><i>name </i><b>=</b><i> pattern</i></dt> 
<dd>The 'assignment' operator replaces the left arrow operator '&lt;-'.</dd> 
<dt><b>rule-name</b></dt> 
<dd>Hyphens can appear as letters in the names of rules. Each hyphen is converted into an underscore in the generated C source code. A single hyphen '-' is a legal rule name. <pre>    -       = [ \t\n\r]*
    number  = [0-9]+                 -
    name    = [a-zA-Z_][a-zA_Z_0-9]* -
    l-paren = '('                    -
    r-paren = ')'                    -
    </pre> This example shows how ignored whitespace can be obvious when reading the grammar and yet unobtrusive when placed liberally at the end of every rule associated with a lexical element.</dd> 
<dt><i>seq-1 </i><b>|</b><i> seq-2</i></dt> 
<dd>The alternation operator is vertical bar '|' rather than forward slash '/'. The <i>peg</i> rule <pre>    name &lt;- sequence-1
          / sequence-2
          / sequence-3
    </pre> is therefore written <pre>    name = sequence-1
         | sequence-2
         | sequence-3
         ;
    </pre> in <i>leg</i> (with the final semicolon being optional, as described next).</dd> 
<dt><i>@{ action }</i></dt> 
<dd>Actions prefixed with an 'at' symbol will be performed during parsing, at the time they are encountered while matching the input text with a rule. Because of back-tracking in the PEG parsing algorithm, actions prefixed with '@' might be performed multiple times for the same input text. (The usual behviour of actions is that they are saved up until matching is complete, and then those that are part of the final derivation are performed in left-to-right order.) The variable <i>yytext</i> is available within these actions.</dd> 
<dt><i>exp</i><b> ~</b><i> { action }</i></dt> 
<dd>A postfix operator <b>~</b><i>{ action }</i> can be placed after any expression and will behave like a normal action (arbitrary C code) except that it is invoked only when <i>exp</i> fails. It binds less tightly than any other operator except alternation and sequencing, and is intended to make error handling and recovery code easier to write. Note that <i>yytext</i> and <i>yyleng</i> are not available inside these actions, but the pointer variable <i>yy</i> is available to give the code access to any user-defined members of the parser state (see &quot;CUSTOMISING THE PARSER&quot; below). Note also that <i>exp</i> is always a single expression; to invoke an error action for any failure within a sequence, parentheses must be used to group the sequence into a single expression. <pre>    rule = e1 e2 e3 ~{ error(&quot;e[12] ok; e3 has failed&quot;); }
         | ...
    rule = (e1 e2 e3) ~{ error(&quot;one of e[123] has failed&quot;); }
         | ...</pre> </dd> 
<dt><i>pattern </i><b>;</b></dt> 
<dd>A semicolon punctuator can optionally terminate a <i>pattern</i>.</dd> 
<dt><b>%%</b><i> text...</i></dt> 
<dd>A double percent '%%' terminates the rules (and declarations) section of the grammar. All <i>text</i> following '%%' is copied verbatim to the generated C parser code <i>after</i> the parser implementation code.</dd> 
<dt><b>$$ =</b><i> value</i></dt> 
<dd>A sub-rule can return a semantic <i>value</i> from an action by assigning it to the pseudo-variable '$$'. All semantic values must have the same type (which defaults to 'int'). This type can be changed by defining YYSTYPE in a declaration section.</dd> 
<dt><i>identifier</i><b>:</b><i>name</i></dt> 
<dd>The semantic value returned (by assigning to '$$') from the sub-rule <i>name</i> is associated with the <i>identifier</i> and can be referred to in subsequent actions.</dd>
</dl>
<p>The desk calculator example below illustrates the use of '$$' and ':'.</p> <h2>LEG EXAMPLE: A DESK CALCULATOR</h2>
<p>The extensions in <i>leg</i> described above allow useful parsers and evaluators (including declarations, grammar rules, and supporting C functions such as 'main') to be kept within a single source file. To illustrate this we show a simple desk calculator supporting the four common arithmetic operators and named variables. The intermediate results of arithmetic evaluation will be accumulated on an implicit stack by returning them as semantic values from sub-rules.</p>
<pre>    %{
    #include &lt;stdio.h&gt;     /* printf() */
    #include &lt;stdlib.h&gt;    /* atoi() */
    int vars[26];
    %}
    
    Stmt    = - e:Expr EOL                  { printf(&quot;%d\n&quot;, e); }
            | ( !EOL . )* EOL               { printf(&quot;error\n&quot;); }
    
    Expr    = i:ID ASSIGN s:Sum             { $$ = vars[i] = s; }
            | s:Sum                         { $$ = s; }
    
    Sum     = l:Product
                    ( PLUS  r:Product       { l += r; }
                    | MINUS r:Product       { l -= r; }
                    )*                      { $$ = l; }
    
    Product = l:Value
                    ( TIMES  r:Value        { l *= r; }
                    | DIVIDE r:Value        { l /= r; }
                    )*                      { $$ = l; }
    
    Value   = i:NUMBER                      { $$ = atoi(yytext); }
            | i:ID !ASSIGN                  { $$ = vars[i]; }
            | OPEN i:Expr CLOSE             { $$ = i; }
    
    NUMBER  = &lt; [0-9]+ &gt;    -               { $$ = atoi(yytext); }
    ID      = &lt; [a-z]  &gt;    -               { $$ = yytext[0] - 'a'; }
    ASSIGN  = '='           -
    PLUS    = '+'           -
    MINUS   = '-'           -
    TIMES   = '*'           -
    DIVIDE  = '/'           -
    OPEN    = '('           -
    CLOSE   = ')'           -
    
    -       = [ \t]*
    EOL     = '\n' | '\r\n' | '\r' | ';'
    
    %%
    
    int main()
    {
      while (yyparse())
        ;
      return 0;
    }
</pre> <h2>LEG GRAMMAR FOR LEG GRAMMARS</h2>
<p>The grammar for <i>leg</i> grammars is shown below. This will both illustrate and formalise the above description.</p>
<pre>    grammar =       -
                    ( declaration | definition )+
                    trailer? end-of-file
    
    declaration =   '%{' &lt; ( !'%}' . )* &gt; RPERCENT
    
    trailer =       '%%' &lt; .* &gt;
    
    definition =    identifier EQUAL expression SEMICOLON?
    
    expression =    sequence ( BAR sequence )*
    
    sequence =      error+
    
    error =         prefix ( TILDE action )?
    prefix =        AND action
    |               ( AND | NOT )? suffix
    
    suffix =        primary ( QUERY | STAR | PLUS )?
    
    primary =       identifier COLON identifier !EQUAL
    |               identifier !EQUAL
    |               OPEN expression CLOSE
    |               literal
    |               class
    |               DOT
    |               action
    |               BEGIN
    |               END
    
    identifier =    &lt; [-a-zA-Z_][-a-zA-Z_0-9]* &gt; -
    
    literal =       ['] &lt; ( !['] char )* &gt; ['] -
    |               [&quot;] &lt; ( ![&quot;] char )* &gt; [&quot;] -
    
    class =         '[' &lt; ( !']' range )* &gt; ']' -
    
    range =         char '-' char | char
    
    char =          '\\' [abefnrtv'&quot;\[\]\\]
    |               '\\' [0-3][0-7][0-7]
    |               '\\' [0-7][0-7]?
    |               !'\\' .
    
    action =        '{' &lt; braces* &gt; '}' -
    
    braces =        '{' braces* '}'
    |               !'}' .
    
    EQUAL =         '=' -
    COLON =         ':' -
    SEMICOLON =     ';' -
    BAR =           '|' -
    AND =           '&amp;' -
    NOT =           '!' -
    QUERY =         '?' -
    STAR =          '*' -
    PLUS =          '+' -
    OPEN =          '(' -
    CLOSE =         ')' -
    DOT =           '.' -
    BEGIN =         '&lt;' -
    END =           '&gt;' -
    TILDE =         '~' -
    RPERCENT =      '%}' -
    - =             ( space | comment )*
    space =         ' ' | '\t' | end-of-line
    comment =       '#' ( !end-of-line . )* end-of-line
    end-of-line =   '\r\n' | '\n' | '\r'
    end-of-file =   !.
</pre> <h2>CUSTOMISING THE PARSER</h2>
<p>The following symbols can be redefined in declaration sections to modify the generated parser code.</p>
<dl> 
<dt><b>YYSTYPE</b></dt> 
<dd>The semantic value type. The pseudo-variable '$$' and the identifiers 'bound' to rule results with the colon operator ':' should all be considered as being declared to have this type. The default value is 'int'.</dd> 
<dt><b>YYPARSE</b></dt> 
<dd>The name of the main entry point to the parser. The default value is 'yyparse'.</dd> 
<dt><b>YYPARSEFROM</b></dt> 
<dd>The name of an alternative entry point to the parser. This function expects one argument: the function corresponding to the rule from which the search for a match should begin. The default is 'yyparsefrom'. Note that yyparse() is defined as <pre>    int yyparse() { return yyparsefrom(yy_foo); }
    </pre> where 'foo' is the name of the first rule in the grammar.</dd> 
<dt><b>YY_INPUT(</b><i>buf</i><b>,</b><i> result</i><b>,</b><i> max_size</i><b>)</b></dt> 
<dd>This macro is invoked by the parser to obtain more input text. <i>buf</i> points to an area of memory that can hold at most <i>max_size</i> characters. The macro should copy input text to <i>buf</i> and then assign the integer variable <i>result</i> to indicate the number of characters copied. If no more input is available, the macro should assign 0 to <i>result</i>. By default, the YY_INPUT macro is defined as follows. <pre>    #define YY_INPUT(buf, result, max_size)        \
    {                                              \
      int yyc= getchar();                          \
      result= (EOF == yyc) ? 0 : (*(buf)= yyc, 1); \
    }
    </pre> Note that if YY_CTX_LOCAL is defined (see below) then an additional first argument, containing the parser context, is passed to YY_INPUT.</dd> 
<dt><b>YY_DEBUG</b></dt> 
<dd>If this symbols is defined then additional code will be included in the parser that prints vast quantities of arcane information to the standard error while the parser is running.</dd> 
<dt><b>YY_BEGIN</b></dt> 
<dd>This macro is invoked to mark the start of input text that will be made available in actions as 'yytext'. This corresponds to occurrences of '&lt;' in the grammar. These are converted into predicates that are expected to succeed. The default definition <pre>    #define YY_BEGIN (yybegin= yypos, 1)
    </pre> therefore saves the current input position and returns 1 ('true') as the result of the predicate.</dd> 
<dt><b>YY_END</b></dt> 
<dd>This macros corresponds to '&gt;' in the grammar. Again, it is a predicate so the default definition saves the input position before 'succeeding'. <pre>    #define YY_END (yyend= yypos, 1)
    </pre> </dd> 
<dt><b>YY_PARSE(</b><i>T</i><b>)</b></dt> 
<dd>This macro declares the parser entry points (yyparse and yyparsefrom) to be of type <i>T</i>. The default definition <pre>    #define YY_PARSE(T) T
    </pre> leaves yyparse() and yyparsefrom() with global visibility. If they should not be externally visible in other source files, this macro can be redefined to declare them 'static'. <pre>    #define YY_PARSE(T) static T
    </pre> </dd> 
<dt><b>YY_CTX_LOCAL</b></dt> 
<dd>If this symbol is defined during compilation of a generated parser then global parser state will be kept in a structure of type 'yycontext' which can be declared as a local variable. This allows multiple instances of parsers to coexist and to be thread-safe. The parsing function <i>yyparse</i>() will be declared to expect a first argument of type 'yycontext *', an instance of the structure holding the global state for the parser. This instance must be allocated and initialised to zero by the client. A trivial but complete example is as follows. <pre>    #include &lt;stdio.h&gt;
    #define YY_CTX_LOCAL
    #include &quot;the-generated-parser.peg.c&quot;
    int main()
    {
      yycontext ctx;
      memset(&amp;ctx, 0, sizeof(yycontext));
      while (yyparse(&amp;ctx));
      return 0;
    }
    </pre> Note that if this symbol is undefined then the compiled parser will statically allocate its global state and will be neither reentrant nor thread-safe. Note also that the parser yycontext structure is initialised automatically the first time <i>yyparse</i>() is called; this structure <b>must</b> therefore be properly initialised to zero before the first call to <i>yyparse</i>().</dd> 
<dt><b>YY_CTX_MEMBERS</b></dt> 
<dd>If YY_CTX_LOCAL is defined (see above) then the macro YY_CTX_MEMBERS can be defined to expand to any additional member field declarations that the client would like included in the declaration of the 'yycontext' structure type. These additional members are otherwise ignored by the generated parser. The instance of 'yycontext' associated with the currently-active parser is available within actions as the pointer variable <i>yy</i>.</dd> 
<dt><b>YY_BUFFER_SIZE</b></dt> 
<dd>The initial size of the text buffer, in bytes. The default is 1024 and the buffer size is doubled whenever required to meet demand during parsing. An application that typically parses much longer strings could increase this to avoid unnecessary buffer reallocation.</dd> 
<dt><b>YY_STACK_SIZE</b></dt> 
<dd>The initial size of the variable and action stacks. The default is 128, which is doubled whenever required to meet demand during parsing. Applications that have deep call stacks with many local variables, or that perform many actions after a single successful match, could increase this to avoid unnecessary buffer reallocation.</dd> 
<dt><b>YY_MALLOC(</b><i>YY</i><b>,</b><i> SIZE</i><b>)</b></dt> 
<dd>The memory allocator for all parser-related storage. The parameters are the current yycontext structure and the number of bytes to allocate. The default definition is: malloc(<i>SIZE</i>)</dd> 
<dt><b>YY_REALLOC(</b><i>YY</i><b>,</b><i> PTR</i><b>,</b><i> SIZE</i><b>)</b></dt> 
<dd>The memory reallocator for dynamically-grown storage (such as text buffers and variable stacks). The parameters are the current yycontext structure, the previously-allocated storage, and the number of bytes to which that storage should be grown. The default definition is: realloc(<i>PTR</i>,<i> SIZE</i>)</dd> 
<dt><b>YY_FREE(</b><i>YY</i><b>,</b><i> PTR</i><b>)</b></dt> 
<dd>The memory deallocator. The parameters are the current yycontext structure and the storage to deallocate. The default definition is: free(<i>PTR</i>)</dd> 
<dt><b>YYRELEASE</b></dt> 
<dd>The name of the function that releases all resources held by a yycontext structure. The default value is 'yyrelease'.</dd>
</dl>
<p>The following variables can be referred to within actions.</p>
<dl> 
<dt><b>char *yybuf</b></dt> 
<dd>This variable points to the parser's input buffer used to store input text that has not yet been matched.</dd> 
<dt><b>int yypos</b></dt> 
<dd>This is the offset (in yybuf) of the next character to be matched and consumed.</dd> 
<dt><b>char *yytext</b></dt> 
<dd>The most recent matched text delimited by '&lt;' and '&gt;' is stored in this variable.</dd> 
<dt><b>int yyleng</b></dt> 
<dd>This variable indicates the number of characters in 'yytext'.</dd> 
<dt><b>yycontext *yy</b></dt> 
<dd>This variable points to the instance of 'yycontext' associated with the currently-active parser.</dd>
</dl>
<p>Programs that wish to release all the resources associated with a parser can use the following function.</p>
<dl> 
<dt><b>yyrelease(yycontext</b><i>*</i><b>yy</b><i>)</i></dt> 
<dd>Returns all parser-allocated storage associated with <i>yy</i> to the system. The storage will be reallocated on the next call to <i>yyparse</i>().</dd>
</dl>
<p>Note that the storage for the yycontext structure itself is never allocated or reclaimed implicitly. The application must allocate these structures in automatic storage, or use <i>calloc</i>() and <i>free</i>() to manage them explicitly. The example in the following section demonstrates one approach to resource management.</p> <h2>LEG EXAMPLE: EXTENDING THE PARSER'S CONTEXT</h2>
<p>The <i>yy</i> variable passed to actions contains the state of the parser plus any additional fields defined by YY_CTX_MEMBERS. Theses fields can be used to store application-specific information that is global to a particular call of <i>yyparse</i>(). A trivial but complete <i>leg</i> example follows in which the yycontext structure is extended with a <i>count</i> of the number of newline characters seen in the input so far (the grammar otherwise consumes and ignores the entire input). The caller of <i>yyparse</i>() uses <i>count</i> to print the number of lines of input that were read.</p>

<pre>    %{
    #define YY_CTX_LOCAL 1
    #define YY_CTX_MEMBERS \
      int count;
    %}
    Char    = ('\n' | '\r\n' | '\r')        { yy-&gt;count++ }
            | .
    %%
    #include &lt;stdio.h&gt;
    #include &lt;string.h&gt;
    int main()
    {
        /* create a local parser context in automatic storage */
        yycontext yy;
        /* the context *must* be initialised to zero before first use*/
        memset(&amp;yy, 0, sizeof(yy));
        while (yyparse(&amp;yy))
            ;
        printf(&quot;%d newlines\n&quot;, yy.count);
        /* release all resources associated with the context */
        yyrelease(&amp;yy);
        return 0;
    }
</pre> <h2>DIAGNOSTICS</h2>
<p><i>peg</i> and <i>leg</i> warn about the following conditions while converting a grammar into a parser.</p>
<dl> 
<dt><b>syntax error</b></dt> 
<dd>The input grammar was malformed in some way. The error message will include the text about to be matched (often backed up a huge amount from the actual location of the error) and the line number of the most recently considered character (which is often the real location of the problem).</dd> 
<dt><b>rule 'foo' used but not defined</b></dt> 
<dd>The grammar referred to a rule named 'foo' but no definition for it was given. Attempting to use the generated parser will likely result in errors from the linker due to undefined symbols associated with the missing rule.</dd> 
<dt><b>rule 'foo' defined but not used</b></dt> 
<dd>The grammar defined a rule named 'foo' and then ignored it. The code associated with the rule is included in the generated parser which will in all other respects be healthy.</dd> 
<dt><b>possible infinite left recursion in rule 'foo'</b></dt> 
<dd>There exists at least one path through the grammar that leads from the rule 'foo' back to (a recursive invocation of) the same rule without consuming any input.</dd>
</dl>
<p>Left recursion, especially that found in standards documents, is often 'direct' and implies trivial repetition.</p>
<pre>    # (6.7.6)
    direct-abstract-declarator =
        LPAREN abstract-declarator RPAREN
    |   direct-abstract-declarator? LBRACKET assign-expr? RBRACKET
    |   direct-abstract-declarator? LBRACKET STAR RBRACKET
    |   direct-abstract-declarator? LPAREN param-type-list? RPAREN
</pre><p>The recursion can easily be eliminated by converting the parts of the pattern following the recursion into a repeatable suffix.</p><pre>    
    # (6.7.6)
    direct-abstract-declarator =
        direct-abstract-declarator-head?
        direct-abstract-declarator-tail*
    
    direct-abstract-declarator-head =
        LPAREN abstract-declarator RPAREN
    
    direct-abstract-declarator-tail =
        LBRACKET assign-expr? RBRACKET
    |   LBRACKET STAR RBRACKET
    |   LPAREN param-type-list? RPAREN
</pre> <h2>CAVEATS</h2>
<p>A parser that accepts empty input will <i>always</i> succeed. Consider the following example, not atypical of a first attempt to write a PEG-based parser:</p>
<pre>    Program = Expression*
    Expression = &quot;whatever&quot;
    %%
    int main() {
      while (yyparse())
        puts(&quot;success!&quot;);
      return 0;
    }
</pre>
<p>This program loops forever, no matter what (if any) input is provided on stdin. Many fixes are possible, the easiest being to insist that the parser always consumes some non-empty input. Changing the first line to</p>
<pre>    Program = Expression+
</pre>
<p>accomplishes this. If the parser is expected to consume the entire input, then explicitly requiring the end-of-file is also highly recommended:</p>
<pre>    Program = Expression+ !.
</pre>
<p>This works because the parser will only fail to match (&quot;!&quot; predicate) any character at all (&quot;.&quot; expression) when it attempts to read beyond the end of the input.</p> <h2>BUGS</h2>
<p>You have to type 'man peg' to read the manual page for <i>leg</i>(1).</p>
<p>The 'yy' and 'YY' prefixes cannot be changed.</p>
<p>Left recursion is detected in the input grammar but is not handled correctly in the generated parser.</p>
<p>Diagnostics for errors in the input grammar are obscure and not particularly helpful.</p>
<p>The operators <b>!</b> and <b>~</b> should really be named the other way around.</p>
<p>Several commonly-used <i><a href="/docs/linux/man/1-lex/">lex</a></i>(1) features (yywrap(), yyin, etc.) are completely absent.</p>
<p>The generated parser does not contain '#line' directives to direct C compiler errors back to the grammar description when appropriate.</p> <h2>SEE ALSO</h2>
<p>D. Val Schorre, <i>META II, a syntax-oriented compiler writing language,</i> 19th ACM National Conference, 1964, pp. 41.301--41.311. Describes a self-implementing parser generator for analytic grammars with no backtracking.</p>
<p>Alexander Birman, <i>The TMG Recognition Schema,</i> Ph.D. dissertation, Princeton, 1970. A mathematical treatment of the power and complexity of recursive-descent parsing with backtracking.</p>
<p>Bryan Ford, <i>Parsing Expression Grammars: A Recognition-Based Syntactic Foundation,</i> ACM SIGPLAN Symposium on Principles of Programming Languages, 2004. Defines PEGs and analyses them in relation to context-free and regular grammars. Introduces the syntax adopted in <i>peg</i>.</p>
<p>The standard Unix utilities <i><a href="/docs/linux/man/1-lex/">lex</a></i>(1) and <i><a href="/docs/linux/man/1-yacc/">yacc</a></i>(1) which influenced the syntax and features of <i>leg</i>.</p>
<p>The source code for <i>peg</i> and <i>leg</i> whose grammar parsers are written using themselves.</p>
<p>The latest version of this software and documentation:</p>
<pre>    http://piumarta.com/software/peg
</pre> <h2>AUTHOR</h2>
<p><i>peg</i>, <i>leg</i> and this manual page were written by Ian Piumarta (first-name at last-name dot com) while investigating the viability of regular and parsing-expression grammars for efficiently extracting type and signature information from C header files.</p>
<p>Please send bug reports and suggestions for improvements to the author at the above address.</p>
