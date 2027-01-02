---
title: "Template::Alloy::TT(3)"
name: "template-alloy-tt"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy-tt/"
description: "Template::Alloy::TT – Template::Toolkit role"
---

<p>Template::Alloy::TT – Template::Toolkit role</p> <h2>DESCRIPTION</h2>
<p>The Template::Alloy::TT role provides the syntax and the interface for Template::Toolkit version 1, 2, and 3. It also brings many of the features from the various templating systems.</p>
<p>And it is fast.</p>
<p>See the Template::Alloy documentation for configuration and other parameters.</p> <h2>HOW IS Template::Alloy DIFFERENT FROM Template::Toolkit</h2>
<p>Alloy uses the same base template syntax and configuration items as TT2, but the internals of Alloy were written from scratch. Additionally much of the planned TT3 syntax is supported as well as most of that of HTML::Template::Expr. The following is a list of some of the ways that the configuration and syntax of Alloy are different from that of TT2. Note: items that are planned to work in TT3 are marked with (TT3).</p>
<ul> <li>Numerical hash keys work  <pre>    [% a = {1 =&gt; 2} %]
    </pre> </li> <li>Quoted hash key interpolation is fine  <pre>    [% a = {&quot;$foo&quot; =&gt; 1} %]
    </pre> </li> <li>Multiple ranges in same constructor  <pre>    [% a = [1..10, 21..30] %]
    </pre> </li> <li>Constructor types can call virtual methods. (TT3)  <pre>    [% a = [1..10].reverse %]
    [% &quot;$foo&quot;.length %]
    [% 123.length %]   # = 3
    [% 123.4.length %]  # = 5
    [% -123.4.length %] # = -5 (&quot;.&quot; binds more tightly than &quot;-&quot;)
    [% (a ~ b).length %]
    [% &quot;hi&quot;.repeat(3) %] # = hihihi
    [% {a =&gt; b}.size %] # = 1
    </pre> </li> <li>The &quot;${&quot; and &quot;}&quot; variable interpolators can contain expressions, not just variables.  <pre>    [% [0..10].${ 1 + 2 } %] # = 4
    [% {ab =&gt; 'AB'}.${ 'a' ~ 'b' } %] # = AB
    [% color = qw/Red Blue/; FOR [1..4] ; color.${ loop.index % color.size } ; END %]
      # = RedBlueRedBlue
    </pre> </li> <li>You can use regular expression quoting.  <pre>    [% &quot;foo&quot;.match( /(F\w+)/i ).0 %] # = foo
    </pre> </li> <li>Tags can be nested.  <pre>    [% f = &quot;[% (1 + 2) %]&quot; %][% f|eval %] # = 3
    </pre> </li> <li>Arrays can be accessed with non-integer numbers.  <pre>    [% [0..10].${ 2.3 } %] # = 3
    </pre> </li> <li>Reserved names are less reserved. (TT3)  <pre>    [% GET GET %] # gets the variable named &quot;GET&quot;
    [% GET $GET %] # gets the variable who's name is stored in &quot;GET&quot;
    </pre> </li> <li>Filters and SCALAR_OPS are interchangeable. (TT3)  <pre>    [% a | length %]
    [% b . lower %]
    </pre> </li> <li>Pipe &quot;|&quot; can be used anywhere dot &quot;.&quot; can be and means to call the virtual method. (TT3)  <pre>    [% a = {size =&gt; &quot;foo&quot;} %][% a.size %] # = foo
    [% a = {size =&gt; &quot;foo&quot;} %][% a|size %] # = 1 (size of hash)
    </pre> </li> <li>Pipe &quot;|&quot; and &quot;.&quot; can be mixed. (TT3)  <pre>    [% &quot;aa&quot; | repeat(2) . length %] # = 4
    </pre> </li> <li>Added V2PIPE configuration item <p>Restores the behavior of the pipe operator to be compatible with TT2.</p> <p>With V2PIPE = 1</p>  <pre>    [% PROCESS a | repeat(2) %] # = value of block or file a repeated twice
    </pre> <p>With V2PIPE = 0 (default)</p>  <pre>    [% PROCESS a | repeat(2) %] # = process block or file named a ~ a
    </pre> </li> <li>Added V2EQUALS configuration item <p>Allows for turning off TT2 &quot;==&quot; behavior. Defaults to 1 in TT syntaxes and to 0 in HT syntaxes.</p>  <pre>    [% CONFIG V2EQUALS =&gt; 1 %][% ('7' == '7.0') || 0 %]
    [% CONFIG V2EQUALS =&gt; 0 %][% ('7' == '7.0') || 0 %]
    </pre> <p>Prints</p>  <pre>    0
    1
    </pre> </li> <li>Added AUTO_EVAL configuration item. <p>Default false. If true, will automatically call eval filter on double quoted strings.</p> </li> <li>Added SHOW_UNDEFINED_INTERP configuration item. <p>Default false. If true, will leave in place interpolated values that weren't defined. You can then use the Velocity notation $!foo to not show these values.</p> </li> <li>Added Virtual Object Namespaces. (TT3) <p>The Text, List, and Hash types give direct access to virtual methods.</p>  <pre>    [% a = &quot;foobar&quot; %][% Text.length(a) %] # = 6
    [% a = [1 .. 10] %][% List.size(a) %] # = 10
    [% a = {a=&gt;&quot;A&quot;, b=&gt;&quot;B&quot;} ; Hash.size(a) %] = 2
    [% foo = {a =&gt; 1, b =&gt; 2}
       | Hash.keys
       | List.join(&quot;, &quot;) %] # = a, b
    </pre> </li> <li>Added &quot;fmt&quot; scalar, list, and hash virtual methods.  <pre>    [% list.fmt(&quot;%s&quot;, &quot;, &quot;) %]
    [% hash.fmt(&quot;%s =&gt; %s&quot;, &quot;\n&quot;) %]
    </pre> </li> <li>Added missing HTML::Template::Expr vmethods <p>The following vmethods were added - they correspond to the perl functions of the same name.</p>  <pre>    abs
    atan2
    cos
    exp
    hex
    lc
    log
    oct
    sin
    sprintf
    sqrt
    srand
    uc
    </pre> </li> <li>Allow all Scalar vmethods to behave as top level functions.  <pre>    [% sprintf(&quot;%d %d&quot;, 7, 8) %] # = &quot;7 8&quot;
    </pre> <p>The following are equivalent in Alloy:</p>  <pre>    [% &quot;abc&quot;.length %]
    [% length(&quot;abc&quot;) %]
    </pre> <p>This feature may be disabling by setting the VMETHOD_FUNCTIONS configuration item to 0.</p> <p>This is similar to how HTML::Template::Expr operates, but now you can use this functionality in TT templates as well.</p> </li> <li>Whitespace is less meaningful. (TT3)  <pre>    [% 2-1 %] # = 1 (fails in TT2)
    </pre> </li> <li>Added pow operator.  <pre>    [% 2 ** 3 %] [% 2 pow 3 %] # = 8 8
    </pre> </li> <li>Added string comparison operators (gt ge lt le cmp)  <pre>    [% IF &quot;a&quot; lt &quot;b&quot; %]a is less[% END %]
    </pre> </li> <li>Added numeric comparison operator (&lt;=&gt;) <p>This can be used to make up for the fact that TT2 made == the same as eq (which will hopefully change - use eq when you mean eq).</p>  <pre>    [% IF ! (a &lt;=&gt; b) %]a == b[% END %]
    [% IF (a &lt;=&gt; b) %]a != b[% END %]
    </pre> </li> <li>Added self modifiers (+=, -=, *=, /=, %=, **=, ~=). (TT3)  <pre>    [% a = 2;  a *= 3  ; a %] # = 6
    [% a = 2; (a *= 3) ; a %] # = 66
    </pre> </li> <li>Added pre and post increment and decrement (++ --). (TT3)  <pre>    [% ++a ; ++a %] # = 12
    [% a-- ; a-- %] # = 0-1
    </pre> </li> <li>Added qw// constructor. (TT3)  <pre>    [% a = qw(a b c); a.1 %] # = b
    [% qw/a b c/.2 %] # = c
    </pre> </li> <li>Added regex constructor. (TT3)  <pre>    [% &quot;FOO&quot;.match(/(foo)/i).0 %] # = FOO
    [% a = /(foo)/i; &quot;FOO&quot;.match(a).0 %] # = FOO
    </pre> </li> <li>Allow for scientific notation. (TT3)  <pre>    [% a = 1.2e-20 %]
    [% 123.fmt('%.3e') %] # = 1.230e+02
    </pre> </li> <li>Allow for hexadecimal input. (TT3)  <pre>    [% a = 0xff0000 %][% a %] # = 16711680
    [% a = 0xff2 / 0xd; a.fmt('%x') %] # = 13a
    </pre> </li> <li>FOREACH variables can be nested.  <pre>    [% FOREACH f.b = [1..10] ; f.b ; END %]
    </pre> <p>Note that nested variables are subject to scoping issues. f.b will not be reset to its value before the FOREACH.</p> </li> <li>Post operative directives can be nested. (TT3) <p>Andy Wardley calls this side-by-side effect notation.</p>  <pre>    [% one IF two IF three %]
    same as
    [% IF three %][% IF two %][% one %][% END %][% END %]
    [% a = [[1..3], [5..7]] %][% i FOREACH i = j FOREACH j = a %] # = 123567
    </pre> </li> <li>Semi-colons on directives in the same tag are optional. (TT3)  <pre>    [% SET a = 1
       GET a
     %]
    [% FOREACH i = [1 .. 10]
         i
       END %]
    </pre> <p>Note: a semi-colon is still required in front of any block directive that can be used as a post-operative directive.</p>  <pre>    [% 1 IF 0
       2 %]   # prints 2
    [% 1; IF 0
       2
       END %] # prints 1
    </pre> <p>Note2: This behavior can be disabled by setting the SEMICOLONS configuration item to a true value. If SEMICOLONS is true, then a SEMICOLON must be set after any directive that isn't followed by a post-operative directive.</p> </li> <li>CATCH blocks can be empty. <p>TT2 requires them to contain something.</p> </li> <li>Added a DUMP directive. <p>Used for Data::Dumper'ing the passed variable or expression.</p>  <pre>   [% DUMP a.a %]
    </pre> </li> <li>Added CONFIG directive.  <pre>   [% CONFIG
        ANYCASE   =&gt; 1
        PRE_CHOMP =&gt; '-'
   %]
    </pre> </li> <li>Configuration options can use lowercase names instead of the all uppercase names that TT2 uses.  <pre>    my $t = Template::Alloy-&gt;new({
        anycase     =&gt; 1,
        interpolate =&gt; 1,
    });
    </pre> </li> <li>Added LOOP directive (works the same as LOOP in HTML::Template.  <pre>   [%- var = [{key =&gt; 'a'}, {key =&gt; 'b'}] %]
   [%- LOOP var %]
     ([% key %])
   [%- END %]
   Prints
     (a)
     (b)
    </pre> </li> <li>Alloy can parse HTML::Template and HTML::Template::Expr documents as well as TT2 and TT3 documents.</li> <li>Added SYNTAX configuration. The SYNTAX configuration can be used to change what template syntax will be used for parsing included templates or eval'ed strings.  <pre>   [% CONFIG SYNTAX =&gt; 'hte' %]
   [% var = '&lt;TMPL_VAR EXPR=&quot;sprintf('%s', 'hello world')&quot;&gt;' %]
   [% var | eval %]
    </pre> </li> <li>Added @() and $() and CALL_CONTEXT. Template::Toolkit uses a \concept that Alloy refers to as &quot;smart&quot; context. All function calls or method calls of variables in Template::Toolkit are made in list context. If one item is in the list, it is returned. If two or more items are returned - it returns an arrayref. This &quot;does the right thing&quot; most of the time - but can cause confusion in some cases and is difficult to work around without writing wrappers for the functions or methods in Perl. <p>Alloy has introduced the CALL_CONTEXT configuration item which defaults to &quot;smart,&quot; but can also be set to &quot;list&quot; or &quot;item.&quot; List context will always return an arrayref from called functions and methods and will call in list context. Item context will always call in item (scalar) context and will return one item.</p> <p>The @() and $() operators allow for functions embedded inside to use list and item context (respectively). They are modeled after the corresponding Perl 6 context specifiers. See the Template::Alloy::Operators perldoc and CALL_CONTEXT configuration documentation for more information.</p>  <pre>    [% array = @( this.get_rows ) %]
    [% item  = $( this.get_something ) %]
    </pre> </li> <li>Added -&gt;() MACRO operator. <p>The -&gt;() operator behaves similarly to the MACRO directive, but can be used to pass functions to map, grep, and sort vmethods.</p>  <pre>    [% MACRO foo(n) BLOCK %]Say [% n %][% END %]
    [% foo = -&gt;(n){ &quot;Say $n&quot; } %]
    [% [0..10].grep(-&gt;(this % 2)).join %] prints 3 5 7 9
    [% ['a' .. 'c'].map(-&gt;(a){ a.upper }).join %] prints A B C
    [% [1,2,3].sort(-&gt;(a,b){ b &lt;=&gt; a }).join %] prints 3 2 1
    </pre> </li> <li>The RETURN directive can take a variable or expression as a return value. Their are also &quot;return&quot; list, item, and hash vmethods. Return will also return from an enclosing MACRO.  <pre>    [% a = -&gt;(n){ [1..n].return } %]
    </pre> </li> <li>Alloy does not generate Perl code. <p>It generates an &quot;opcode&quot; tree. The opcode tree is an arrayref of scalars and array refs nested as deeply as possible. This &quot;simple&quot; structure could be shared TT implementations in other languages via JSON or YAML. You can optionally enable generating Perl code by setting COMPILE_PERL = 1.</p> </li> <li>Alloy uses storable for its compiled templates. <p>If EVAL_PERL is off, Alloy will not eval_string on ANY piece of information.</p> </li> <li>There is eval_filter and MACRO recursion protection <p>You can control the nested nature of eval_filter and MACRO recursion using the MAX_EVAL_RECURSE and MAX_MACRO_RECURSE configuration items.</p> </li> <li>There is no context. <p>Alloy provides a context object that mimics the Template::Context interface for use by some TT filters, eval perl blocks, views, and plugins.</p> </li> <li>There is no provider. <p>Alloy uses the load_template method to get and cache templates.</p> </li> <li>There is no parser/grammar. <p>Alloy has its own built-in recursive regex based parser and grammar system.</p> <p>Alloy can actually be substituted in place of the native Template::Parser and Template::Grammar in TT by using the Template::Parser::Alloy module. This module uses the output of parse_tree to generate a TT style compiled perl document.</p> </li> <li>The DEBUG directive is more limited. <p>It only understands DEBUG_DIRS (8) and DEBUG_UNDEF (2).</p> </li> <li>Alloy has better line information <p>When debug dirs is on, directives on different lines separated by colons show the line they are on rather than a general line range.</p> <p>Parse errors actually know what line and character they occurred at.</p> </li>
</ul> <h2>UNSUPPORTED TT2 CONFIGURATION</h2>
<dl> 
<dt>LOAD_TEMPLATES</dt> 
<dd>Template::Alloy has its own mechanism for loading and storing compiled templates. TT would use a Template::Provider that would return a Template::Document. The closest thing in Template::Alloy is the load_template method. There is no immediate plan to support the TT behavior.</dd> 
<dt>LOAD_PLUGINS</dt> 
<dd>Template::Alloy uses its own mechanism for loading plugins. TT would use a Template::Plugins object to load plugins requested via the USE directive. The functionality for doing this in Template::Alloy is contained in the list_plugins method and the play_USE method. There is no immediate plan to support the TT behavior. <p>Full support is offered for the PLUGINS and LOAD_PERL configuration items.</p> <p>Also note that Template::Alloy only has native support for the Iterator plugin. Any of the other plugins requested will need to provided by installing Template::Toolkit or the appropriate plugin module.</p> </dd> 
<dt>LOAD_FILTERS</dt> 
<dd>Template::Alloy uses its own mechanism for loading filters. TT would use the Template::Filters object to load filters requested via the FILTER directive. The functionality for doing this in Template::Alloy is contained in the list_filters method and the play_expr method. <p>Full support is offered for the FILTERS configuration item.</p> </dd> 
<dt>TOLERANT</dt> 
<dd>This option is used by the LOAD_TEMPLATES and LOAD_PLUGINS options and is not applicable in Template::Alloy.</dd> 
<dt>SERVICE</dt> 
<dd>Template::Alloy has no concept of service (theoretically the Template::Alloy is the &quot;service&quot;).</dd> 
<dt>CONTEXT</dt> 
<dd>Template::Alloy provides its own pseudo context object to plugins, filters, and perl blocks. The Template::Alloy model doesn't really allow for a separate context. Template::Alloy IS the context.</dd> 
<dt>PARSER</dt> 
<dd>Template::Alloy has its own built in parser. The closest similarity is the parse_tree method. The output of parse_tree is an optree that is later run by execute_tree. Alloy provides a backend to the Template::Parser::Alloy module which can be used to replace the default parser when using the standard Template::Toolkit library.</dd> 
<dt>GRAMMAR</dt> 
<dd>Template::Alloy maintains its own grammar. The grammar is defined in the parse_tree method and the callbacks listed in the global $Template::Alloy::Parse::DIRECTIVES hashref.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
