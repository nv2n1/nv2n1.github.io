---
title: "Template::Alloy(3)"
name: "template-alloy"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-alloy/"
description: "Template::Alloy – TT2/3, HT, HTE, Tmpl, and Velocity Engine"
---

<p>Template::Alloy – TT2/3, HT, HTE, Tmpl, and Velocity Engine</p> <h2>SYNOPSIS</h2>
<h3>Template::Toolkit style usage</h3><pre><code>    my $t = Template::Alloy-&gt;new(
        INCLUDE_PATH =&gt; ['/path/to/templates'],
    );
    my $swap = {
        key1 =&gt; 'val1',
        key2 =&gt; 'val2',
        code =&gt; sub { 42 },
        hash =&gt; {a =&gt; 'b'},
    };
    # print to STDOUT
    $t-&gt;process('my/template.tt', $swap)
        || die $t-&gt;error;
    # process into a variable
    my $out = '';
    $t-&gt;process('my/template.tt', $swap, \$out);
    ### Alloy uses the same syntax and configuration as Template::Toolkit</code></pre><h3>HTML::Template::Expr style usage</h3><pre><code>    my $t = Template::Alloy-&gt;new(
        filename =&gt; 'my/template.ht',
        path     =&gt; ['/path/to/templates'],
    );
    my $swap = {
        key1 =&gt; 'val1',
        key2 =&gt; 'val2',
        code =&gt; sub { 42 },
        hash =&gt; {a =&gt; 'b'},
    };
    $t-&gt;param($swap);
    # print to STDOUT (errors die)
    $t-&gt;output(print_to =&gt; \*STDOUT);
    # process into a variable
    my $out = $t-&gt;output;
    ### Alloy can also use the same syntax and configuration as HTML::Template</code></pre><h3>Text::Tmpl style usage</h3><pre><code>    my $t = Template::Alloy-&gt;new;
    my $swap = {
        key1 =&gt; 'val1',
        key2 =&gt; 'val2',
        code =&gt; sub { 42 },
        hash =&gt; {a =&gt; 'b'},
    };
    $t-&gt;set_delimiters('#[', ']#');
    $t-&gt;set_strip(0);
    $t-&gt;set_values($swap);
    $t-&gt;set_dir('/path/to/templates');
    my $out = $t-&gt;parse_file('my/template.tmpl');
    my $str = "Foo #[echo $key1]# Bar";
    my $out = $t-&gt;parse_string($str);
    ### Alloy uses the same syntax and configuration as Text::Tmpl</code></pre><h3>Velocity (VTL) style usage</h3><pre><code>    my $t = Template::Alloy-&gt;new;
    my $swap = {
        key1 =&gt; 'val1',
        key2 =&gt; 'val2',
        code =&gt; sub { 42 },
        hash =&gt; {a =&gt; 'b'},
    };
    my $out = $t-&gt;merge('my/template.vtl', $swap);
    my $str = "#set($foo 1 + 3) ($foo) ($bar) ($!baz)";
    my $out = $t-&gt;merge(\$str, $swap);</code></pre><h3>Javascript style usage (requires Template::Alloy::JS)</h3><pre><code>    my $t = Template::Alloy-&gt;new;
    my $swap = {
        key1 =&gt; 'val1',
        key2 =&gt; 'val2',
        code =&gt; sub { 42 },
        hash =&gt; {a =&gt; 'b'},
    };
    my $out = '';
    $t-&gt;process_js('my/template.jstem', $swap, \$out);
    my $str = "[% var foo = 1 + 3; write('(' + foo + ') (' + get('key1') + ')'); %]";
    my $out = '';
    $t-&gt;process_js(\$str, $swap, \$out);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;An alloy is a homogeneous mixture of two or more elements&quot; (http://en.wikipedia.org/wiki/Alloy).</p>
<p>Template::Alloy represents the mixing of features and capabilities from all of the major mini-language based template systems (support for non-mini-language based systems will happen eventually). With Template::Alloy you can use your favorite template interface and syntax and get features from each of the other major template systems. And Template::Alloy is fast - whether your using mod_perl, CGI, or running from the commandline. There is even Template::Alloy::JS for getting a little more speed when that is necessary.</p>
<p>Template::Alloy happened by accident (accidentally on purpose). The Template::Alloy (Alloy hereafter) was originally a part of the CGI::Ex suite that performed simple variable interpolation. It used TT2 style variables in TT2 style tags &quot;[% foo.bar %]&quot;. That was all the original Template::Alloy did. This was fine and dandy for a couple of years. In winter of 2005-2006 Alloy was revamped to add a few features. One thing led to another and soon Alloy provided for most of the features of TT2 as well as some from TT3. Template::Alloy now provides a full-featured implementation of the Template::Toolkit language.</p>
<p>After a move to a new company that was using HTML::Template::Expr and Text::Tmpl templates, support was investigated and interfaces for HTML::Template, HTML::Template::Expr, Text::Tmpl, and Velocity (VTL) were added. All of the various engines offer the same features - each using a different syntax and interface.</p>
<p>More recently, the Template::Alloy::JS capabilities were introduced to bring Javascript templates to the server side (along with an increase in speed if ran in persistent environments).</p>
<p>Template::Toolkit brought the most to the table. HTML::Template brought the LOOP directive. HTML::Template::Expr brought more vmethods and using vmethods as top level functions. Text::Tmpl brought the COMMENT directive and encouraged speed matching (Text::Tmpl is almost entirely C based and is very fast). The Velocity engine brought AUTO_EVAL and SHOW_UNDEFINED_INTERP.</p>
<p>Most of the standard Template::Toolkit documentation covering directives, variables, configuration, plugins, filters, syntax, and vmethods should apply to Alloy just fine (This pod tries to explain everything - but there is too much). See Template::Alloy::TT for a listing of the differences between Alloy and TT.</p>
<p>Most of the standard HTML::Template and HTML::Template::Expr documentation covering methods, variables, expressions, and syntax will apply to Alloy just fine as well.</p>
<p>Most of the standard Text::Tmpl documentation applies, as does the documentation covering Velocity (VTL).</p>
<p>So should you use Template::Alloy ? Well, try it out. It may give you no visible improvement. Or it could.</p> <h2>BACKEND</h2>
<p>Template::Alloy uses a recursive regex based grammar (early versions during the CGI::Ex::Template phase did not). This allows for the embedding of opening and closing tags inside other tags (as in [% a = &quot;[% 1 + 2 %]&quot; ; a|eval %]). The individual methods such as parse_expr and play_expr may be used by external applications to add TT style variable parsing to other applications.</p>
<p>The regex parser returns an AST (abstract syntax tree) of the text, directives, variables, and expressions. All of the different template syntax options compile to the same AST format. The AST is composed only of scalars and arrayrefs and is suitable for sending to JavaScript via JSON or sharing with other languages. The parse_tree method is used for returning this AST.</p>
<p>Once at the AST stage, there are two modes of operation. Alloy can either operate directly on the AST using the Play role, or it can compile the AST to perl code via the Compile role, and then execute the code. To use the perl code route, you must set the COMPILE_PERL flag to 1. If you are running in a cached-in-memory environment such as mod_perl, this is the fastest option. If you are running in a non-cached-in-memory environment, then using the Play role to run the AST is generally faster. The AST method is also more secure as cached AST won't ever eval any &quot;perl&quot; (assuming PERL blocks are disabled - which is the default).</p> <h2>ROLES</h2>
<p>Template::Alloy has split out its functionality into discrete roles. In Template::Toolkit, this functionality is split into separate classes. The roles in Template::Alloy simply add on more methods to the main class. When Perl 6 arrives, these roles will be translated into true Roles.</p>
<p>The following is a list of roles used by Template::Alloy.</p>

<pre>    Template::Alloy::Compile  - Compile-to-perl role
    Template::Alloy::HTE      - HTML::Template::Expr role
    Template::Alloy::Operator - Operator role
    Template::Alloy::Parse    - Parse-to-AST role
    Template::Alloy::Play     - Play-AST role
    Template::Alloy::Stream   - Stream output role
    Template::Alloy::Tmpl     - Text::Tmpl role
    Template::Alloy::TT       - Template::Toolkit role
    Template::Alloy::Velocity - Velocity role
    Template::Alloy::VMethod  - Virtual methods role
    Template::Alloy::JS       - Javascript functionality - available separately
</pre>
<p>Template::Alloy automatically loads the roles when they are needed or requested - but not sooner (with the exception of the Operator role and the VMethod role which are always needed and always loaded). This is good for a CGI environment. In mod_perl you may want to preload a role to make the most of shared memory. You may do this by passing either the role name or a method supplied by that role.</p>

<pre>    # import roles necessary for running TT
    use Template::Alloy qw(Parse Play Compile TT);
    # import roles based on methods
    use Template::Alloy qw(parse_tree play_tree compile_tree process);
</pre>
<p>Note: importing roles by method names does not import them into that namespace - it is autoloading the role and methods into the Template::Alloy namespace. To help make this more clear you may use the following syntax as well.</p>

<pre>    # import roles necessary for running TT
    use Template::Alloy load =&gt; qw(Parse Play Compile TT);
    # import roles based on methods
    use Template::Alloy load =&gt; qw(process parse_tree play_tree compile_tree);
    # import roles based on methods
    use Template::Alloy
        Parse =&gt; 1,
        Play =&gt; 1,
        Compile =&gt; 1,
        TT =&gt; 1;
</pre>
<p>Even with all roles loaded Template::Alloy is still relatively small. You can load all of the roles (except the JS role) by passing &quot;all&quot; to the use statement.</p>

<pre>    use Template::Alloy 'all';
    # or
    use Template::Alloy load =&gt; 'all';
    # or
    use Template::Alloy all =&gt; 1;
</pre>
<p>As a final option, Template::Alloy also includes the ability to stand-in for other template modules. It is able to do this because it supports the majority of the interface of the other template systems. You can do this in the following way:</p>

<pre>    use Template::Alloy qw(Text::Tmpl HTML::Template);
    # or
    use Template::Alloy load =&gt; qw(Text::Tmpl HTML::Template);
    # or
    use Template::Alloy
        'Text::Tmpl'     =&gt; 1,
        'HTML::Template' =&gt; 1;
</pre>
<p>Note that the use statement will die if any of the passed module names are already loaded and not subclasses of Template::Alloy. This will avoid thinking that you are using Template::Alloy when you really aren't. Using the 'all' option won't automatically do this - you must mention the &quot;stood-in&quot; modules by name.</p>
<p>The following modules may be &quot;stood-in&quot; for:</p>

<pre>    Template
    Text::Tmpl
    HTML::Template
    HTML::Template::Expr
</pre>
<p>This feature is intended to make using Template::Alloy with existing code easier. Most cases should work just fine. Almost all syntax will just work (except Alloy may make some things work that were previously broken). However Template::Alloy doesn't support 100% of the interface of any of the template systems. If you are using &quot;features-on-the-edge&quot; then you may need to re-write portions of your code that interact with the template system.</p> <h2>PUBLIC METHODS</h2>
<p>The following section lists most of the publicly available methods. Some less commonly used public methods are listed later in this document.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd> <pre>    my $obj = Template::Alloy-&gt;new({
        INCLUDE_PATH =&gt; ['/my/path/to/content', '/my/path/to/content2'],
    });
    </pre> <p>Arguments may be passed as a hash or as a hashref. Returns a Template::Alloy object.</p> <p>There are currently no errors during Template::Alloy object creation. If you are using the HTML::Template interface, this is different behavior. The document is not parsed until the output or process methods are called.</p> </dd> 
<dt>&quot;process&quot;</dt> 
<dd>This is the TT interface for starting processing. Any errors that result in the template processing being stopped will be stored and available via the -&gt;error method.  <pre>    my $t = Template::Alloy-&gt;new;
    $t-&gt;process($in, $swap, $out)
        || die $t-&gt;error;
    </pre> <p>Process takes three arguments.</p> <p>The $in argument can be any one of:</p>  <pre>    String containing the filename of the template to be processed.
    The filename should be relative to INCLUDE_PATH.  (See
    INCLUDE_PATH, ABSOLUTE, and RELATIVE configuration items).  In
    memory caching and file side caching are available for this type.
    A reference to a scalar containing the contents of the template to be processed.
    A coderef that will be called to return the contents of the template.
    An open filehandle that will return the contents of the template when read.
    </pre> <p>The $swap argument should be hashref containing key value pairs that will be available to variables swapped into the template. Values can be hashrefs, hashrefs of hashrefs and so on, arrayrefs, arrayrefs of arrayrefs and so on, coderefs, objects, and simple scalar values such as numbers and strings. See the section on variables.</p> <p>The $out argument can be any one of:</p>  <pre>    undef - meaning to print the completed template to STDOUT.
    String containing a filename.  The completed template will be placed in the file.
    A reference to a string.  The contents will be appended to the scalar reference.
    A coderef.  The coderef will be called with the contents as a single argument.
    An object that can run the method &quot;print&quot;.  The contents will be passed as
    a single argument to print.
    An arrayref.  The contents will be pushed onto the array.
    An open filehandle.  The contents will be printed to the open handle.
    </pre> <p>Additionally - the $out argument can be configured using the OUTPUT configuration item.</p> <p>The process method defaults to using the &quot;cet&quot; syntax which will parse TT3 and most TT2 documents. To parse HT or HTE documents, you must pass the SYNTAX configuration item to the &quot;new&quot; method. All calls to process would then default to HTE syntax.</p>  <pre>    my $obj = Template::Alloy-&gt;new(SYNTAX =&gt; 'hte');
    </pre> </dd> 
<dt>&quot;process_simple&quot;</dt> 
<dd>Similar to the process method but with the following restrictions: <p>The $in parameter is limited to a filename or a reference a string containing the contents.</p> <p>The $out parameter may only be a reference to a scalar string that output will be appended to.</p> <p>Additionally, the following configuration variables will be ignored: VARIABLES, PRE_DEFINE, BLOCKS, PRE_PROCESS, PROCESS, POST_PROCESS, AUTO_RESET, OUTPUT.</p> </dd> 
<dt>&quot;error&quot;</dt> 
<dd>Should something go wrong during a &quot;process&quot; command, the error that occurred can be retrieved via the error method.  <pre>    $obj-&gt;process('somefile.html', {a =&gt; 'b'}, \$string_ref)
        || die $obj-&gt;error;
    </pre> </dd> 
<dt>&quot;output&quot;</dt> 
<dd>HTML::Template way to process a template. The output method requires that a filename, filehandle, scalarref, or arrayref argument was passed to the new method. All of the HT calling conventions for new are supported. The key difference is that Alloy will not actually process the template until the output method is called.  <pre>    my $obj = Template::Alloy-&gt;new(filename =&gt; 'myfile.html');
    $obj-&gt;param(\%swap);
    print $obj-&gt;output;
    </pre> <p>See the HTML::Template documentation for more information.</p> <p>The output method defaults to using the &quot;hte&quot; syntax which will parse HTE and HT documents. To parse TT3 or TT2 documents, you must pass the SYNTAX configuration item to the &quot;new&quot; method. All calls to process would then default to TT3 syntax.</p>  <pre>    my $obj = Template::Alloy-&gt;new(SYNTAX =&gt; 'tt3');
    </pre> <p>Any errors that occur during the output method will die with the error as the die value.</p> </dd> 
<dt>&quot;param&quot;</dt> 
<dd>HTML::Template way to get or set variable values that will be used by the output method.  <pre>    my $val = $obj-&gt;param('key'); # get one value
    $obj-&gt;param(key =&gt; $val);     # set one value
    $obj-&gt;param(key =&gt; $val, key2 =&gt; $val2);   # set multiple
    $obj-&gt;param({key =&gt; $val, key2 =&gt; $val2}); # set multiple
    </pre> <p>See the HTML::Template documentation for more information.</p> <p>Note: Alloy does not support the die_on_bad_params configuration. This is because Alloy does not resolve variable names until the output method is called.</p> </dd> 
<dt>&quot;define_vmethod&quot;</dt> 
<dd>This method is available for defining extra Virtual methods or filters. This method is similar to Template::Stash::define_vmethod.  <pre>    Template::Alloy-&gt;define_vmethod(
        'text',
        reverse =&gt; sub { my $item = shift; return scalar reverse $item },
    );
    </pre> </dd> 
<dt>&quot;register_function&quot;</dt> 
<dd>This is the HTML::Template way of defining text vmethods. It is the same as calling define_vmethod with &quot;text&quot; as the first argument.  <pre>    Template::Alloy-&gt;register_function(
        reverse =&gt; sub { my $item = shift; return scalar reverse $item },
    );
    </pre> </dd> 
<dt>&quot;define_directive&quot;</dt> 
<dd>This method can be used for adding new directives or overriding existing ones.  <pre>   Template::Alloy-&gt;define_directive(
       MYDIR =&gt; {
           parse_sub =&gt; sub {}, # parse additional items in the tag
           play_sub  =&gt; sub {
               my ($self, $ref, $node, $out_ref) = @_;
               $$out_ref .= &quot;I always say the same thing!&quot;;
               return;
           },
           is_block  =&gt; 1,  # is this block like
           is_postop =&gt; 0,  # not a post operative directive
           no_interp =&gt; 1,  # no interpolation in this block
           continues =&gt; undef, # it doesn't &quot;continue&quot; any other directives
       },
   );
    </pre> <p>Now with a template like:</p>  <pre>   my $str = &quot;([% MYDIR %]This is something[% END %])&quot;;
   Template::Alloy-&gt;new-&gt;process(\$str);
    </pre> <p>You will get:</p>  <pre>   (I always say the same thing!)
    </pre> <p>We'll add more details in later revisions of this document.</p> </dd> 
<dt>&quot;define_syntax&quot;</dt> 
<dd>This method can be used for adding another syntax to or overriding existing ones in the list of choices available in Alloy. The syntax can be chosen by the SYNTAX configuration item.  <pre>    Template::Alloy-&gt;define_syntax(
        my_uber_syntax =&gt; sub {
            my $self = shift;
            local $self-&gt;{'V2PIPE'}      = 0;
            local $self-&gt;{'V2EQUALS'}    = 0;
            local $self-&gt;{'PRE_CHOMP'}   = 0;
            local $self-&gt;{'POST_CHOMP'}  = 0;
            local $self-&gt;{'NO_INCLUDES'} = 0;
            return $self-&gt;parse_tree_tt3(@_);
        },
    );
    </pre> <p>The subroutine that is used must return an opcode tree (AST) that can be played by the execute_tree method.</p> </dd> 
<dt>&quot;define_operator&quot;</dt> 
<dd>This method allows for adding new operators or overriding existing ones.  <pre>    Template::Alloy-&gt;define_operator({
        type       =&gt; 'right', # can be one of prefix, postfix, right, left, none, ternary, assign
        precedence =&gt; 84,      # relative precedence for resolving multiple operators without parens
        symbols    =&gt; ['foo', 'FOO'], # any mix of chars can be used for the operators
        play_sub   =&gt; sub {
            my ($one, $two) = @_;
            return &quot;You've been foo'ed ($one, $two)&quot;;
        },
    });
    </pre> <p>You can then use it in a template as in the following:</p>  <pre>   my $str = &quot;[% 'ralph' foo 1 + 2 * 3 %]&quot;;
   Template::Alloy-&gt;new-&gt;process(\$str);
    </pre> <p>You will get:</p>  <pre>   You've been foo'ed (ralph, 7)
    </pre> <p>Future revisions of this document will include more samples. This is an experimental feature and the API will probably change.</p> </dd> 
<dt>&quot;dump_parse_tree&quot;</dt> 
<dd>This method allows for returning a Data::Dumper dump of a parsed template. It is mainly used for testing.</dd> 
<dt>&quot;dump_parse_expr&quot;</dt> 
<dd>This method allows for returning a Data::Dumper dump of a parsed variable. It is mainly used for testing.</dd> 
<dt>&quot;import&quot;</dt> 
<dd>All of the arguments that can be passed to &quot;use&quot; that are listed above in the section dealing with ROLES, can be used with the import method.  <pre>    # import by role
    Template::Alloy-&gt;import(qw(Compile Play Parse TT));
    # import by method
    Template::Alloy-&gt;import(qw(compile_tree play_tree parse_tree process));
    # import by &quot;stand-in&quot; class
    Template::Alloy-&gt;import('Text::Tmpl', 'HTML::Template::Expr');
    </pre> <p>As mentioned in the ROLE section - arguments passed to import are not imported into current namespace. Roles and methods are only imported into the Template::Alloy namespace.</p> </dd>
</dl> <h2>VARIABLES</h2>
<p>This section discusses how to use variables and expressions in the TT mini-language.</p>
<p>A variable is the most simple construct to insert into the TT mini language. A variable name will look for the matching value inside Template::Alloys internal stash of variables which is essentially a hash reference. This stash is initially populated by either passing a hashref as the second argument to the process method, or by setting the &quot;VARIABLES&quot; or &quot;PRE_DEFINE&quot; configuration variables.</p>
<p>If you are using either the HT or the HTE syntax, the VAR, IF, UNLESS, LOOP, and INCLUDE directives will accept a NAME attribute which may only be a single level (non-chained) HTML::Template variable name, or they may accept an EXPR attribute which may be any valid TT3 variable or expression.</p>
<p>The following are some sample ways to access variables.</p>

<pre>    ### some sample variables
    my %vars = (
        one       =&gt; '1.0',
        foo       =&gt; 'bar',
        vname     =&gt; 'one',
        some_code =&gt; sub { &quot;You passed me (&quot;.join(', ', @_).&quot;)&quot; },
        some_data =&gt; {
            a     =&gt; 'A',
            bar   =&gt; 3234,
            c     =&gt; [3, 1, 4, 1, 5, 9],
            vname =&gt; 'one',
        },
        my_list   =&gt; [20 .. 50],
        cet       =&gt; Template::Alloy-&gt;new,
    );
    ### pass the variables into the Alloy process
    $cet-&gt;process($template_name, \%vars)
         || die $cet-&gt;error;
    ### pass the variables during object creation (will be available to every process call)
    my $cet = Template::Alloy-&gt;new(VARIABLES =&gt; \%vars);
</pre> <h3>GETTING VARIABLES</h3>
<p>Once you have variables defined, they can be used directly in the template by using their name in the stash. Or by using the GET directive.</p>

<pre>    [% foo %]
    [% one %]
    [% GET foo %]
</pre>
<p>Would print when processed:</p>

<pre>    bar
    1.0
    bar
</pre>
<p>To access members of a hashref or an arrayref, you can chain together the names using a &quot;.&quot;.</p>

<pre>    [% some_data.a %]
    [% my_list.0] [% my_list.1 %] [% my_list.-1 %]
    [% some_data.c.2 %]
</pre>
<p>Would print:</p>

<pre>    A
    20 21 50
    4
</pre>
<p>If the value of a variable is a code reference, it will be called. You can add a set of parenthesis and arguments to pass arguments. Arguments are variables and can be as complex as necessary.</p>

<pre>    [% some_code %]
    [% some_code() %]
    [% some_code(foo) %]
    [% some_code(one, 2, 3) %]
</pre>
<p>Would print:</p>

<pre>    You passed me ().
    You passed me ().
    You passed me (bar).
    You passed me (1.0, 2, 3).
</pre>
<p>If the value of a variable is an object, methods can be called using the &quot;.&quot; operator.</p>

<pre>    [% cet %]
    [% cet.dump_parse_expr('1 + 2').replace('\s+', ' ') %]
</pre>
<p>Would print something like:</p>

<pre>    Template::Alloy=HASH(0x814dc28)
    $VAR1 = [ [ undef, '+', '1', '2' ], 0 ];
</pre>
<p>Each type of data (string, array and hash) have virtual methods associated with them. Virtual methods allow for access to functions that are commonly used on those types of data. For the full list of built in virtual methods, please see the section titled VIRTUAL METHODS</p>

<pre>    [% foo.length %]
    [% my_list.size %]
    [% some_data.c.join(&quot; | &quot;) %]
</pre>
<p>Would print:</p>

<pre>    3
    31
    3 | 1 | 4 | 5 | 9
</pre>
<p>It is also possible to &quot;interpolate&quot; variable names using a &quot;$&quot;. This allows for storing the name of a variable inside another variable. If a variable name is a little more complex it can be embedded inside of &quot;${&quot; and &quot;}&quot;.</p>

<pre>    [% $vname %]
    [% ${vname} %]
    [% ${some_data.vname} %]
    [% some_data.$foo %]
    [% some_data.${foo} %]
</pre>
<p>Would print:</p>

<pre>    1.0
    1.0
    1.0
    3234
    3234
</pre>
<p>In Alloy it is also possible to embed any expression (non-directive) in &quot;${&quot; and &quot;}&quot; and it is possible to use non-integers for array access. (This is not available in TT2)</p>

<pre>    [% ['a'..'z'].${ 2.3 } %]
    [% {ab =&gt; 'AB'}.${ 'a' ~ 'b' } %]
    [% color = qw/Red Blue/; FOR [1..4] ; color.${ loop.index % color.size } ; END %]
</pre>
<p>Would print:</p>

<pre>    c
    AB
    RedBlueRedBlue
</pre> <h3>SETTING VARIABLES.</h3>
<p>To define variables during processing, you can use the = operator. In most cases this is the same as using the SET directive.</p>

<pre>    [% a = 234 %][% a %]
    [% SET b = &quot;Hello&quot; %][% b %]
</pre>
<p>Would print:</p>

<pre>    234
    Hello
</pre>
<p>It is also possible to create arrayrefs and hashrefs.</p>

<pre>    [% a = [1, 2, 3] %]
    [% b = {key1 =&gt; 'val1', 'key2' =&gt; 'val2'} %]
    [% a.1 %]
    [% b.key1 %] [% b.key2 %]
</pre>
<p>Would print:</p>

<pre>    2
    val1 val2
</pre>
<p>It is possible to set multiple values in the same SET directive.</p>

<pre>    [% SET a = 'A'
           b = 'B'
           c = 'C' %]
    [% a %]    [% b %]    [% c %]
</pre>
<p>Would print:</p>

<pre>    A    B    C
</pre>
<p>It is also possible to unset variables, or to set members of nested data structures.</p>

<pre>    [% a = 1 %]
    [% SET a %]
    [% b.0.c = 37 %]
    ([% a %])
    [% b.0.c %]
</pre>
<p>Would print</p>

<pre>    ()
    37
</pre> <h2>LITERALS AND CONSTRUCTORS</h2>
<p>The following are the types of literals (numbers and strings) and constructors (hash and array constructs) allowed in Alloy. They can be used as arguments to functions, in place of variables in directives, and in place of variables in expressions. In Alloy it is also possible to call virtual methods on literal values.</p>
<dl> 
<dt>Integers and Numbers.</dt> 
<dd> <pre>    [% 23423   %]        Prints an integer.
    [% 3.14159 %]        Prints a number.
    [% pi = 3.14159 %]   Sets the value of the variable.
    [% 3.13159.length %] Prints 7 (the string length of the number)
    </pre> <p>Scientific notation is supported.</p>  <pre>    [% 314159e-5 + 0 %]      Prints 3.14159.
    [% .0000001.fmt('%.1e') %]  Prints 1.0e-07
    </pre> <p>Hexadecimal input is also supported.</p>  <pre>    [% 0xff + 0 %]    Prints 255
    [% 48875.fmt('%x') %]  Prints beeb
    </pre> </dd> 
<dt>Single quoted strings.</dt> 
<dd>Returns the string. No variable interpolation happens.  <pre>    [% 'foobar' %]          Prints &quot;foobar&quot;.
    [% '$foo\n' %]          Prints &quot;$foo\\n&quot;.  # the \\n is a literal &quot;\&quot; and an &quot;n&quot;
    [% 'That\'s nice' %]    Prints &quot;That's nice&quot;.
    [% str = 'A string' %]  Sets the value of str.
    [% 'A string'.split %]  Splits the string on ' ' and returns the list.
    </pre> <p>Note: virtual methods can only be used on literal strings in Alloy, not in TT.</p> <p>You may also embed the current tags in strings (Alloy only).</p>  <pre>    [% '[% 1 + 2 %]' | eval %]  Prints &quot;3&quot;
    </pre> </dd> 
<dt>Double quoted strings.</dt> 
<dd>Returns the string. Variable interpolation happens.  <pre>    [% &quot;foobar&quot; %]                   Prints &quot;foobar&quot;.
    [% &quot;$foo&quot;   %]                   Prints &quot;bar&quot; (assuming the value of foo is bar).
    [% &quot;${foo}&quot; %]                   Prints &quot;bar&quot; (assuming the value of foo is bar).
    [% &quot;foobar\n&quot; %]                 Prints &quot;foobar\n&quot;.  # the \n is a newline.
    [% str = &quot;Hello&quot; %]              Sets the value of str.
    [% &quot;foo&quot;.replace('foo','bar') %] Prints &quot;bar&quot;.
    </pre> <p>Note: virtual methods can only be used on literal strings in Alloy, not in TT.</p> <p>You may also embed the current tags in strings (Alloy only).</p>  <pre>    [% &quot;[% 1 + 2 %]&quot; | eval %]  Prints &quot;3&quot;
    </pre> </dd> 
<dt>Array Constructs.</dt> 
<dd> <pre>    [% [1, 2, 3] %]               Prints something like ARRAY(0x8309e90).
    [% array1 = [1 .. 3] %]       Sets the value of array1.
    [% array2 = [foo, 'a', []] %] Sets the value of array2.
    [% [4, 5, 6].size %]          Prints 3.
    [% [7, 8, 9].reverse.0 %]     Prints 9.
    </pre> <p>Note: virtual methods can only be used on array constructs in Alloy, not in TT.</p> </dd> 
<dt>Quoted Array Constructs.</dt> 
<dd> <pre>    [% qw/1 2 3/ %]                Prints something like ARRAY(0x8309e90).
    [% array1 = qw{Foo Bar Baz} %] Sets the value of array1.
    [% qw[4 5 6].size %]           Prints 3.
    [% qw(Red Blue).reverse.0 %]   Prints Blue.
    </pre> <p>Note: this works in Alloy and is planned for TT3.</p> </dd> 
<dt>Hash Constructs.</dt> 
<dd> <pre>    [% {foo =&gt; 'bar'} %]                 Prints something like HASH(0x8305880)
    [% hash = {foo =&gt; 'bar', c =&gt; {}} %] Sets the value of hash.
    [% {a =&gt; 'A', b =&gt; 'B'}.size %]      Prints 2.
    [% {'a' =&gt; 'A', 'b' =&gt; 'B'}.size %]  Prints 2.
    [% name = &quot;Tom&quot; %]
    [% {Tom =&gt; 'You are Tom',
        Kay =&gt; 'You are Kay'}.$name %]   Prints You are Tom
    </pre> <p>Note: virtual methods can only be used on hash constructs in Alloy, not in TT.</p> </dd> 
<dt>Regex Constructs.</dt> 
<dd> <pre>    [% /foo/ %]                              Prints (?-xism:foo)
    [% a = /(foo)/i %][% &quot;FOO&quot;.match(a).0 %] Prints FOO
    </pre> <p>Note: this works in Alloy and is planned for TT3.</p> </dd>
</dl> <h2>VIRTUAL METHODS</h2>
<p>Virtual methods (vmethods) are a TT feature that allow for operating on the swapped template variables.</p>
<p>This document shows some samples of using vmethods. For a full listing of available virtual methods, see Template::Alloy::VMethod.</p> <h2>EXPRESSIONS</h2>
<p>Expressions are one or more variables or literals joined together with operators. An expression can be used anywhere a variable can be used with the exception of the variable name in the SET directive, and the filename of PROCESS, INCLUDE, WRAPPER, and INSERT.</p>
<p>For a full listing of operators, see Template::Alloy::Operator.</p>
<p>The following section shows some samples of expressions. For a full list of available operators, please see the section titled OPERATORS.</p>

<pre>    [% 1 + 2 %]           Prints 3
    [% 1 + 2 * 3 %]       Prints 7
    [% (1 + 2) * 3 %]     Prints 9
    [% x = 2 %]                      # assignments don't return anything
    [% (x = 2) %]         Prints 2   # unless they are in parens
    [% y = 3 %]
    [% x * (y - 1) %]     Prints 4
</pre> <h2>DIRECTIVES</h2>
<p>This section contains the alphabetical list of DIRECTIVES available in Alloy. DIRECTIVES are the &quot;functions&quot; and control structures that work in the various mini-languages. For further discussion and examples beyond what is listed below, please refer to the TT directives documentation or to the appropriate documentation for the particular directive.</p>
<p>The examples given in this section are done using the Template::Toolkit syntax, but can be done in any of the various syntax options. See Template::Alloy::TT, Template::Alloy::HTE, Template::Alloy::Tmpl, and Template::Alloy::Velocity.</p>

<pre>    [% IF 1 %]One[% END %]
    [% FOREACH a = [1 .. 3] %]
        a = [% a %]
    [% END %]
    [% SET a = 1 %][% SET a = 2 %][% GET a %]
</pre>
<p>In TT multiple directives can be inside the same set of '[%' and '%]' tags as long as they are separated by space or semi-colons (;) (The Alloy version of Tmpl allows multiple also - but none of the other syntax options do). Any block directive that can also be used as a post-operative directive (such as IF, WHILE, FOREACH, UNLESS, FILTER, and WRAPPER) must be separated from preceding directives with a semi-colon if it is being used as a block directive. It is more safe to always use a semi-colon. Note: separating by space is only available in Alloy but is a planned TT3 feature.</p>

<pre>    [% SET a = 1 ; SET a = 2 ; GET a %]
    [% SET a = 1
       SET a = 2
       GET a
     %]
    [% GET 1
         IF 0   # is a post-operative
       GET 2 %] # prints 2
    [% GET 1;
       IF 0     # it is block based
         GET 2
       END
     %]         # prints 1
</pre>
<p>The following is the list of directives.</p>
<dl> 
<dt>&quot;BLOCK&quot;</dt> 
<dd>Saves a block of text under a name for later use in PROCESS, INCLUDE, and WRAPPER directives. Blocks may be placed anywhere within the template being processed including after where they are used.  <pre>    [% BLOCK foo %]Some text[% END %]
    [% PROCESS foo %]
    Would print
    Some text
    [% INCLUDE foo %]
    [% BLOCK foo %]Some text[% END %]
    Would print
    Some text
    </pre> <p>Anonymous BLOCKS can be used for capturing.</p>  <pre>    [% a = BLOCK %]Some text[% END %][% a %]
    Would print
    Some text
    </pre> <p>Anonymous BLOCKS can be used with macros.</p> </dd> 
<dt>&quot;BREAK&quot;</dt> 
<dd>Alias for LAST. Used for exiting FOREACH and WHILE loops.</dd> 
<dt>&quot;CALL&quot;</dt> 
<dd>Calls the variable (and any underlying coderefs) as in the GET method, but always returns an empty string.</dd> 
<dt>&quot;CASE&quot;</dt> 
<dd>Used with the SWITCH directive. See the &quot;SWITCH&quot; directive.</dd> 
<dt>&quot;CATCH&quot;</dt> 
<dd>Used with the TRY directive. See the &quot;TRY&quot; directive.</dd> 
<dt>&quot;CLEAR&quot;</dt> 
<dd>Clears any of the content currently generated in the innermost block or template. This can be useful when used in conjunction with the TRY statement to clear generated content if an error occurs later.</dd> 
<dt>&quot;COMMENT&quot;</dt> 
<dd>Will comment out any text found between open and close tags. Note, that the intermediate items are still parsed and END tags must align - but the parsed content will be discarded.  <pre>    [% COMMENT %]
       This text won't be shown.
       [% IF 1 %]And this won't either.[% END %]
    [% END %]
    </pre> </dd> 
<dt>&quot;CONFIG&quot;</dt> 
<dd>Allow for changing the value of some compile time and runtime configuration options.  <pre>    [% CONFIG
        ANYCASE   =&gt; 1
        PRE_CHOMP =&gt; '-'
    %]
    </pre> <p>The following compile time configuration options may be set:</p>  <pre>    ANYCASE
    AUTO_EVAL
    AUTO_FILTER
    CACHE_STR_REFS
    ENCODING
    INTERPOLATE
    POST_CHOMP
    PRE_CHOMP
    SEMICOLONS
    SHOW_UNDEFINED_INTERP
    SYNTAX
    V1DOLLAR
    V2EQUALS
    V2PIPE
    </pre> <p>The following runtime configuration options may be set:</p>  <pre>    ADD_LOCAL_PATH
    CALL_CONTEXT
    DUMP
    VMETHOD_FUNCTIONS
    STRICT (can only be enabled, cannot be disabled)
    </pre> <p>If non-named parameters as passed, they will show the current configuration:</p>  <pre>   [% CONFIG ANYCASE, PRE_CHOMP %]
   CONFIG ANYCASE = undef
   CONFIG PRE_CHOMP = undef
    </pre> </dd> 
<dt>&quot;DEBUG&quot;</dt> 
<dd>Used to reset the DEBUG_FORMAT configuration variable, or to turn DEBUG statements on or off. This only has effect if the DEBUG_DIRS or DEBUG_ALL flags were passed to the DEBUG configuration variable.  <pre>    [% DEBUG format '($file) (line $line) ($text)' %]
    [% DEBUG on %]
    [% DEBUG off %]
    </pre> </dd> 
<dt>&quot;DEFAULT&quot;</dt> 
<dd>Similar to SET, but only sets the value if a previous value was not defined or was zero length.  <pre>    [% DEFAULT foo = 'bar' %][% foo %] =&gt; 'bar'
    [% foo = 'baz' %][% DEFAULT foo = 'bar' %][% foo %] =&gt; 'baz'
    </pre> </dd> 
<dt>&quot;DUMP&quot;</dt> 
<dd>DUMP inserts a Data::Dumper printout of the variable or expression. If no argument is passed it will dump the entire contents of the current variable stash (with private keys removed). <p>The output also includes the current file and line number that the DUMP directive was called from.</p> <p>See the DUMP configuration item for ways to customize and control the output available to the DUMP directive.</p>  <pre>    [% DUMP %] # dumps everything
    [% DUMP 1 + 2 %]
    </pre> </dd> 
<dt>&quot;ELSE&quot;</dt> 
<dd>Used with the IF directive. See the &quot;IF&quot; directive.</dd> 
<dt>&quot;ELSIF&quot;</dt> 
<dd>Used with the IF directive. See the &quot;IF&quot; directive.</dd> 
<dt>&quot;END&quot;</dt> 
<dd>Used to end a block directive.</dd> 
<dt>&quot;EVAL&quot;</dt> 
<dd>Same as the EVALUATE directive.</dd> 
<dt>&quot;EVALUATE&quot;</dt> 
<dd>Introduced by the Velocity templating language. Parses and processes the contents of the passed item. This is similar to the eval filter, but Velocity needs a directive. Named arguments may be used for re-configuring the parser. Any of the items that can be passed to the CONFIG directive may be passed here.  <pre>    [% EVALUATE &quot;[% 1 + 3 %]&quot; %]
    [% foo = &quot;bar&quot; %]
    [% EVALUATE &quot;&lt;TMPL_VAR foo&gt;&quot; SYNTAX =&gt; 'ht' %]
    </pre> </dd> 
<dt>&quot;FILTER&quot;</dt> 
<dd>Used to apply different treatments to blocks of text. It may operate as a BLOCK directive or as a post operative directive. Alloy supports all of the filters in Template::Filters. The lines between scalar virtual methods and filters is blurred (or non-existent) in Alloy. Anything that is a scalar virtual method may be used as a FILTER. <p>TODO - enumerate the at least 7 ways to pass and use filters.</p> </dd> 
<dt>'|'</dt> 
<dd>Alias for the FILTER directive. Note that | is similar to the '.' in Template::Alloy. Therefore a pipe cannot be used directly after a variable name in some situations (the pipe will act only on that variable). This is the behavior employed by TT3. To get the TT2 behavior for a PIPE, use the V2PIPE configuration item.</dd> 
<dt>&quot;FINAL&quot;</dt> 
<dd>Used with the TRY directive. See the &quot;TRY&quot; directive.</dd> 
<dt>&quot;FOR&quot;</dt> 
<dd>Alias for FOREACH</dd> 
<dt>&quot;FOREACH&quot;</dt> 
<dd>Allows for iterating over the contents of any arrayref. If the variable is not an arrayref, it is automatically promoted to one.  <pre>    [% FOREACH i IN [1 .. 3] %]
        The variable i = [% i %]
    [%~ END %]
    [% a = [1 .. 3] %]
    [% FOREACH j IN a %]
        The variable j = [% j %]
    [%~ END %]
    </pre> <p>Would print:</p>  <pre>        The variable i = 1
        The variable i = 2
        The variable i = 3
        The variable j = 1
        The variable j = 2
        The variable j = 3
    </pre> <p>You can also use the &quot;=&quot; instead of &quot;IN&quot; or &quot;in&quot;.</p>  <pre>    [% FOREACH i = [1 .. 3] %]
        The variable i = [% i %]
    [%~ END %]
    Same as before.
    </pre> <p>Setting into a variable is optional.</p>  <pre>    [% a = [1 .. 3] %]
    [% FOREACH a %] Hi [% END %]
    </pre> <p>Would print:</p>  <pre>     hi  hi  hi
    </pre> <p>If the item being iterated is a hashref and the FOREACH does not set into a variable, then values of the hashref are copied into the variable stash.</p>  <pre>    [% FOREACH [{a =&gt; 1}, {a =&gt; 2}] %]
        Key a = [% a %]
    [%~ END %]
    </pre> <p>Would print:</p>  <pre>        Key a = 1
        Key a = 2
    </pre> <p>The FOREACH process uses the Template::Alloy::Iterator class to handle iterations (It is compatible with Template::Iterator). During the FOREACH loop an object blessed into the iterator class is stored in the variable &quot;loop&quot;.</p> <p>The loop variable provides the following information during a FOREACH:</p>  <pre>    index  - the current index
    max    - the max index of the list
    size   - the number of items in the list
    count  - index + 1
    number - index + 1
    first  - true if on the first item
    last   - true if on the last item
    next   - return the next item in the list
    prev   - return the previous item in the list
    odd    - return 1 if the current count is odd, 0 otherwise
    even   - return 1 if the current count is even, 0 otherwise
    parity - return &quot;odd&quot; if the current count is odd, &quot;even&quot; otherwise
    </pre> <p>The following:</p>  <pre>    [% FOREACH [1 .. 3] %] [% loop.count %]/[% loop.size %] [% END %]
    </pre> <p>Would print:</p>  <pre>     1/3  2/3  3/3
    </pre> <p>The iterator is also available using a plugin. This allows for access to multiple &quot;loop&quot; variables in a nested FOREACH directive.</p>  <pre>    [%~ USE outer_loop = Iterator([&quot;a&quot;, &quot;b&quot;]) %]
    [%~ FOREACH i = outer_loop %]
        [%~ FOREACH j = [&quot;X&quot;, &quot;Y&quot;] %]
           [% outer_loop.count %]-[% loop.count %] = ([% i %] and [% j %])
        [%~ END %]
    [%~ END %]
    </pre> <p>Would print:</p>  <pre>           1-1 = (a and X)
           1-2 = (a and Y)
           2-1 = (b and X)
           2-2 = (b and Y)
    </pre> <p>FOREACH may also be used as a post operative directive.</p>  <pre>    [% &quot;$i&quot; FOREACH i = [1 .. 5] %] =&gt; 12345
    </pre> </dd> 
<dt>&quot;GET&quot;</dt> 
<dd>Return the value of a variable or expression.  <pre>    [% GET a %]
    </pre> <p>The GET keyword may be omitted.</p>  <pre>    [% a %]
    [% 7 + 2 - 3 %] =&gt; 6
    </pre> <p>See the section on VARIABLES.</p> </dd> 
<dt>&quot;IF (IF / ELSIF / ELSE)&quot;</dt> 
<dd>Allows for conditional testing. Expects an expression as its only argument. If the expression is true, the contents of its block are processed. If false, the processor looks for an ELSIF block. If an ELSIF's expression is true then it is processed. Finally it looks for an ELSE block which is processed if none of the IF or ELSIF's expressions were true.  <pre>    [% IF a == b %]A equaled B[% END %]
    [% IF a == b -%]
        A equaled B
    [%- ELSIF a == c -%]
        A equaled C
    [%- ELSE -%]
        Couldn't determine that A equaled anything.
    [%- END %]
    </pre> <p>IF may also be used as a post operative directive.</p>  <pre>    [% 'A equaled B' IF a == b %]
    </pre> <p>Note: If you are using HTML::Template style documents, the TMPL_IF tag parses using the limited HTML::Template parsing rules. However, you may use EXPR=&quot;&quot; to embed a TT3 style expression.</p> </dd> 
<dt>&quot;INCLUDE&quot;</dt> 
<dd>Parse the contents of a file or block and insert them. Variables defined or modifications made to existing variables are discarded after a template is included.  <pre>    [% INCLUDE path/to/template.html %]
    [% INCLUDE &quot;path/to/template.html&quot; %]
    [% file = &quot;path/to/template.html&quot; %]
    [% INCLUDE $file %]
    [% BLOCK foo %]This is foo[% END %]
    [% INCLUDE foo %]
    </pre> <p>Arguments may also be passed to the template:</p>  <pre>    [% INCLUDE &quot;path/to/template.html&quot; a = &quot;An arg&quot; b = &quot;Another arg&quot; %]
    </pre> <p>Filenames must be relative to INCLUDE_PATH unless the ABSOLUTE or RELATIVE configuration items are set.</p> <p>Multiple filenames can be passed by separating them with a plus, a space, or commas (TT2 doesn't support the comma). Any supplied arguments will be used on all templates.</p>  <pre>    [% INCLUDE &quot;path/to/template.html&quot;,
               &quot;path/to/template2.html&quot; a = &quot;An arg&quot; b = &quot;Another arg&quot; %]
    </pre> <p>On Perl 5.6 on some platforms there may be some issues with the variable localization. There is no problem on 5.8 and greater.</p> </dd> 
<dt>&quot;INSERT&quot;</dt> 
<dd>Insert the contents of a file without template parsing. <p>Filenames must be relative to INCLUDE_PATH unless the ABSOLUTE or RELATIVE configuration items are set.</p> <p>Multiple filenames can be passed by separating them with a plus, a space, or commas (TT2 doesn't support the comma).</p>  <pre>    [% INSERT &quot;path/to/template.html&quot;,
              &quot;path/to/template2.html&quot; %]
    </pre> </dd> 
<dt>&quot;JS&quot;</dt> 
<dd>Only available if the COMPILE_JS configuration item is true (default is false). This requires the Template::Alloy::JS module to be installed. <p>Allow eval'ing the block of text as javascript. The block will be parsed and then eval'ed.</p>  <pre>    [% a = &quot;BimBam&quot; %]
    [%~ JS %]
        write('The variable a was &quot;' + get('a') + '&quot;');
        set('b', &quot;FooBar&quot;);
    [% END %]
    [% b %]
    </pre> <p>Would print:</p>  <pre>    The variable a was &quot;BimBam&quot;
    FooBar
    </pre> </dd> 
<dt>&quot;LAST&quot;</dt> 
<dd>Used to exit out of a WHILE or FOREACH loop.</dd> 
<dt>&quot;LOOP&quot;</dt> 
<dd>This directive operates similar to the HTML::Template loop directive. The LOOP directive expects a single variable name. This variable name should point to an arrayref of hashrefs. The keys of each hashref will be added to the variable stash when it is iterated.  <pre>    [% var a = [{b =&gt; 1}, {b =&gt; 2}, {b =&gt; 3}] %]
    [% LOOP a %] ([% b %]) [% END %]
    </pre> <p>Would print:</p>  <pre>     (1)  (2)  (3)
    </pre> <p>If Alloy is in HT mode and GLOBAL_VARS is false, the contents of the hashref will be the only items available during the loop iteration.</p> <p>If LOOP_CONTEXT_VARS is true, and $QR_PRIVATE is false (default when called through the output method), then the variables __first__, __last__, <br/> __inner__, __odd__, and __counter__ will be set. See the HTML::Template loop_context_vars configuration item for more information.</p> </dd> 
<dt>&quot;MACRO&quot;</dt> 
<dd>Takes a directive and turns it into a variable that can take arguments.  <pre>    [% MACRO foo(i, j) BLOCK %]You passed me [% i %] and [% j %].[% END %]
    [%~ foo(&quot;a&quot;, &quot;b&quot;) %]
    [% foo(1, 2) %]
    </pre> <p>Would print:</p>  <pre>    You passed me a and b.
    You passed me 1 and 2.
    </pre> <p>Another example:</p>  <pre>    [% MACRO bar(max) FOREACH i = [1 .. max] %]([% i %])[% END %]
    [%~ bar(4) %]
    </pre> <p>Would print:</p>  <pre>    (1)(2)(3)(4)
    </pre> <p>Starting with version 1.012 of Template::Alloy there is also a macro operator.</p>  <pre>    [% foo = -&gt;(i,j){ &quot;You passed me $i and $j&quot; } %]
    [% bar = -&gt;(max){ FOREACH i = [1 .. max]; i ; END } %]
    </pre> <p>See the Template::Alloy::Operator documentation for more examples.</p> </dd> 
<dt>&quot;META&quot;</dt> 
<dd>Used to define variables that will be available via either the template or component namespace. <p>Once defined, they cannot be overwritten.</p>  <pre>    [% template.foobar %]
    [%~ META foobar = 'baz' %]
    [%~ META foobar = 'bing' %]
    </pre> <p>Would print:</p>  <pre>    baz
    </pre> </dd> 
<dt>&quot;NEXT&quot;</dt> 
<dd>Used to go to the next iteration of a WHILE or FOREACH loop.</dd> 
<dt>&quot;PERL&quot;</dt> 
<dd>Only available if the EVAL_PERL configuration item is true (default is false). <p>Allow eval'ing the block of text as perl. The block will be parsed and then eval'ed.</p>  <pre>    [% a = &quot;BimBam&quot; %]
    [%~ PERL %]
        my $a = &quot;[% a %]&quot;;
        print &quot;The variable \$a was \&quot;$a\&quot;&quot;;
        $stash-&gt;set('b', &quot;FooBar&quot;);
    [% END %]
    [% b %]
    </pre> <p>Would print:</p>  <pre>    The variable $a was &quot;BimBam&quot;
    FooBar
    </pre> <p>During execution, anything printed to STDOUT will be inserted into the template. Also, the $stash and $context variables are set and are references to objects that mimic the interface provided by Template::Context and Template::Stash. These are provided for compatibility only. $self contains the current Template::Alloy object.</p> </dd> 
<dt>&quot;PROCESS&quot;</dt> 
<dd>Parse the contents of a file or block and insert them. Unlike INCLUDE, no variable localization happens so variables defined or modifications made to existing variables remain after the template is processed.  <pre>    [% PROCESS path/to/template.html %]
    [% PROCESS &quot;path/to/template.html&quot; %]
    [% file = &quot;path/to/template.html&quot; %]
    [% PROCESS $file %]
    [% BLOCK foo %]This is foo[% END %]
    [% PROCESS foo %]
    </pre> <p>Arguments may also be passed to the template:</p>  <pre>    [% PROCESS &quot;path/to/template.html&quot; a = &quot;An arg&quot; b = &quot;Another arg&quot; %]
    </pre> <p>Filenames must be relative to INCLUDE_PATH unless the ABSOLUTE or RELATIVE configuration items are set.</p> <p>Multiple filenames can be passed by separating them with a plus, a space, or commas (TT2 doesn't support the comma). Any supplied arguments will be used on all templates.</p>  <pre>    [% PROCESS &quot;path/to/template.html&quot;,
               &quot;path/to/template2.html&quot; a = &quot;An arg&quot; b = &quot;Another arg&quot; %]
    </pre> </dd> 
<dt>&quot;RAWPERL&quot;</dt> 
<dd>Only available if the EVAL_PERL configuration item is true (default is false). Similar to the PERL directive, but you will need to append to the $output variable rather than just calling PRINT.</dd> 
<dt>&quot;RETURN&quot;</dt> 
<dd>Used to exit the innermost block or template and continue processing in the surrounding block or template. <p>There are two changes from TT2 behavior. First, In Alloy, a RETURN during a MACRO call will only exit the MACRO. Second, the RETURN directive takes an optional variable name or expression, if passed, the MACRO will return this value instead of the normal text from the MACRO. The process_simple method will also return this value.</p> <p>You can also use the item, list, and hash return vmethods.</p>  <pre>    [% RETURN %]       # just exits
    [% RETURN &quot;foo&quot; %] # return value is foo
    [% &quot;foo&quot;.return %] # same thing
    </pre> </dd> 
<dt>&quot;SET&quot;</dt> 
<dd>Used to set variables.  <pre>   [% SET a = 1 %][% a %]             =&gt; &quot;1&quot;
   [% a = 1 %][% a %]                 =&gt; &quot;1&quot;
   [% b = 1 %][% SET a = b %][% a %]  =&gt; &quot;1&quot;
   [% a = 1 %][% SET a %][% a %]      =&gt; &quot;&quot;
   [% SET a = [1, 2, 3] %][% a.1 %]   =&gt; &quot;2&quot;
   [% SET a = {b =&gt; 'c'} %][% a.b %]  =&gt; &quot;c&quot;
    </pre> </dd> 
<dt>&quot;STOP&quot;</dt> 
<dd>Used to exit the entire process method (out of all blocks and templates). No content will be processed beyond this point.</dd> 
<dt>&quot;SWITCH&quot;</dt> 
<dd>Allow for SWITCH and CASE functionality.  <pre>   [% a = &quot;hi&quot; %]
   [% b = &quot;bar&quot; %]
   [% SWITCH a %]
       [% CASE &quot;foo&quot;           %]a was foo
       [% CASE b               %]a was bar
       [% CASE [&quot;hi&quot;, &quot;hello&quot;] %]You said hi or hello
       [% CASE DEFAULT         %]I don't know what you said
   [% END %]
    </pre> <p>Would print:</p>  <pre>   You said hi or hello
    </pre> </dd> 
<dt>&quot;TAGS&quot;</dt> 
<dd>Change the type of enclosing braces used to delineate template tags. This remains in effect until the end of the enclosing block or template or until the next TAGS directive. Either a named set of tags must be supplied, or two tags themselves must be supplied.  <pre>    [% TAGS html %]
    [% TAGS &lt;!-- --&gt; %]
    </pre> <p>The named tags are (duplicated from TT):</p>  <pre>    asp       =&gt; ['&lt;%',     '%&gt;'    ], # ASP
    default   =&gt; ['\[%',    '%\]'   ], # default
    html      =&gt; ['&lt;!--',   '--&gt;'   ], # HTML comments
    mason     =&gt; ['&lt;%',     '&gt;'     ], # HTML::Mason
    metatext  =&gt; ['%%',     '%%'    ], # Text::MetaText
    php       =&gt; ['&lt;\?',    '\?&gt;'   ], # PHP
    star      =&gt; ['\[\*',   '\*\]'  ], # TT alternate
    template  =&gt; ['\[%',    '%\]'   ], # Normal Template Toolkit
    template1 =&gt; ['[\[%]%', '%[%\]]'], # allow TT1 style
    tt2       =&gt; ['\[%',    '%\]'   ], # TT2
    </pre> <p>If custom tags are supplied, by default they are escaped using quotemeta. You may also pass explicitly quoted strings, or regular expressions as arguments as well (if your regex begins with a ', &quot;, or / you must quote it.</p>  <pre>    [% TAGS [&lt;] [&gt;] %]          matches &quot;[&lt;] tag [&gt;]&quot;
    [% TAGS '[&lt;]' '[&gt;]' %]      matches &quot;[&lt;] tag [&gt;]&quot;
    [% TAGS &quot;[&lt;]&quot; &quot;[&gt;]&quot; %]      matches &quot;[&lt;] tag [&gt;]&quot;
    [% TAGS /[&lt;]/ /[&gt;]/ %]      matches &quot;&lt; tag &gt;&quot;
    [% TAGS ** ** %]            matches &quot;** tag **&quot;
    [% TAGS /**/ /**/ %]        Throws an exception.
    </pre> <p>You should be sure that the start tag does not include grouping parens or INTERPOLATE will not function properly.</p> </dd> 
<dt>&quot;THROW&quot;</dt> 
<dd>Allows for throwing an exception. If the exception is not caught via the TRY DIRECTIVE, the template will abort processing of the directive.  <pre>    [% THROW mytypes.sometime 'Something happened' arg1 =&gt; val1 %]
    </pre> <p>See the TRY directive for examples of usage.</p> </dd> 
<dt>&quot;TRY&quot;</dt> 
<dd>The TRY block directive will catch exceptions that are thrown while processing its block (It cannot catch parse errors unless they are in included files or evaltt'ed strings. The TRY block will then look for a CATCH block that will be processed. While it is being processed, the &quot;error&quot; variable will be set with the thrown exception as the value. After the TRY block - the FINAL block will be ran whether or not an error was thrown (unless a CATCH block throws an error). <p>Note: Parse errors cannot be caught unless they are in an eval FILTER, or are in a separate template being INCLUDEd or PROCESSed.</p>  <pre>    [% TRY %]
    Nothing bad happened.
    [% CATCH %]
    Caught the error.
    [% FINAL %]
    This section runs no matter what happens.
    [% END %]
    </pre> <p>Would print:</p>  <pre>    Nothing bad happened.
    This section runs no matter what happens.
    </pre> <p>Another example:</p>  <pre>    [% TRY %]
    [% THROW &quot;Something happened&quot; %]
    [% CATCH %]
      Error:               [% error %]
      Error.type:          [% error.type %]
      Error.info:          [% error.info %]
    [% FINAL %]
      This section runs no matter what happens.
    [% END %]
    </pre> <p>Would print:</p>  <pre>      Error:               undef error - Something happened
      Error.type:          undef
      Error.info:          Something happened
      This section runs no matter what happens.
    </pre> <p>You can give the error a type and more information including named arguments. This information replaces the &quot;info&quot; property of the exception.</p>  <pre>    [% TRY %]
    [% THROW foo.bar &quot;Something happened&quot; &quot;grrrr&quot; foo =&gt; 'bar' %]
    [% CATCH %]
      Error:               [% error %]
      Error.type:          [% error.type %]
      Error.info:          [% error.info %]
      Error.info.0:        [% error.info.0 %]
      Error.info.1:        [% error.info.1 %]
      Error.info.args.0:   [% error.info.args.0 %]
      Error.info.foo:      [% error.info.foo %]
    [% END %]
    </pre> <p>Would print something like:</p>  <pre>      Error:               foo.bar error - HASH(0x82a395c)
      Error.type:          foo.bar
      Error.info:          HASH(0x82a395c)
      Error.info.0:        Something happened
      Error.info.1:        grrrr
      Error.info.args.0:   Something happened
      Error.info.foo:      bar
    </pre> <p>You can also give the CATCH block a type to catch. And you can nest TRY blocks. If types are specified, Alloy will try and find the closest matching type. Also, an error object can be re-thrown using $error as the argument to THROW.</p>  <pre>    [% TRY %]
      [% TRY %]
        [% THROW foo.bar &quot;Something happened&quot; %]
      [% CATCH bar %]
        Caught bar.
      [% CATCH DEFAULT %]
        Caught default - but re-threw.
        [% THROW $error %]
      [% END %]
    [% CATCH foo %]
      Caught foo.
    [% CATCH foo.bar %]
      Caught foo.bar.
    [% CATCH %]
      Caught anything else.
    [% END %]
    </pre> <p>Would print:</p>  <pre>        Caught default - but re-threw.
      Caught foo.bar.
    </pre> </dd> 
<dt>&quot;UNLESS&quot;</dt> 
<dd>Same as IF but condition is negated.  <pre>    [% UNLESS 0 %]hi[% END %]  =&gt; hi
    </pre> <p>Can also be a post operative directive.</p> </dd> 
<dt>&quot;USE&quot;</dt> 
<dd>Allows for loading a Template::Toolkit style plugin.  <pre>    [% USE iter = Iterator(['foo', 'bar']) %]
    [%~ iter.get_first %]
    [% iter.size %]
    </pre> <p>Would print:</p>  <pre>    foo
    2
    </pre> <p>Note that it is possible to send arguments to the new object constructor. It is also possible to omit the variable name being assigned. In that case the name of the plugin becomes the variable.</p>  <pre>    [% USE Iterator(['foo', 'bar', 'baz']) %]
    [%~ Iterator.get_first %]
    [% Iterator.size %]
    </pre> <p>Would print:</p>  <pre>    foo
    3
    </pre> <p>Plugins that are loaded are looked up for in the namespace listed in the PLUGIN_BASE directive which defaults to Template::Plugin. So in the previous example, if Template::Toolkit was installed, the iter object would loaded by the class Template::Plugin::Iterator. In Alloy, an effective way to disable plugins is to set the PLUGIN_BASE to a non-existent base such as &quot;_&quot; (In TT it will still fall back to look in Template::Plugin).</p> <p>Note: The iterator plugin will fall back and use Template::Alloy::Iterator if Template::Toolkit is not installed. No other plugins come installed with Template::Alloy.</p> <p>The names of the Plugin being loaded from PLUGIN_BASE are case insensitive. However, using case insensitive names is bad as it requires scanning the @INC directories for any module matching the PLUGIN_BASE and caching the result (OK - not that bad).</p> <p>If the plugin is not found and the LOAD_PERL directive is set, then Alloy will try and load a module by that name (note: this type of lookup is case sensitive and will not scan the @INC dirs for a matching file).</p>  <pre>    # The LOAD_PERL directive should be set to 1
    [% USE ta = Template::Alloy %]
    [%~ ta.dump_parse_expr('2 * 3') %]
    </pre> <p>Would print:</p>  <pre>    [[undef, '*', 2, 3], 0];
    </pre> <p>See the PLUGIN_BASE, and PLUGINS configuration items.</p> <p>See the documentation for Template::Manual::Plugins.</p> </dd> 
<dt>&quot;VIEW&quot;</dt> 
<dd>Implement a TT style view. For more information, please see the Template::View documentation. This DIRECTIVE will correctly parse the arguments and then pass them along to a newly created Template::View object. It will fail if Template::View can not be found.</dd> 
<dt>&quot;WHILE&quot;</dt> 
<dd>Will process a block of code while a condition is true.  <pre>    [% WHILE i &lt; 3 %]
        [%~ i = i + 1 %]
        i = [% i %]
    [%~ END %]
    </pre> <p>Would print:</p>  <pre>        i = 1
        i = 2
        i = 3
    </pre> <p>You could also do:</p>  <pre>    [% i = 4 %]
    [% WHILE (i = i - 1) %]
        i = [% i %]
    [%~ END %]
    </pre> <p>Would print:</p>  <pre>        i = 3
        i = 2
        i = 1
    </pre> <p>Note that (f = f - 1) is a valid expression that returns the value of the assignment. The parenthesis are not optional.</p> <p>WHILE has a built in limit of 1000 iterations. This is controlled by the global variable $WHILE_MAX in Template::Alloy.</p> <p>WHILE may also be used as a post operative directive.</p>  <pre>    [% &quot;$i&quot; WHILE (i = i + 1) &lt; 7 %] =&gt; 123456
    </pre> </dd> 
<dt>&quot;WRAPPER&quot;</dt> 
<dd>Block directive. Processes contents of its block and then passes them in the [% content %] variable to the block or filename listed in the WRAPPER tag.  <pre>    [% WRAPPER foo b = 23 %]
    My content to be processed ([% b %]).[% a = 2 %]
    [% END %]
    [% BLOCK foo %]
    A header ([% a %]).
    [% content %]
    A footer ([% a %]).
    [% END %]
    </pre> <p>This would print.</p>  <pre>    A header (2).
    My content to be processed (23).
    A footer (2).
    </pre> <p>The WRAPPER directive may also be used as a post operative directive.</p>  <pre>    [% BLOCK baz %]([% content %])[% END -%]
    [% &quot;foobar&quot; WRAPPER baz %]
    </pre> <p>Would print</p>  <pre>    (foobar)');
    </pre> <p>Multiple filenames can be passed by separating them with a plus, a space, or commas (TT2 doesn't support the comma). Any supplied arguments will be used on all templates. Wrappers are processed in reverse order, so that the first wrapper listed will surround each subsequent wrapper listed. Variables from inner wrappers are available to the next wrapper that surrounds it.</p>  <pre>    [% WRAPPER &quot;path/to/outer.html&quot;,
               &quot;path/to/inner.html&quot; a = &quot;An arg&quot; b = &quot;Another arg&quot; %]
    </pre> </dd>
</dl> <h2>DIRECTIVES (HTML::Template Style)</h2>
<p>HTML::Template templates use directives that look similar to the following:</p>

<pre>    &lt;TMPL_VAR NAME=&quot;foo&quot;&gt;
    &lt;TMPL_IF NAME=&quot;bar&quot;&gt;
      BAR
    &lt;/TMPL_IF&gt;
</pre>
<p>The normal set of HTML::Template directives are TMPL_VAR, TMPL_IF, TMPL_ELSE, TMPL_UNLESS, TMPL_INCLUDE, and TMPL_LOOP. These tags should have either a NAME attribute, an EXPR attribute, or a bare variable name that is used to specify the value to be operated. If a NAME is specified, it may only be a single level value (as opposed to a TT chained variable). In the case of the TMPL_INCLUDE directive, the NAME is the file to be included.</p>
<p>In Alloy, the EXPR attribute can be used with any of these types to specify TT compatible variable or expression that will be used for the value.</p>

<pre>    &lt;TMPL_VAR NAME=&quot;foo&quot;&gt;          Prints the value contained in foo
    &lt;TMPL_VAR foo&gt;                 Prints the value contained in foo
    &lt;TMPL_VAR EXPR=&quot;foo&quot;&gt;          Prints the value contained in foo
    &lt;TMPL_VAR NAME=&quot;foo.bar.baz&quot;&gt;  Prints the value contained in {'foo.bar.baz'}
    &lt;TMPL_VAR EXPR=&quot;foo.bar.baz&quot;&gt;  Prints the value contained in {foo}-&gt;{bar}-&gt;{baz}
    &lt;TMPL_IF foo&gt;                  Prints FOO if foo is true
      FOO
    &lt;/TMPL_IF
    &lt;TMPL_UNLESS foo&gt;              Prints FOO unless foo is true
      FOO
    &lt;/TMPL_UNLESS
    &lt;TMPL_INCLUDE NAME=&quot;foo.ht&quot;&gt;   Includes the template in &quot;foo.ht&quot;
    &lt;TMPL_LOOP foo&gt;                Iterates on the arrayref foo
      &lt;TMPL_VAR name&gt;
    &lt;/TMPL_LOOP&gt;
</pre>
<p>Template::Alloy makes all of the other TT3 directives available in addition to the normal set of HTML::Template directives. For example, the following is valid in Alloy.</p>

<pre>    &lt;TMPL_MACRO bar(n) BLOCK&gt;You said &lt;TMPL_VAR n&gt;&lt;/TMPL_MACRO&gt;
    &lt;TMPL_GET bar(&quot;hello&quot;)&gt;
</pre>
<p>The TMPL_VAR tag may also include an optional ESCAPE attribute. This specifies how the value of the tag should be escaped prior to substituting into the template.</p>

<pre>    Escape value |   Type of escape
    ---------------------------------
    HTML, 1      |   HTML encoding
    URL          |   URL encoding
    JS           |   basic javascript encoding (\n, \r, and \&quot;)
    NONE, 0      |   No encoding (default).
</pre>
<p>The TMPL_VAR tag may also include an optional DEFAULT attribute that contains a string that will be used if the variable returns false.</p>

<pre>    &lt;TMPL_VAR foo DEFAULT=&quot;Foo was false&quot;&gt;
</pre> <h2>CHOMPING</h2>
<p>Chomping refers to the handling of whitespace immediately before and immediately after template tags. By default, nothing happens to this whitespace. Modifiers can be placed just inside the opening and just before the closing tags to control this behavior.</p>
<p>Additionally, the PRE_CHOMP and POST_CHOMP configuration variables can be set and will globally control all chomping behavior for tags that do not have their own chomp modifier. PRE_CHOMP and POST_CHOMP can be set to any of the following values:</p>

<pre>    none:      0   +   Template::Constants::CHOMP_NONE
    one:       1   -   Template::Constants::CHOMP_ONE
    collapse:  2   =   Template::Constants::CHOMP_COLLAPSE
    greedy:    3   ~   Template::Constants::CHOMP_GREEDY
</pre>
<dl> 
<dt>CHOMP_NONE</dt> 
<dd>Don't do any chomping. The &quot;+&quot; sign is used to indicate CHOMP_NONE.  <pre>    Hello.
    [%+ &quot;Hi.&quot; +%]
    Howdy.
    </pre> <p>Would print:</p>  <pre>    Hello.
    Hi.
    Howdy.
    </pre> </dd> 
<dt>CHOMP_ONE (formerly known as CHOMP_ALL)</dt> 
<dd>Delete any whitespace up to the adjacent newline. The &quot;-&quot; is used to indicate CHOMP_ONE.  <pre>    Hello.
    [%- &quot;Hi.&quot; -%]
    Howdy.
    </pre> <p>Would print:</p>  <pre>    Hello.
    Hi.
    Howdy.
    </pre> </dd> 
<dt>CHOMP_COLLAPSE</dt> 
<dd>Collapse adjacent whitespace to a single space. The &quot;=&quot; is used to indicate CHOMP_COLLAPSE.  <pre>    Hello.
    [%= &quot;Hi.&quot; =%]
    Howdy.
    </pre> <p>Would print:</p>  <pre>    Hello. Hi. Howdy.
    </pre> </dd> 
<dt>CHOMP_GREEDY</dt> 
<dd>Remove all adjacent whitespace. The &quot;~&quot; is used to indicate CHOMP_GREEDY.  <pre>    Hello.
    [%~ &quot;Hi.&quot; ~%]
    Howdy.
    </pre> <p>Would print:</p>  <pre>    Hello.Hi.Howdy.
    </pre> </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The following configuration variables are supported (in alphabetical order). Note: for further discussion you can refer to the TT config documentation.</p>
<p>Items may be passed in upper or lower case. If lower case names are passed they will be resolved to uppercase during the &quot;new&quot; method.</p>
<p>All of the variables in this section can be passed to the &quot;new&quot; constructor.</p>

<pre>    my $obj = Template::Alloy-&gt;new(
        VARIABLES  =&gt; \%hash_of_variables,
        AUTO_RESET =&gt; 0,
        TRIM       =&gt; 1,
        POST_CHOMP =&gt; &quot;=&quot;,
        PRE_CHOMP  =&gt; &quot;-&quot;,
    );
</pre>
<dl> 
<dt>ABSOLUTE</dt> 
<dd>Boolean. Default false. Are absolute paths allowed for included files.</dd> 
<dt>ADD_LOCAL_PATH</dt> 
<dd>If true, allows calls include_filename to temporarily add the directory of the current template being processed to the INCLUDE_PATHS arrayref. This allows templates to refer to files in the local template directory without specifying the local directory as part of the filename. Default is 0. If set to a negative value, the current directory will be added to the end of the current INCLUDE_PATHS. <p>This property may also be set in the template using the CONFIG directive.</p>  <pre>    [% CONFIG ADD_LOCAL_PATH =&gt; 1 %]
    </pre> </dd> 
<dt>ANYCASE</dt> 
<dd>Allow directive matching to be case insensitive.  <pre>    [% get 23 %] prints 23 with ANYCASE =&gt; 1
    </pre> </dd> 
<dt>AUTO_RESET</dt> 
<dd>Boolean. Default 1. Clear blocks that were set during the process method.</dd> 
<dt>AUTO_EVAL</dt> 
<dd>Boolean. Default 0 (default 1 in Velocity syntax). If set to true, double quoted strings will automatically be passed to the eval filter. This configuration option may also be passed to the CONFIG directive.</dd> 
<dt>AUTO_FILTER</dt> 
<dd>Can be the name of any filter. Default undef. Any variable returned by a GET directive (including implicit GET) will be passed to the named filter. This configuration option may also be passed to the CONFIG directive.  <pre>    # with AUTO_FILTER =&gt; 'html'
    [% f = &quot;&amp;&quot;; GET f %] prints &amp;amp;
    [% f = &quot;&amp;&quot;; f %]     prints &amp;amp; (implicit GET)
    </pre> <p>If a variable already has another filter applied the AUTO_FILTER is not applied. The &quot;none&quot; scalar virtual method has been added to allow for using variables without reapplying filters.</p>  <pre>    # with AUTO_FILTER =&gt; 'html'
    [% f = &quot;&amp;&quot;;  f | none %] prints &amp;
    [% f = &quot;&amp;&quot;; g = f; g %]  prints &amp;amp;
    [% f = &quot;&amp;&quot;; g = f; g | none %]  prints &amp; (because g = f is a SET directive)
    [% f = &quot;&amp;&quot;; g = GET f; g | none %]  prints &amp;amp; (because the actual GET directive was called)
    </pre> </dd> 
<dt>BLOCKS</dt> 
<dd>Only available via when using the process interface. <p>A hashref of blocks that can be used by the process method.</p>  <pre>    BLOCKS =&gt; {
        block_1 =&gt; sub { ... }, # coderef that returns a block
        block_2 =&gt; 'A String',  # simple string
    },
    </pre> <p>Note that a Template::Document cannot be supplied as a value (TT supports this). However, it is possible to supply a value that is equal to the hashref returned by the load_template method.</p> </dd> 
<dt>CACHE_SIZE</dt> 
<dd>Number of compiled templates to keep in memory. Default undef. Undefined means to allow all templates to cache. A value of 0 will force no caching. The cache mechanism will clear templates that have not been used recently.</dd> 
<dt>CACHE_STR_REFS</dt> 
<dd>Default 1. If set, any string refs will have an MD5 sum taken that will then be used for caching the document - both in memory and on the file system (if configured). This will give a significant speed boost. Note that this affects strings passed to the EVALUATE directive or eval filters as well. It may be set using the CONFIG directive.</dd> 
<dt>CALL_CONTEXT (Not in TT)</dt> 
<dd>Can be one of 'item', 'list', or 'smart'. The default type is 'smart'. The CALL_CONTEXT configuration specifies in what Perl context coderefs and methods used in the processed templates will be called. TT historically has avoided the distinction of item (scalar) vs list context. To avoid worrying about this, TT introduced 'smart' context. The &quot;@()&quot; and &quot;$()&quot; context specifiers make it easier to use CALL_CONTEXT in some situations. <p>The following table shows the relationship between the various contexts:</p>  <pre>       return values      smart context   list context    item context
       -------------      -------------   ------------    ------------
    A   'foo'              'foo'           ['foo']         'foo'
    B   undef              undef           [undef]         undef
    C   (no return value)  undef           []              undef
    D   (7)                7               [7]             7
    E   (7,8,9)            [7,8,9]         [7,8,9]         9
    F   @a = (7)           7               [7]             1
    G   @a = (7,8,9)       [7,8,9]         [7,8,9]         3
    H   ({b=&gt;&quot;c&quot;})         {b=&gt;&quot;c&quot;}        [{b=&gt;&quot;c&quot;}]      {b=&gt;&quot;c&quot;}
    I   ([1])              [1]             [[1]]           [1]
    J   ([1],[2])          [[1],[2]]       [[1],[2]]       [2]
    K   [7,8,9]            [7,8,9]         [[7,8,9]]       [7,8,9]
    L   (undef, &quot;foo&quot;)     die &quot;foo&quot;       [undef, &quot;foo&quot;]  &quot;foo&quot;
    M   wantarray?1:0      1               [1]             0
    </pre> <p>Cases F, H, I and M are common sticking points of the smart context in TT2. Note that list context always returns an arrayref from a method or function call. Smart context can give confusing results sometimes, especially the I and J cases. Case L for smart match is very surprising.</p> <p>The list and item context provide another feature for method calls. In smart context, TT will look for a hash key in the object by the same name as the method, if a method by that name doesn't exist. In item and list context Alloy will die if a method by that name cannot be found.</p> <p>The CALL_CONTEXT configuration item can be passed to new or it may also be set during runtime using the CONFIG directive. The following method call would be in list context:</p>  <pre>    [% CONFIG CALL_CONTEXT =&gt; 'list';
       results = my_obj.get_results;
       CONFIG CALL_CONTEXT =&gt; 'smart'
    %]
    </pre> <p>Note that we needed to restore CALL_CONTEXT to the default 'smart' value. Template::Alloy has added the &quot;@()&quot; (list) and the &quot;$()&quot; (item) context specifiers. The previous example could be written as:</p>  <pre>    [% results = @( my_obj.get_results ) %]
    </pre> <p>To call that same method in item (scalar) context you would do the following:</p>  <pre>    [% results = $( my_obj.get_results ) %]
    </pre> <p>The &quot;@()&quot; and &quot;$()&quot; operators are based on the Perl 6 counterpart.</p> </dd> 
<dt>COMPILE_DIR</dt> 
<dd>Base directory to store compiled templates. Default undef. Compiled templates will only be stored if one of COMPILE_DIR and COMPILE_EXT is set. <p>If set, the AST of parsed documents will be cached. If COMPILE_PERL is set, the compiled perl code will also be stored.</p> </dd> 
<dt>COMPILE_EXT</dt> 
<dd>Extension to add to stored compiled template filenames. Default undef. <p>If set, the AST of parsed documents will be cached. If COMPILE_PERL is set, the compiled perl code will also be stored.</p> </dd> 
<dt>COMPILE_JS</dt> 
<dd>Default false. <p>Requires installation of Template::Alloy::JS. When enabled, the parsed templates will be translated into Javascript and executed using the V8 javascript engine. If compile_dir is also set, this compiled javascript will be cached to disk.</p> <p>If your templates are short, there is little benefit to using this other than you can then use the JS directive. If your templates are long or you are running in a cached environment, this will speed up your templates.</p> <p>Certain limitations exist when COMPILE_JS is set, most notably the USE and VIEW directives are not supported, and method calls on objects passed to the template do not work (code refs passed in do work however). These limitations are due to the nature of JavaScript::V8 bind and Perl/JavaScript OO differences.</p> </dd> 
<dt>COMPILE_PERL</dt> 
<dd>Default false. <p>If set to 1 or 2, will translate the normal AST into a perl 5 code document. This document can then be executed directly, cached in memory, or cached on the file system depending upon the configuration items set.</p> <p>If set to 1, a perl code document will always be generated.</p> <p>If set to 2, a perl code document will only be generated if an AST has already been cached for the document. This should give a speed benefit and avoid extra compilation unless the document has been used more than once.</p> <p>If Alloy is running in a cached environment such as mod_perl, then using compile_perl can offer some speed benefit and makes Alloy faster than Text::Tmpl and as fast as HTML::Template::Compiled (but Alloy has more features).</p> <p>If you are not running in a cached environment, such as from commandline, or from CGI, it is generally faster to only run from the AST (with COMPILE_PERL =&gt; 0).</p> </dd> 
<dt>CONSTANTS</dt> 
<dd>Hashref. Used to define variables that will be &quot;folded&quot; into the compiled template. Variables defined here cannot be overridden.  <pre>    CONSTANTS =&gt; {my_constant =&gt; 42},
    A template containing:
    [% constants.my_constant %]
    Will have the value 42 compiled in.
    </pre> <p>Constants defined in this way can be chained as in [% constant.foo.bar.baz %].</p> </dd> 
<dt>CONSTANT_NAMESPACE</dt> 
<dd>Allow for setting the top level of values passed in CONSTANTS. Default value is 'constants'.</dd> 
<dt>DEBUG</dt> 
<dd>Takes a list of constants |'ed together which enables different debugging modes. Alternately the lowercase names may be used (multiple values joined by a &quot;,&quot;).  <pre>    The only supported TT values are:
    DEBUG_UNDEF (2)    - debug when an undefined value is used (now easier to use STRICT)
    DEBUG_DIRS  (8)    - debug when a directive is used.
    DEBUG_ALL   (2047) - turn on all debugging.
    Either of the following would turn on undef and directive debugging:
    DEBUG =&gt; 'undef, dirs',            # preferred
    DEBUG =&gt; 2 | 8,
    DEBUG =&gt; DEBUG_UNDEF | DEBUG_DIRS, # constants from Template::Constants
    </pre> </dd> 
<dt>DEBUG_FORMAT</dt> 
<dd>Change the format of messages inserted when DEBUG has DEBUG_DIRS set on. This essentially the same thing as setting the format using the DEBUG directive.</dd> 
<dt>DEFAULT</dt> 
<dd>The name of a default template file to use if the passed one is not found.</dd> 
<dt>DELIMITER</dt> 
<dd>String to use to split INCLUDE_PATH with. Default is :. It is more straight forward to just send INCLUDE_PATH an arrayref of paths.</dd> 
<dt>DUMP</dt> 
<dd>Configures the behavior of the DUMP tag. May be set to 0, a hashref, or another true value. Default is true. <p>If set to 0, all DUMP directives will do nothing. This is useful if you would like to turn off the DUMP directives under some environments.</p> <p>IF set to a true value (or undefined) then DUMP directives will operate.</p> <p>If set to a hashref, the values of the hash can be used to configure the operation of the DUMP directives. The following are the values that can be set in this hash.</p> </dd>
</dl> <dl> 
<dt>EntireStash</dt> 
<dd>Default 1. If set to 0, then the DUMP directive will not print the entire contents of the stash when a DUMP directive is called without arguments.</dd> 
<dt>handler</dt> 
<dd>Defaults to an internal coderef. If set to a coderef, the DUMP directive will pass the arguments to be dumped and expects a string with the dumped data. This gives complete control over the dump process. <p>Note 1: The default handler makes sure that values matching the private variable regex are not included. If you install your own handler, you will need to take care of these variables if you intend for them to not be shown.</p> <p>Note 2: If you would like the name of the variable to be dumped, include the string '$VAR1' and the DUMP directive will interpolate the value. For example, to dump all output as YAML - you could do the following:</p>  <pre>    DUMP =&gt; {
       handler =&gt; sub {
           require YAML;
           return &quot;\$VAR1 =\n&quot;.YAML::Dump(shift);
       },
    }
    </pre> </dd> 
<dt>header</dt> 
<dd>Default 1. Controls whether a header is printed for each DUMP directive. The header contains the file and line number the DUMP directive was called from. If set to 0 the headers are disabled.</dd> 
<dt>html</dt> 
<dd>Defaults to 1 if $ENV{'REQUEST_METHOD'} is set - 0 otherwise. If set to 1, then the output of the DUMP directive is passed to the html filter and encased in &quot;pre&quot; tags. If set to 0 no html encoding takes place.</dd> 
<dt>Sortkeys, Useqq, Ident, Pad, etc</dt> 
<dd>Any of the Data::Dumper configuration items may be passed.</dd>
</dl> 
<dl> 
<dt>ENCODING</dt> 
<dd>Default undef. If set, and if Perl version is greater than or equal to 5.7.3 (when Encode.pm was first included), then Encode::decode will be called every time a template file is processed and will be passed the value of ENCODING and text from the template. <p>This item can also be set using [% CONFIG ENCODING =&gt; encoding %] before calling INCLUDE or PROCESS directives to change encodings on the fly.</p> </dd> 
<dt>END_TAG</dt> 
<dd>Set a string to use as the closing delimiter for TT. Default is &quot;%]&quot;.</dd> 
<dt>ERROR</dt> 
<dd>Used as a fall back when the processing of a template fails. May either be a single filename that will be used in all cases, or may be a hashref of options where the keynames represent error types that will be handled by the filename in their value. A key named default will be used if no other matching keyname can be found. The selection process is similar to that of the TRY/CATCH/THROW directives (see those directives for more information).  <pre>    my $t = Template::Alloy-&gt;new({
        ERROR =&gt; 'general/catch_all_errors.html',
    });
    my $t = Template::Alloy-&gt;new({
        ERROR =&gt; {
            default   =&gt; 'general/catch_all_errors.html',
            foo       =&gt; 'catch_all_general_foo_errors.html',
            'foo.bar' =&gt; 'catch_foo_bar_errors.html',
        },
    });
    </pre> <p>Note that the ERROR handler will only be used for errors during the processing of the main document. It will not catch errors that occur in templates found in the PRE_PROCESS, POST_PROCESS, and WRAPPER configuration items.</p> </dd> 
<dt>ERRORS</dt> 
<dd>Same as the ERROR configuration item. Both may be used interchangeably.</dd> 
<dt>EVAL_PERL</dt> 
<dd>Boolean. Default false. If set to a true value, PERL and RAWPERL blocks will be allowed to run. This is a potential security hole, as arbitrary perl can be included in the template. If Template::Toolkit is installed, a true EVAL_PERL value also allows the perl and evalperl filters to be used.</dd> 
<dt>FILTERS</dt> 
<dd>Allow for passing in TT style filters.  <pre>    my $filters = {
        filter1 =&gt;  sub { my $str = shift; $s =~ s/./1/gs; $s },
        filter2 =&gt; [sub { my $str = shift; $s =~ s/./2/gs; $s }, 0],
        filter3 =&gt; [sub { my ($context, @args) = @_; return sub { my $s = shift; $s =~ s/./3/gs; $s } }, 1],
    };
    my $str = q{
        [% a = &quot;Hello&quot; %]
        1 ([% a | filter1 %])
        2 ([% a | filter2 %])
        3 ([% a | filter3 %])
    };
    my $obj = Template::Alloy-&gt;new(FILTERS =&gt; $filters);
    $obj-&gt;process(\$str) || die $obj-&gt;error;
    </pre> <p>Would print:</p>  <pre>        1 (11111)
        2 (22222)
        3 (33333)
    </pre> <p>Filters passed in as an arrayref should contain a coderef and a value indicating if they are dynamic or static (true meaning dynamic). The dynamic filters are passed the pseudo context object and any arguments and should return a coderef that will be called as the filter. The filter coderef is then passed the string.</p> </dd> 
<dt>GLOBAL_CACHE</dt> 
<dd>Default 0. If true, documents will be cached in $Template::Alloy::GLOBAL_CACHE. It may also be passed a hashref, in which case the documents will be cached in the passed hashref. <p>The TT, Tmpl, and velocity will automatically cache documents in the object. The HTML::Template interface uses a new object each time. Setting the HTML::Template's CACHE configuration is the same as setting GLOBAL_CACHE.</p> </dd> 
<dt>INCLUDE_PATH</dt> 
<dd>A string or an arrayref or coderef that returns an arrayref that contains directories to look for files included by processed templates. Defaults to &quot;.&quot; (the current directory).</dd> 
<dt>INCLUDE_PATHS</dt> 
<dd>Non-TT item. Same as INCLUDE_PATH but only takes an arrayref. If not specified then INCLUDE_PATH is turned into an arrayref and stored in INCLUDE_PATHS. Overrides INCLUDE_PATH.</dd> 
<dt>INTERPOLATE</dt> 
<dd>Boolean. Specifies whether variables in text portions of the template will be interpolated. For example, the $variable and ${var.value} would be substituted with the appropriate values from the variable cache (if INTERPOLATE is on).  <pre>    [% IF 1 %]The variable $variable had a value ${var.value}[% END %]
    </pre> </dd> 
<dt>LOAD_PERL</dt> 
<dd>Indicates if the USE directive can fall back and try and load a perl module if the indicated module was not found in the PLUGIN_BASE path. See the USE directive. This configuration has no bearing on the COMPILE_PERL directive used to indicate using compiled perl documents.</dd> 
<dt>MAX_EVAL_RECURSE (Alloy only)</dt> 
<dd>Will use $Template::Alloy::MAX_EVAL_RECURSE if not present. Default is 50. Prevents runaway on the following:  <pre>    [% f = &quot;[% f|eval %]&quot; %][% f|eval %]
    </pre> </dd> 
<dt>MAX_MACRO_RECURSE (Alloy only)</dt> 
<dd>Will use $Template::Alloy::MAX_MACRO_RECURSE if not present. Default is 50. Prevents runaway on the following:  <pre>    [% MACRO f BLOCK %][% f %][% END %][% f %]
    </pre> </dd> 
<dt>NAMESPACE</dt> 
<dd>No Template::Namespace::Constants support. Hashref of hashrefs representing constants that will be folded into the template at compile time.  <pre>    Template::Alloy-&gt;new(NAMESPACE =&gt; {constants =&gt; {
         foo =&gt; 'bar',
    }});
    </pre> <p>Is the same as</p>  <pre>    Template::Alloy-&gt;new(CONSTANTS =&gt; {
         foo =&gt; 'bar',
    });
    </pre> <p>Any number of hashes can be added to the NAMESPACE hash.</p> </dd> 
<dt>NEGATIVE_STAT_TTL (Not in TT)</dt> 
<dd>Defaults to STAT_TTL which defaults to $STAT_TTL which defaults to 1. <p>Similar to STAT_TTL - but represents the time-to-live seconds until a document that was not found is checked again against the system for modifications. Setting this number higher will allow for fewer file system accesses. Setting it to a negative number will allow for the file system to be checked every hit.</p> </dd> 
<dt>NO_INCLUDES</dt> 
<dd>Default false. If true, calls to INCLUDE, PROCESS, WRAPPER and INSERT will fail. This option is also available when using the process method.</dd> 
<dt>OUTPUT</dt> 
<dd>Alternate way of passing in the output location for processed templates. If process is not passed an output argument, it will look for this value. <p>See the process method for a listing of possible values.</p> </dd> 
<dt>OUTPUT_PATH</dt> 
<dd>Base path for files written out via the process method or via the redirect and file filters. See the redirect virtual method and the process method for more information.</dd> 
<dt>PLUGINS</dt> 
<dd>A hashref of mappings of plugin modules.  <pre>   PLUGINS =&gt; {
      Iterator =&gt; 'Template::Plugin::Iterator',
      DBI      =&gt; 'MyDBI',
   },
    </pre> <p>See the USE directive for more information.</p> </dd> 
<dt>PLUGIN_BASE</dt> 
<dd>Default value is Template::Plugin. The base module namespace that template plugins will be looked for. See the USE directive for more information. May be either a single namespace, or an arrayref of namespaces.</dd> 
<dt>POST_CHOMP</dt> 
<dd>Set the type of chomping at the ending of a tag. See the section on chomping for more information.</dd> 
<dt>POST_PROCESS</dt> 
<dd>Only available via when using the process interface. <p>A list of templates to be processed and appended to the content after the main template. During this processing the &quot;template&quot; namespace will contain the name of the main file being processed.</p> <p>This is useful for adding a global footer to all templates.</p> </dd> 
<dt>PRE_CHOMP</dt> 
<dd>Set the type of chomping at the beginning of a tag. See the section on chomping for more information.</dd> 
<dt>PRE_DEFINE</dt> 
<dd>Same as the VARIABLES configuration item.</dd> 
<dt>PRE_PROCESS</dt> 
<dd>Only available via when using the process interface. <p>A list of templates to be processed before and pre-pended to the content before the main template. During this processing the &quot;template&quot; namespace will contain the name of the main file being processed.</p> <p>This is useful for adding a global header to all templates.</p> </dd> 
<dt>PROCESS</dt> 
<dd>Only available via when using the process interface. <p>Specify a file to use as the template rather than the one passed in to the -&gt;process method.</p> </dd> 
<dt>RECURSION</dt> 
<dd>Boolean. Default false. Indicates that INCLUDED or PROCESSED files can refer to each other in a circular manner. Be careful about recursion.</dd> 
<dt>RELATIVE</dt> 
<dd>Boolean. Default false. If true, allows filenames to be specified that are relative to the currently running process.</dd> 
<dt>SEMICOLONS</dt> 
<dd>Boolean. Default false. If true, then the syntax will require that semi-colons separate multiple directives in the same tag. This is useful for keeping the syntax a little more clean as well as trouble shooting some errors.</dd> 
<dt>SHOW_UNDEFINED_INTERP (Not in TT)</dt> 
<dd>Default false (default true in Velocity). If INTERPOLATE is true, interpolated dollar variables that return undef will be removed. With SHOW_UNDEFINED_INTERP set, undef values will leave the variable there.  <pre>    [% CONFIG INTERPOLATE =&gt; 1 %]
    [% SET foo = 1 %][% SET bar %]
    ($foo)($bar) ($!foo)($!bar)
    </pre> <p>Would print:</p>  <pre>    (1)() (1)()
    </pre> <p>But the following:</p>  <pre>    [% CONFIG INTERPOLATE =&gt; 1, SHOW_UNDEFINED_INTERP =&gt; 1 %]
    [% SET foo = 1 %][% SET bar %]
    ($foo)($bar) ($!foo)($!bar)
    </pre> <p>Would print:</p>  <pre>    (1)($bar) (1)()
    </pre> <p>Note that you can use an exclamation point directly after the dollar to make the variable silent. This is similar to how Velocity works.</p> </dd> 
<dt>START_TAG</dt> 
<dd>Set a string or regular expression to use as the opening delimiter for TT. Default is &quot;[%&quot;. You should be sure that the tag does not include grouping parens or INTERPOLATE will not function properly.</dd> 
<dt>STASH</dt> 
<dd>Template::Alloy manages its own stash of variables. You can pass a Template::Stash or Template::Stash::XS object, but Template::Alloy will copy all of values out of the object into its own stash. Template::Alloy won't use any of the methods of the passed STASH object. The STASH option is only available when using the process method.</dd> 
<dt>STAT_TTL</dt> 
<dd>Defaults to $STAT_TTL which defaults to 1. Represents time-to-live seconds until a cached in memory document is compared to the file system for modifications. Setting this number higher will allow for fewer file system accesses. Setting it to a negative number will allow for the file system to be checked every hit.</dd> 
<dt>STREAM</dt> 
<dd>Defaults to false. If set to true, generated template content will be printed to the currently selected filehandle (default is STDOUT) as soon as it is ready - there will be no buffering of the output. <p>The Stream role uses the Play role's directives (non-compiled_perl).</p> <p>All directives and configuration work, except for the following exceptions:</p> </dd>
</dl> <dl> 
<dt>CLEAR directive</dt> 
<dd>Because the output is not buffered - the CLEAR directive would have no effect. The CLEAR directive will throw an error when STREAM is on.</dd> 
<dt>TRIM configuration</dt> 
<dd>Because the output is not buffered - trim operations cannot be played on the output buffers.</dd> 
<dt>WRAPPER configuration/directive</dt> 
<dd>The WRAPPER configuration and directive items effectively turn off STREAM since the WRAPPERS are generated in reverse order and because the content is inserted into the middle of the WRAPPERS. WRAPPERS will still work, they just won't stream.</dd> 
<dt>VARIOUS errors</dt> 
<dd>Because the template is streaming, items that cause errors my result in partially printed pages - since the error would occur part way through the print.</dd>
</dl> <p>All output is printed directly to the currently selected filehandle (defaults to STDOUT) via the CORE::print function. Any output parameter passed to process or process_simple will be ignored.</p>
<p>If you would like the output to go to another handle, you will need to select that handle, process the template, and re-select STDOUT.</p> <dl> 
<dt>STRICT</dt> 
<dd>Defaults to false. If set to true, any undefined variable that is encountered will cause the processing of the template to abort. This can be caught with a TRY block. This can be useful for making sure that the template only attempts to use variables that were correctly initialized similar in spirit to Perl's &quot;use strict.&quot; <p>When this occurs the strict_throw method is called.</p> <p>See the STRICT_THROW configuration for additional options.</p> <p>Similar functionality could be implemented using UNDEFINED_ANY.</p> <p>The STRICT configuration item can be passed to new or it may also be set during runtime using the CONFIG directive. Once set though it cannot be disabled for the duration of the current template and sub components. For example you could call [% CONFIG STRICT =&gt; 1 %] in header.tt and strict mode would be enabled for the header.tt and any sub templates processed by header.tt.</p> </dd> 
<dt>STRICT_THROW (not in TT)</dt> 
<dd>Default undef. Can be set to a subroutine which will be called when STRICT is set and an undefined variable is processed. It will be passed the error type, error message, and a hashref of template information containing the current component being processed, the current outer template being processed, the identity reference for the variable, and the stringified name of the identity. This override can be used for filtering allowable elements.  <pre>    my $ta = Template::Alloy-&gt;new({
        STRICT =&gt; 1,
        STRICT_THROW =&gt; sub {
            my ($ta, $err_type, $msg, $args) = @_;
            return if $args-&gt;{'component'} eq 'header.tt'
                      &amp;&amp; $args-&gt;{'template'} eq 'main.html'
                      &amp;&amp; $args-&gt;{'name'} eq 'foo.bar(1)'; # stringified identity name
            $ta-&gt;throw($err_type, $msg); # all other undefined variables die
        },
    });
    </pre> </dd> 
<dt>SYNTAX (not in TT)</dt> 
<dd>Defaults to &quot;cet&quot;. Indicates the syntax that will be used for parsing included templates or eval'ed strings. You can use the CONFIG directive to change the SYNTAX on the fly (it will not affect the syntax of the document currently being parsed). <p>The syntax may be passed in upper or lower case.</p> <p>The available choices are:</p>  <pre>    alloy - Template::Alloy style - the same as TT3
    tt3   - Template::Toolkit ver3 - same as Alloy
    tt2   - Template::Toolkit ver2 - almost the same as TT3
    tt1   - Template::Toolkit ver1 - almost the same as TT2
    ht    - HTML::Template - same as HTML::Template::Expr without EXPR
    hte   - HTML::Template::Expr
    js    - JavaScript style - requires compile_js to be set.
    jsr   - JavaScript Raw style - requires compile_js to be set.
    </pre> <p>Passing in a different syntax allows for the process method to use a non-TT syntax and for the output method to use a non-HT syntax.</p> <p>The following is a sample of HTML::Template interface usage parsing a Template::Toolkit style document.</p>  <pre>    my $obj = Template::Alloy-&gt;new(filename =&gt; 'my/template.tt'
                                     syntax   =&gt; 'cet');
    $obj-&gt;param(\%swap);
    print $obj-&gt;output;
    </pre> <p>The following is a sample of Template::Toolkit interface usage parsing a HTML::Template::Expr style document.</p>  <pre>    my $obj = Template::Alloy-&gt;new(SYNTAX =&gt; 'hte');
    $obj-&gt;process('my/template.ht', \%swap);
    </pre> <p>You can use the define_syntax method to add another custom syntax to the list of available options.</p> </dd> 
<dt>TAG_STYLE</dt> 
<dd>Allow for setting the type of tag delimiters to use for parsing the TT. See the TAGS directive for a listing of the available types.</dd> 
<dt>TRIM</dt> 
<dd>Remove leading and trailing whitespace from blocks and templates. This operation is performed after all enclosed template tags have been executed.</dd> 
<dt>UNDEFINED_ANY</dt> 
<dd>This is not a TT configuration option. This option expects to be a code ref that will be called if a variable is undefined during a call to play_expr. It is passed the variable identity array as a single argument. This is most similar to the &quot;undefined&quot; method of Template::Stash. It allows for the &quot;auto-defining&quot; of a variable for use in the template. It is suggested that UNDEFINED_GET be used instead as UNDEFINED_ANY is a little to general in defining variables. <p>You can also sub class the module and override the undefined_any method.</p> </dd> 
<dt>UNDEFINED_GET</dt> 
<dd>This is not a TT configuration option. This option expects to be a code ref that will be called if a variable is undefined during a call to GET. It is passed the variable identity array as a single argument. This is more useful than UNDEFINED_ANY in that it is only called during a GET directive rather than in embedded expressions (such as [% a || b || c %]). <p>You can also sub class the module and override the undefined_get method.</p> </dd> 
<dt>V1DOLLAR</dt> 
<dd>This allows for some compatibility with TT1 templates. The only real behavior change is that [% $foo %] becomes the same as [% foo %]. The following is a basic table of changes invoked by using V1DOLLAR.  <pre>   With V1DOLLAR        Equivalent Without V1DOLLAR (Normal default)
   &quot;[% foo %]&quot;          &quot;[% foo %]&quot;
   &quot;[% $foo %]&quot;         &quot;[% foo %]&quot;
   &quot;[% ${foo} %]&quot;       &quot;[% ${foo} %]&quot;
   &quot;[% foo.$bar %]&quot;     &quot;[% foo.bar %]&quot;
   &quot;[% ${foo.bar} %]&quot;   &quot;[% ${foo.bar} %]&quot;
   &quot;[% ${foo.$bar} %]&quot;  &quot;[% ${foo.bar} %]&quot;
   &quot;Text: $foo&quot;         &quot;Text: $foo&quot;
   &quot;Text: ${foo}&quot;       &quot;Text: ${foo}&quot;
   &quot;Text: ${$foo}&quot;      &quot;Text: ${foo}&quot;
    </pre> </dd> 
<dt>V2EQUALS</dt> 
<dd>Default 1 in the TT syntax, defaults to 0 in the HTML::Template syntax. <p>If set to 1 then &quot;==&quot; is an alias for &quot;eq&quot; and &quot;!= is an alias for &quot;ne&quot;.</p>  <pre>    [% CONFIG V2EQUALS =&gt; 1 %][% ('7' == '7.0') || 0 %]
    [% CONFIG V2EQUALS =&gt; 0 %][% ('7' == '7.0') || 0 %]
    Prints
    0
    1
    </pre> </dd> 
<dt>V2PIPE</dt> 
<dd>Restores the behavior of the pipe operator to be compatible with TT2. <p>With V2PIPE = 1</p>  <pre>    [%- BLOCK a %]b is [% b %]
    [% END %]
    [%- PROCESS a b =&gt; 237 | repeat(2) %]
    # output of block &quot;a&quot; with b set to 237 is passed to the repeat(2) filter
    b is 237
    b is 237
    </pre> <p>With V2PIPE = 0 (default)</p>  <pre>    [%- BLOCK a %]b is [% b %]
    [% END %]
    [% PROCESS a b =&gt; 237 | repeat(2) %]
    # b set to 237 repeated twice, and b passed to block &quot;a&quot;
    b is 237237
    </pre> </dd> 
<dt>VARIABLES</dt> 
<dd>A hashref of variables to initialize the template stash with. These variables are available for use in any of the executed templates. See the section on VARIABLES for the types of information that can be passed in.</dd> 
<dt>VMETHOD_FUNCTIONS</dt> 
<dd>Defaults to 1. All scalar virtual methods are available as top level functions as well. This is not true of TT2. In Template::Alloy the following are equivalent:  <pre>    [% &quot;abc&quot;.length %]
    [% length(&quot;abc&quot;) %]
    </pre> <p>You may set VMETHOD_FUNCTIONS to 0 to disable this behavior.</p> </dd> 
<dt>WRAPPER</dt> 
<dd>Only available via when using the process interface. <p>Operates similar to the WRAPPER directive. The option can be given a single filename, or an arrayref of filenames that will be used to wrap the processed content. If an arrayref is passed the filenames are processed in reverse order, so that the first filename specified will end up being on the outside (surrounding all other wrappers).</p>  <pre>   my $t = Template::Alloy-&gt;new(
       WRAPPER =&gt; ['my/wrappers/outer.html', 'my/wrappers/inner.html'],
   );
    </pre> <p>Content generated by the PRE_PROCESS and POST_PROCESS will come before and after (respectively) the content generated by the WRAPPER configuration item.</p> <p>See the WRAPPER directive for more examples of how wrappers are constructed.</p> </dd>
</dl> <h2>CONFIGURATION (HTML::Template STYLE)</h2>
<p>The following HTML::Template and HTML::Template::Expr configuration variables are supported (in HTML::Template documentation order). Note: for further discussion you can refer to the HT documentation. Many of the variables mentioned in the TT CONFIGURATION section apply here as well. Unless noted, these items only apply when using the output method.</p>
<p>Items may be passed in upper or lower case. All passed items are resolved to upper case.</p>
<p>These variables should be passed to the &quot;new&quot; constructor.</p>

<pre>    my $obj = Template::Alloy-&gt;new(
        type   =&gt; 'filename',
        source =&gt; 'my/template.ht',
        die_on_bad_params =&gt; 1,
        loop_context_vars =&gt; 1,
        global_vars       =&gt; 1
        post_chomp =&gt; &quot;=&quot;,
        pre_chomp  =&gt; &quot;-&quot;,
    );
</pre>
<dl> 
<dt>TYPE</dt> 
<dd>Can be one of filename, filehandle, arrayref, or scalarref. Indicates what type of input is in the &quot;source&quot; configuration item.</dd> 
<dt>SOURCE</dt> 
<dd>Stores where to read the input file. The type is specified in the &quot;type&quot; configuration item.</dd> 
<dt>FILENAME</dt> 
<dd>Indicates a filename to read the template from. Same as putting the filename in the &quot;source&quot; item and setting &quot;type&quot; to &quot;filename&quot;. <p>Must be set to enable caching.</p> </dd> 
<dt>FILEHANDLE</dt> 
<dd>Should contain an open filehandle to read the template from. Same as putting the filehandle in the &quot;source&quot; item and setting &quot;type&quot; to &quot;filehandle&quot;. <p>Will not be cached.</p> </dd> 
<dt>ARRAYREF</dt> 
<dd>Should contain an arrayref whose values are the lines of the template. Same as putting the arrayref in the &quot;source&quot; item and setting &quot;type&quot; to &quot;arrayref&quot;. <p>Will not be cached.</p> </dd> 
<dt>SCALARREF</dt> 
<dd>Should contain an reference to a scalar that contains the template. Same as putting the scalar ref in the &quot;source&quot; item and setting &quot;type&quot; to &quot;scalarref&quot;. <p>Will not be cached.</p> </dd> 
<dt>CACHE</dt> 
<dd>If set to one, then Alloy will use a global, in-memory document cache to store compiled templates in between calls. This is generally only useful in a mod_perl environment. The document is checked for a different modification time at each request.</dd> 
<dt>BLIND_CACHE</dt> 
<dd>Same as with cache enabled, but will not check if the document has been modified.</dd> 
<dt>FILE_CACHE</dt> 
<dd>If set to 1, will cache the compiled document on the file system. If true, file_cache_dir must be set.</dd> 
<dt>FILE_CACHE_DIR</dt> 
<dd>The directory where to store cached documents when file_cache is true. This is similar to the TT compile_dir option.</dd> 
<dt>DOUBLE_FILE_CACHE</dt> 
<dd>Uses a combination of file_cache and cache.</dd> 
<dt>PATH</dt> 
<dd>Same as INCLUDE_PATH when using the process method.</dd> 
<dt>ASSOCIATE</dt> 
<dd>May be a single CGI object or an arrayref of objects. The params from these objects will be added to the params during the output call.</dd> 
<dt>CASE_SENSITIVE</dt> 
<dd>Allow passed variables set through the param method, or the associate configuration to be used case sensitively. Default is off. It is highly suggested that this be set to 1.</dd> 
<dt>LOOP_CONTEXT_VARS</dt> 
<dd>Default false. When true, calls to the loop directive will create the following variables that give information about the current iteration of the loop:  <pre>   __first__   - True on first iteration only
   __last__    - True on last iteration only
   __inner__   - True on any iteration that isn't first or last
   __odd__     - True on odd iterations
   __counter__ - The iteration count
    </pre> <p>These variables are also available to LOOPs run under TT syntax if loop_context_vars is set and if QR_PRIVATE is set to 0.</p> </dd> 
<dt>GLOBAL_VARS.</dt> 
<dd>Default true in HTE mode. Default false in HT. Allows top level variables to be used in LOOPs. When false, only variables defined in the current LOOP iteration hashref will be available.</dd> 
<dt>DEFAULT_ESCAPE</dt> 
<dd>Controls the type of escape used on named variables in TMPL_VAR directives. Can be one of HTML, URL, or JS. The values of TMPL_VAR directives will be encoded with this type unless they specify their own type via an ESCAPE attribute. <p>You may alternately use the AUTO_FILTER directive which can be any of the item vmethod filters (you must use lower case when specifying the AUTO_FILTER directive). The AUTO_FILTER directive will also be applied to TMPL_VAR EXPR and TMPL_GET items while DEFAULT_ESCAPE only applies to TMPL_VAR NAME items.</p> </dd> 
<dt>NO_TT</dt> 
<dd>Default false in 'hte' syntax. Default true in 'ht' syntax. If true, no extended TT directives will be allowed. <p>The output method uses 'hte' syntax by default.</p> </dd>
</dl> <h2>SEMI PUBLIC METHODS</h2>
<p>The following list of methods are other interesting methods of Alloy that may be re-implemented by subclasses of Alloy.</p>
<dl> 
<dt>&quot;exception&quot;</dt> 
<dd>Creates an exception object blessed into the package listed in Template::Alloy::Exception.</dd> 
<dt>&quot;execute_tree&quot;</dt> 
<dd>Executes a parsed tree (returned from parse_tree)</dd> 
<dt>&quot;play_expr&quot;</dt> 
<dd>Play the parsed expression. Turns a variable identity array into the parsed variable. This method is also responsible for playing operators and running virtual methods and filters. The variable identity array may also contain literal values, or operator identity arrays.</dd> 
<dt>&quot;include_filename&quot;</dt> 
<dd>Takes a file path, and resolves it into the full filename using paths from INCLUDE_PATH or INCLUDE_PATHS.</dd> 
<dt>&quot;_insert&quot;</dt> 
<dd>Resolves the file passed, and then returns its contents.</dd> 
<dt>&quot;list_filters&quot;</dt> 
<dd>Dynamically loads the filters list from Template::Filters when a filter is used that does not have a native implementation in Alloy.</dd> 
<dt>&quot;load_template&quot;</dt> 
<dd>Given a filename or a string reference will return a &quot;document&quot; hashref hash that contains the parsed tree.  <pre>    my $doc = $self-&gt;load_template($file); # errors die
    </pre> <p>This method handles the in-memory caching of the document.</p> </dd> 
<dt>&quot;load_tree&quot;</dt> 
<dd>Given the &quot;document&quot; hashref, will either load the parsed AST from file (if configured to do so), or will load the content, parse the content using the Parse role, and will return the tree. File based caching of the parsed AST happens here.</dd> 
<dt>&quot;load_perl&quot;</dt> 
<dd>Only used if COMPILE_PERL is true (default is false). <p>Given the &quot;document&quot; hashref, will either load the compiled perl from file (if configured to do so), or will load the AST using &quot;load_tree&quot;, will compile a new perl code document using the Compile role, and will return the perl code. File based caching of the compiled perl happens here.</p> </dd> 
<dt>&quot;parse_tree&quot;</dt> 
<dd>Parses the passed string ref with the appropriate template syntax. <p>See Template::Alloy::Parse for more details.</p> </dd> 
<dt>&quot;parse_expr&quot;</dt> 
<dd>Parses the passed string ref for a variable or expression. <p>See Template::Alloy::Parse for more details.</p> </dd> 
<dt>&quot;parse_args&quot;</dt> 
<dd>See Template::Alloy::Parse for more details.</dd> 
<dt>&quot;set_variable&quot;</dt> 
<dd>Used to set a variable. Expects a variable identity array and the value to set. It will autovifiy as necessary.</dd> 
<dt>&quot;strict_throw&quot;</dt> 
<dd>Called during processing of template when STRICT configuration is set and an uninitialized variable is met. Arguments are the variable identity reference. Will call STRICT_THROW configuration item if set, otherwise will call throw with a useful message.</dd> 
<dt>&quot;throw&quot;</dt> 
<dd>Creates an exception object from the arguments and dies.</dd> 
<dt>&quot;undefined_any&quot;</dt> 
<dd>Called during play_expr if a value is returned that is undefined. This could be used to magically create variables on the fly. This is similar to Template::Stash::undefined. It is suggested that undefined_get be used instead. Default behavior returns undef. You may also pass a coderef via the UNDEFINED_ANY configuration variable. Also, you can try using the DEBUG =&gt; 'undef', configuration option which will throw an error on undefined variables.</dd> 
<dt>&quot;undefined_get&quot;</dt> 
<dd>Called when a variable is undefined during a GET directive. This is useful to see if a value that is about to get inserted into the text is undefined. undefined_any is a little too general for most cases. Also, you may pass a coderef via the UNDEFINED_GET configuration variable.</dd>
</dl> <h2>OTHER UTILITY METHODS</h2>
<p>The following is a brief list of other methods used by Alloy. Generally, these shouldn't be overwritten by subclasses.</p>
<dl> 
<dt>&quot;ast_string&quot;</dt> 
<dd>Returns perl code representation of a variable.</dd> 
<dt>&quot;context&quot;</dt> 
<dd>Used to create a &quot;pseudo&quot; context object that allows for portability of TT plugins, filters, and perl blocks that need a context object. Uses the Template::Alloy::Context class.</dd> 
<dt>&quot;debug_node&quot;</dt> 
<dd>Used to get debug info on a directive if DEBUG_DIRS is set.</dd> 
<dt>&quot;get_line_number_by_index&quot;</dt> 
<dd>Used to turn string index position into line number</dd> 
<dt>&quot;interpolate_node&quot;</dt> 
<dd>Used for parsing text nodes for dollar variables when interpolate is on.</dd> 
<dt>&quot;play_operator&quot;</dt> 
<dd>Provided by the Operator role. Allows for playing an operator AST. <p>See Template::Alloy::Operator for more details.</p> </dd> 
<dt>&quot;apply_precedence&quot;</dt> 
<dd>Provided by the Parse role. Allows for parsed operator array to be translated to a tree based upon operator precedence.</dd> 
<dt>&quot;_process&quot;</dt> 
<dd>Called by process and the PROCESS, INCLUDE and other directives.</dd> 
<dt>&quot;slurp&quot;</dt> 
<dd>Reads contents of passed filename - throws file exception on error.</dd> 
<dt>&quot;split_paths&quot;</dt> 
<dd>Used to split INCLUDE_PATH or other directives if an arrayref is not passed.</dd> 
<dt>&quot;tt_var_string&quot;</dt> 
<dd>Returns a template toolkit representation of a variable.</dd> 
<dt>&quot;_vars&quot;</dt> 
<dd>Return a reference to the current stash of variables. This is currently only used by the pseudo context object and may disappear at some point.</dd>
</dl> <h2>THANKS</h2>
<p>Thanks to Andy Wardley for creating Template::Toolkit.</p>
<p>Thanks to Sam Tregar for creating HTML::Template.</p>
<p>Thanks to David Lowe for creating Text::Tmpl.</p>
<p>Thanks to the Apache Velocity guys.</p>
<p>Thanks to Ben Grimm for a patch to allow passing a parsed document to the -&gt;process method.</p>
<p>Thanks to David Warring for finding a parse error in HTE syntax.</p>
<p>Thanks to Carl Franks for adding the base ENCODING support.</p> <h2>AUTHOR</h2>
<p>Paul Seamons &lt;paul@seamons.com&gt;</p> <h2>LICENSE</h2>
<p>This module may be distributed under the same terms as Perl itself.</p>
