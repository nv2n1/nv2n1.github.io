---
title: "Parse::Yapp(3)"
name: "parse-yapp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-yapp/"
description: "Parse::Yapp – Perl extension for generating and using LALR parsers."
---

<p>Parse::Yapp – Perl extension for generating and using LALR parsers.</p> <h2>SYNOPSIS</h2>
<pre><code>  yapp -m MyParser grammar_file.yp
  ...
  use MyParser;
  $parser=new MyParser();
  $value=$parser-&gt;YYParse(yylex =&gt; \&amp;lexer_sub, yyerror =&gt; \&amp;error_sub);
  $nberr=$parser-&gt;YYNberr();
  $parser-&gt;YYData-&gt;{DATA}= [ 'Anything', 'You Want' ];
  $data=$parser-&gt;YYData-&gt;{DATA}[0];</code></pre><h2>DESCRIPTION</h2>
<p>Parse::Yapp (Yet Another Perl Parser compiler) is a collection of modules that let you generate and use yacc like thread safe (reentrant) parsers with perl object oriented interface.</p>
<p>The script yapp is a front-end to the Parse::Yapp module and let you easily create a Perl OO parser from an input grammar file.</p> <h3>The Grammar file</h3>
<dl> 
<dt>&quot;Comments&quot;</dt> 
<dd>Through all your files, comments are either Perl style, introduced by <i>#</i> up to the end of line, or C style, enclosed between <i>/*</i> and <i>*/</i>.</dd> 
<dt>&quot;Tokens and string literals&quot;</dt> 
<dd>Through all the grammar files, two kind of symbols may appear: <i>Non-terminal</i> symbols, called also <i>left-hand-side</i> symbols, which are the names of your rules, and <i>Terminal</i> symbols, called also <i>Tokens</i>. <p>Tokens are the symbols your lexer function will feed your parser with (see below). They are of two flavours: symbolic tokens and string literals.</p> <p>Non-terminals and symbolic tokens share the same identifier syntax:</p>  <pre>                [A-Za-z][A-Za-z0-9_]*
    </pre> <p>String literals are enclosed in single quotes and can contain almost anything. They will be output to your parser file double-quoted, making any special character as such. '&quot;', '$' and '@' will be automatically quoted with '\', making their writing more natural. On the other hand, if you need a single quote inside your literal, just quote it with '\'.</p> <p>You cannot have a literal <i>'error'</i> in your grammar as it would confuse the driver with the <i>error</i> token. Use a symbolic token instead. In case you inadvertently use it, this will produce a warning telling you you should have written it <i>error</i> and will treat it as if it were the <i>error</i> token, which is certainly NOT what you meant.</p> </dd> 
<dt>&quot;Grammar file syntax&quot;</dt> 
<dd>It is very close to yacc syntax (in fact, <i>Parse::Yapp</i> should compile a clean <i>yacc</i> grammar without any modification, whereas the opposite is not true). <p>This file is divided in three sections, separated by &quot;%%&quot;:</p>  <pre>        header section
        %%
        rules section
        %%
        footer section
    </pre> </dd>
</dl> <dl> 
<dt><b>The Header Section</b> section may optionally contain:</dt> 

</dl> <ul> <li>One or more code blocks enclosed inside &quot;%{&quot; and &quot;%}&quot; just like in yacc. They may contain any valid Perl code and will be copied verbatim at the very beginning of the parser module. They are not as useful as they are in yacc, but you can use them, for example, for global variable declarations, though you will notice later that such global variables can be avoided to make a reentrant parser module.</li> <li>Precedence declarations, introduced by %left, %right and %nonassoc specifying associativity, followed by the list of tokens or litterals having the same precedence and associativity. The precedence being the latter declared will be having the highest level. (see the yacc or bison manuals for a full explanation of how they work, as they are implemented exactly the same way in Parse::Yapp)</li> <li>%start followed by a rule's left hand side, declaring this rule to be the starting rule of your grammar. The default, when %start is not used, is the first rule in your grammar section.</li> <li>%token followed by a list of symbols, forcing them to be recognized as tokens, generating a syntax error if used in the left hand side of a rule declaration. Note that in Parse::Yapp, you <i>don't</i> need to declare tokens as in yacc: any symbol not appearing as a left hand side of a rule is considered to be a token. Other yacc declarations or constructs such as %type and %union are parsed but (almost) ignored.</li> <li>%expect followed by a number, suppress warnings about number of Shift/Reduce conflicts when both numbers match, a la bison.</li>
</ul>  
<dl> 
<dt><b>The Rule Section</b> contains your grammar rules:</dt> 
<dd>A rule is made of a left-hand-side symbol, followed by a ':' and one or more right-hand-sides separated by '|' and terminated by a ';':  <pre>    exp:    exp '+' exp
        |   exp '-' exp
        ;
    </pre> <p>A right hand side may be empty:</p>  <pre>    input:  #empty
        |   input line
        ;
    </pre> <p>(if you have more than one empty rhs, Parse::Yapp will issue a warning, as this is usually a mistake, and you will certainly have a reduce/reduce conflict)</p> <p>A rhs may be followed by an optional %prec directive, followed by a token, giving the rule an explicit precedence (see yacc manuals for its precise meaning) and optional semantic action code block (see below).</p>  <pre>    exp:   '-' exp %prec NEG { -$_[1] }
        |  exp '+' exp       { $_[1] + $_[3] }
        |  NUM
        ;
    </pre> <p>Note that in Parse::Yapp, a lhs <i>cannot</i> appear more than once as a rule name (This differs from yacc).</p> </dd> 
<dt>&quot;The footer section&quot;</dt> 
<dd>may contain any valid Perl code and will be appended at the very end of your parser module. Here you can write your lexer, error report subs and anything relevant to you parser.</dd> 
<dt>&quot;Semantic actions&quot;</dt> 
<dd>Semantic actions are run every time a <i>reduction</i> occurs in the parsing flow and they must return a semantic value. <p>They are (usually, but see below &quot;In rule actions&quot;) written at the very end of the rhs, enclosed with &quot;{ }&quot;, and are copied verbatim to your parser file, inside of the rules table.</p> <p>Be aware that matching braces in Perl is much more difficult than in C: inside strings they don't need to match. While in C it is very easy to detect the beginning of a string construct, or a single character, it is much more difficult in Perl, as there are so many ways of writing such literals. So there is no check for that today. If you need a brace in a double-quoted string, just quote it (&quot;\{&quot; or &quot;\}&quot;). For single-quoted strings, you will need to make a comment matching it <i>in the right order</i>. Sorry for the inconvenience.</p>  <pre>    {
        &quot;{ My string block }&quot;.
        &quot;\{ My other string block \}&quot;.
        qq/ My unmatched brace \} /.
        # Force the match: {
        q/ for my closing brace } /
        q/ My opening brace { /
        # must be closed: }
    }
    </pre> <p>All of these constructs should work.</p> <p>In Parse::Yapp, semantic actions are called like normal Perl sub calls, with their arguments passed in @_, and their semantic value are their return values.</p> <p>$_[1] to $_[n] are the parameters just as $1 to $n in yacc, while $_[0] is the parser object itself.</p> <p>Having $_[0] being the parser object itself allows you to call parser methods. That's how the yacc macros are implemented:</p>  <pre>        yyerrok is done by calling $_[0]-&gt;YYErrok
        YYERROR is done by calling $_[0]-&gt;YYError
        YYACCEPT is done by calling $_[0]-&gt;YYAccept
        YYABORT is done by calling $_[0]-&gt;YYAbort
    </pre> <p>All those methods explicitly return <i>undef</i>, for convenience.</p>  <pre>    YYRECOVERING is done by calling $_[0]-&gt;YYRecovering
    </pre> <p>Four useful methods in error recovery sub</p>  <pre>    $_[0]-&gt;YYCurtok
    $_[0]-&gt;YYCurval
    $_[0]-&gt;YYExpect
    $_[0]-&gt;YYLexer
    </pre> <p>return respectively the current input token that made the parse fail, its semantic value (both can be used to modify their values too, but <i>know what you are doing</i>! See <i>Error reporting routine</i> section for an example), a list which contains the tokens the parser expected when the failure occurred and a reference to the lexer routine.</p> <p>Note that if &quot;$_[0]-&gt;YYCurtok&quot; is declared as a %nonassoc token, it can be included in &quot;$_[0]-&gt;YYExpect&quot; list whenever the input try to use it in an associative way. This is not a bug: the token IS expected to report an error if encountered.</p> <p>To detect such a thing in your error reporting sub, the following example should do the trick:</p>  <pre>        grep { $_[0]-&gt;YYCurtok eq $_ } $_[0]-&gt;YYExpect
    and do {
        #Non-associative token used in an associative expression
    };
    </pre> <p>Accessing semantics values on the left of your reducing rule is done through the method</p>  <pre>    $_[0]-&gt;YYSemval( index )
    </pre> <p>where index is an integer. Its value being <i>1 .. n</i> returns the same values than <i>$_</i><i>[1] .. </i><i>$_</i><i>[n]</i>, but <i>-n .. 0</i> returns values on the left of the rule being reduced (It is related to <i>$-n .. </i><i>$0</i><i> .. </i><i>$n</i><i></i> in yacc, but you cannot use <i></i><i>$_</i><i>[0]</i> or <i></i><i>$_</i><i>[-n]</i> constructs in Parse::Yapp for obvious reasons)</p> <p>There is also a provision for a user data area in the parser object, accessed by the method:</p>  <pre>    $_[0]-&gt;YYData
    </pre> <p>which returns a reference to an anonymous hash, which let you have all of your parsing data held inside the object (see the Calc.yp or ParseYapp.yp files in the distribution for some examples). That's how you can make you parser module reentrant: all of your module states and variables are held inside the parser object.</p> <p>Note: unfortunately, method calls in Perl have a lot of overhead, <br/> and when YYData is used, it may be called a huge number <br/> of times. If you are not a <i>real</i> purist, and efficiency <br/> is your concern, you may access directly the user-space <br/> in the object: $parser-&gt;{USER} which is a reference to an <br/> anonymous hash array, and then benchmark.</p> <p>If no action is specified for a rule, the equivalant of a default action is run, which returns the first parameter:</p>  <pre>   { $_[1] }
    </pre> </dd> 
<dt>&quot;In rule actions&quot;</dt> 
<dd>It is also possible to embed semantic actions inside of a rule:  <pre>    typedef:    TYPE { $type = $_[1] } identlist { ... } ;
    </pre> <p>When the Parse::Yapp's parser encounter such an embedded action, it modifies the grammar as if you wrote (although @x-1 is not a legal lhs value):</p>  <pre>    @x-1:   /* empty */ { $type = $_[1] };
    typedef:    TYPE @x-1 identlist { ... } ;
    </pre> <p>where <i>x</i> is a sequential number incremented for each &quot;in rule&quot; action, and <i>-1</i> represents the &quot;dot position&quot; in the rule where the action arises.</p> <p>In such actions, you can use <i>$_</i><i>[1]..$_[n]</i> variables, which are the semantic values on the left of your action.</p> <p>Be aware that the way Parse::Yapp modifies your grammar because of <i>in-rule actions</i> can produce, in some cases, spurious conflicts that wouldn't happen otherwise.</p> </dd> 
<dt>&quot;Generating the Parser Module&quot;</dt> 
<dd>Now that you grammar file is written, you can use yapp on it to generate your parser module:  <pre>    yapp -v Calc.yp
    </pre> <p>will create two files <i>Calc.pm</i>, your parser module, and <i>Calc.output</i> a verbose output of your parser rules, conflicts, warnings, states and summary.</p> <p>What your are missing now is a lexer routine.</p> </dd> 
<dt>&quot;The Lexer sub&quot;</dt> 
<dd>is called each time the parser need to read the next token. <p>It is called with only one argument that is the parser object itself, so you can access its methods, specially the</p>  <pre>    $_[0]-&gt;YYData
    </pre> <p>data area.</p> <p>It is its duty to return the next token and value to the parser. They &quot;must&quot; be returned as a list of two variables, the first one is the token known by the parser (symbolic or literal), the second one being anything you want (usually the content of the token, or the literal value) from a simple scalar value to any complex reference, as the parsing driver only uses it to call semantic actions:</p>  <pre>    ( 'NUMBER', $num )
or
    ( '&gt;=', '&gt;=' )
or
    ( 'ARRAY', [ @values ] )
    </pre> <p>When the lexer reach the end of input, it must return the '' empty token with an undef value:</p>  <pre>     ( '', undef )
    </pre> <p>Note that your lexer should <i>never</i> return 'error' as token value: for the driver, this is the error token used for error recovery and would lead to odd reactions.</p> <p>Now that you have your lexer written, maybe you will need to output meaningful error messages, instead of the default which is to print 'Parse error.' on STDERR.</p> <p>So you will need an Error reporting sub.</p> </dd> 
<dt>&quot;Error reporting routine&quot;</dt> 
<dd>If you want one, write it knowing that it is passed as parameter the parser object. So you can share information with the lexer routine quite easily. <p>You can also use the &quot;$_[0]-&gt;YYErrok&quot; method in it, which will resume parsing as if no error occurred. Of course, since the invalid token is still invalid, you're supposed to fix the problem by yourself.</p> <p>The method &quot;$_[0]-&gt;YYLexer&quot; may help you, as it returns a reference to the lexer routine, and can be called as</p>  <pre>    ($tok,$val)=&amp;{$_[0]-&gt;Lexer}
    </pre> <p>to get the next token and semantic value from the input stream. To make them current for the parser, use:</p>  <pre>    ($_[0]-&gt;YYCurtok, $_[0]-&gt;YYCurval) = ($tok, $val)
    </pre> <p>and know what you're doing...</p> </dd> 
<dt>&quot;Parsing&quot;</dt> 
<dd>Now you've got everything to do the parsing. <p>First, use the parser module:</p>  <pre>    use Calc;
    </pre> <p>Then create the parser object:</p>  <pre>    $parser=new Calc;
    </pre> <p>Now, call the YYParse method, telling it where to find the lexer and error report subs:</p>  <pre>    $result=$parser-&gt;YYParse(yylex =&gt; \&amp;Lexer,
                           yyerror =&gt; \&amp;ErrorReport);
    </pre> <p>(assuming Lexer and ErrorReport subs have been written in your current package)</p> <p>The order in which parameters appear is unimportant.</p> <p>Et voila.</p> <p>The YYParse method will do the parse, then return the last semantic value returned, or &quot;undef&quot; if error recovery cannot recover.</p> <p>If you need to be sure the parse has been successful (in case your last returned semantic value <i>is</i> &quot;undef&quot;), make a call to:</p>  <pre>    $parser-&gt;YYNberr()
    </pre> <p>which returns the total number of time the error reporting sub has been called.</p> </dd> 
<dt>&quot;Error Recovery&quot;</dt> 
<dd>in Parse::Yapp is implemented the same way it is in yacc.</dd> 
<dt>&quot;Debugging Parser&quot;</dt> 
<dd>To debug your parser, you can call the YYParse method with a debug parameter:  <pre>    $parser-&gt;YYParse( ... , yydebug =&gt; value, ... )
    </pre> <p>where value is a bitfield, each bit representing a specific debug output:</p>  <pre>    Bit Value    Outputs
    0x01         Token reading (useful for Lexer debugging)
    0x02         States information
    0x04         Driver actions (shifts, reduces, accept...)
    0x08         Parse Stack dump
    0x10         Error Recovery tracing
    </pre> <p>To have a full debugging output, use</p>  <pre>    debug =&gt; 0x1F
    </pre> <p>Debugging output is sent to STDERR, and be aware that it can produce &quot;huge&quot; outputs.</p> </dd> 
<dt>&quot;Standalone Parsers&quot;</dt> 
<dd>By default, the parser modules generated will need the Parse::Yapp module installed on the system to run. They use the Parse::Yapp::Driver which can be safely shared between parsers in the same script. <p>In the case you'd prefer to have a standalone module generated, use the &quot;-s&quot; switch with yapp: this will automagically copy the driver code into your module so you can use/distribute it without the need of the Parse::Yapp module, making it really a &quot;Standalone Parser&quot;.</p> <p>If you do so, please remember to include Parse::Yapp's copyright notice in your main module copyright, so others can know about Parse::Yapp module.</p> </dd> 
<dt>&quot;Source file line numbers&quot;</dt> 
<dd>by default will be included in the generated parser module, which will help to find the guilty line in your source file in case of a syntax error. You can disable this feature by compiling your grammar with yapp using the &quot;-n&quot; switch.</dd>
</dl> <h2>BUGS AND SUGGESTIONS</h2>
<p>If you find bugs, think of anything that could improve Parse::Yapp or have any questions related to it, feel free to contact the author.</p> <h2>AUTHOR</h2>
<p>William N. Braswell, Jr. &lt;wbraswell_cpan@NOSPAM.nym.hush.com&gt; (Remove &quot;NOSPAM&quot;.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-yapp/">yapp</a></b>(1) <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) <b><a href="/docs/linux/man/1-yacc/">yacc</a></b>(1) <b><a href="/docs/linux/man/1-bison/">bison</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>The Parse::Yapp module and its related modules and shell scripts are copyright: Copyright © 1998, 1999, 2000, 2001, Francois Desarmenien. Copyright © 2017 William N. Braswell, Jr.</p>
<p>You may use and distribute them under the terms of either the GNU General Public License or the Artistic License, as specified in the Perl README file.</p>
<p>If you use the &quot;standalone parser&quot; option so people don't need to install Parse::Yapp on their systems in order to run you software, this copyright noticed should be included in your software copyright too, and the copyright notice in the embedded driver should be left untouched.</p>
