---

title: "perlsub(1)"
name: "perlsub"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlsub/"
description: "perlsub – Perl subroutines (user-defined functions)"
---

<p>perlsub – Perl subroutines (user-defined functions)</p> <h2>SYNOPSIS</h2>
<p>To declare subroutines:</p><pre><code>    sub NAME;                       # A "forward" declaration.
    sub NAME(PROTO);                #  ditto, but with prototypes
    sub NAME : ATTRS;               #  with attributes
    sub NAME(PROTO) : ATTRS;        #  with attributes and prototypes
    sub NAME BLOCK                  # A declaration and a definition.
    sub NAME(PROTO) BLOCK           #  ditto, but with prototypes
    sub NAME : ATTRS BLOCK          #  with attributes
    sub NAME(PROTO) : ATTRS BLOCK   #  with prototypes and attributes
    use feature 'signatures';
    sub NAME(SIG) BLOCK                     # with signature
    sub NAME :ATTRS (SIG) BLOCK             # with signature, attributes
    sub NAME :prototype(PROTO) (SIG) BLOCK  # with signature, prototype</code></pre><p>To define an anonymous subroutine at runtime:</p><pre><code>    $subref = sub BLOCK;                    # no proto
    $subref = sub (PROTO) BLOCK;            # with proto
    $subref = sub : ATTRS BLOCK;            # with attributes
    $subref = sub (PROTO) : ATTRS BLOCK;    # with proto and attributes
    use feature 'signatures';
    $subref = sub (SIG) BLOCK;          # with signature
    $subref = sub : ATTRS(SIG) BLOCK;   # with signature, attributes</code></pre><p>To import subroutines:</p><pre><code>    use MODULE qw(NAME1 NAME2 NAME3);</code></pre><p>To call subroutines:</p><pre><code>    NAME(LIST);     # Regular subroutine call.
    NAME LIST;      # Parentheses optional if predeclared/imported.
    &amp;NAME(LIST);    # Circumvent prototypes.
    &amp;NAME;          # Makes current @_ visible to called subroutine.</code></pre><h2>DESCRIPTION</h2>
<p>Like many languages, Perl provides for user-defined subroutines. These may be located anywhere in the main program, loaded in from other files via the &quot;do&quot;, &quot;require&quot;, or &quot;use&quot; keywords, or generated on the fly using &quot;eval&quot; or anonymous subroutines. You can even call a function indirectly using a variable containing its name or a CODE reference.</p>
<p>The Perl model for function call and return values is simple: all functions are passed as parameters one single flat list of scalars, and all functions likewise return to their caller one single flat list of scalars. Any arrays or hashes in these call and return lists will collapse, losing their identities--but you may always use pass-by-reference instead to avoid this. Both call and return lists may contain as many or as few scalar elements as you'd like. (Often a function without an explicit return statement is called a subroutine, but there's really no difference from Perl's perspective.)</p>
<p>In a subroutine that uses signatures (see &quot;Signatures&quot; below), arguments are assigned into lexical variables introduced by the signature. In the current implementation of Perl they are also accessible in the @_ array in the same way as for non-signature subroutines, but accessing them in this manner is now discouraged inside such a signature-using subroutine.</p>
<p>In a subroutine that does not use signatures, any arguments passed in show up in the array @_. Therefore, if you called a function with two arguments, those would be stored in $_[0] and $_[1]. The array @_ is a local array, but its elements are aliases for the actual scalar parameters. In particular, if an element $_[0] is updated, the corresponding argument is updated (or an error occurs if it is not updatable). If an argument is an array or hash element which did not exist when the function was called, that element is created only when (and if) it is modified or a reference to it is taken. (Some earlier versions of Perl created the element whether or not the element was assigned to.) Assigning to the whole array @_ removes that aliasing, and does not update any arguments.</p>
<p>When not using signatures, Perl does not otherwise provide a means to create named formal parameters. In practice all you do is assign to a my() list of these. Variables that aren't declared to be private are global variables. For gory details on creating private variables, see &quot;Private Variables via <b>my()</b>&quot; and &quot;Temporary Values via <b>local()</b>&quot;. To create protected environments for a set of functions in a separate package (and probably a separate file), see &quot;Packages&quot; in perlmod.</p>
<p>A &quot;return&quot; statement may be used to exit a subroutine, optionally specifying the returned value, which will be evaluated in the appropriate context (list, scalar, or void) depending on the context of the subroutine call. If you specify no return value, the subroutine returns an empty list in list context, the undefined value in scalar context, or nothing in void context. If you return one or more aggregates (arrays and hashes), these will be flattened together into one large indistinguishable list.</p>
<p>If no &quot;return&quot; is found and if the last statement is an expression, its value is returned. If the last statement is a loop control structure like a &quot;foreach&quot; or a &quot;while&quot;, the returned value is unspecified. The empty sub returns the empty list.</p>
<p>Example:</p>

<pre>    sub max {
        my $max = shift(@_);
        foreach $foo (@_) {
            $max = $foo if $max &lt; $foo;
        }
        return $max;
    }
    $bestday = max($mon,$tue,$wed,$thu,$fri);
</pre>
<p>Example:</p>

<pre>    # get a line, combining continuation lines
    #  that start with whitespace
    sub get_line {
        $thisline = $lookahead;  # global variables!
        LINE: while (defined($lookahead = &lt;STDIN&gt;)) {
            if ($lookahead =~ /^[ \t]/) {
                $thisline .= $lookahead;
            }
            else {
                last LINE;
            }
        }
        return $thisline;
    }
    $lookahead = &lt;STDIN&gt;;       # get first line
    while (defined($line = get_line())) {
        ...
    }
</pre>
<p>Assigning to a list of private variables to name your arguments:</p>

<pre>    sub maybeset {
        my($key, $value) = @_;
        $Foo{$key} = $value unless $Foo{$key};
    }
</pre>
<p>Because the assignment copies the values, this also has the effect of turning call-by-reference into call-by-value. Otherwise a function is free to do in-place modifications of @_ and change its caller's values.</p>

<pre>    upcase_in($v1, $v2);  # this changes $v1 and $v2
    sub upcase_in {
        for (@_) { tr/a-z/A-Z/ }
    }
</pre>
<p>You aren't allowed to modify constants in this way, of course. If an argument were actually literal and you tried to change it, you'd take a (presumably fatal) exception. For example, this won't work:</p>

<pre>    upcase_in(&quot;frederick&quot;);
</pre>
<p>It would be much safer if the upcase_in() function were written to return a copy of its parameters instead of changing them in place:</p>

<pre>    ($v3, $v4) = upcase($v1, $v2);  # this doesn't change $v1 and $v2
    sub upcase {
        return unless defined wantarray;  # void context, do nothing
        my @parms = @_;
        for (@parms) { tr/a-z/A-Z/ }
        return wantarray ? @parms : $parms[0];
    }
</pre>
<p>Notice how this (unprototyped) function doesn't care whether it was passed real scalars or arrays. Perl sees all arguments as one big, long, flat parameter list in @_. This is one area where Perl's simple argument-passing style shines. The upcase() function would work perfectly well without changing the upcase() definition even if we fed it things like this:</p>

<pre>    @newlist   = upcase(@list1, @list2);
    @newlist   = upcase( split /:/, $var );
</pre>
<p>Do not, however, be tempted to do this:</p>

<pre>    (@x, @y)   = upcase(@list1, @list2);
</pre>
<p>Like the flattened incoming parameter list, the return list is also flattened on return. So all you have managed to do here is stored everything in @x and made @y empty. See &quot;Pass by Reference&quot; for alternatives.</p>
<p>A subroutine may be called using an explicit &quot;&amp;&quot; prefix. The &quot;&amp;&quot; is optional in modern Perl, as are parentheses if the subroutine has been predeclared. The &quot;&amp;&quot; is <i>not</i> optional when just naming the subroutine, such as when it's used as an argument to <b>defined()</b> or <b>undef()</b>. Nor is it optional when you want to do an indirect subroutine call with a subroutine name or reference using the &amp;$subref() or &quot;&amp;{$subref}()&quot; constructs, although the $subref-&gt;() notation solves that problem. See perlref for more about all that.</p>
<p>Subroutines may be called recursively. If a subroutine is called using the &quot;&amp;&quot; form, the argument list is optional, and if omitted, no @_ array is set up for the subroutine: the @_ array at the time of the call is visible to subroutine instead. This is an efficiency mechanism that new users may wish to avoid.</p>

<pre>    &amp;foo(1,2,3);        # pass three arguments
    foo(1,2,3);         # the same
    foo();              # pass an empty argument list
    &amp;foo();             # the same
    &amp;foo;               # foo() gets current args, like foo(@_)!
    use strict 'subs';
    foo;                # like foo() iff sub foo predeclared, else
                        # a compile-time error
    no strict 'subs';
    foo;                # like foo() iff sub foo predeclared, else
                        # a literal string &quot;foo&quot;
</pre>
<p>Not only does the &quot;&amp;&quot; form make the argument list optional, it also disables any prototype checking on arguments you do provide. This is partly for historical reasons, and partly for having a convenient way to cheat if you know what you're doing. See &quot;Prototypes&quot; below.</p>
<p>Since Perl 5.16.0, the &quot;__SUB__&quot; token is available under use feature 'current_sub' and &quot;use v5.16&quot;. It will evaluate to a reference to the currently-running sub, which allows for recursive calls without knowing your subroutine's name.</p>

<pre>    use v5.16;
    my $factorial = sub {
        my ($x) = @_;
        return 1 if $x == 1;
        return($x * __SUB__-&gt;( $x - 1 ) );
    };
</pre>
<p>The behavior of &quot;__SUB__&quot; within a regex code block (such as &quot;/(?{...})/&quot;) is subject to change.</p>
<p>Subroutines whose names are in all upper case are reserved to the Perl core, as are modules whose names are in all lower case. A subroutine in all capitals is a loosely-held convention meaning it will be called indirectly by the run-time system itself, usually due to a triggered event. Subroutines whose name start with a left parenthesis are also reserved the same way. The following is a list of some subroutines that currently do special, pre-defined things.</p>
<dl> 
<dt>documented later in this document</dt> 
<dd>&quot;AUTOLOAD&quot;</dd> 
<dt>documented in perlmod</dt> 
<dd>&quot;CLONE&quot;, &quot;CLONE_SKIP&quot;</dd> 
<dt>documented in perlobj</dt> 
<dd>&quot;DESTROY&quot;, &quot;DOES&quot;</dd> 
<dt>documented in perltie</dt> 
<dd>&quot;BINMODE&quot;, &quot;CLEAR&quot;, &quot;CLOSE&quot;, &quot;DELETE&quot;, &quot;DESTROY&quot;, &quot;EOF&quot;, &quot;EXISTS&quot;, &quot;EXTEND&quot;, &quot;FETCH&quot;, &quot;FETCHSIZE&quot;, &quot;FILENO&quot;, &quot;FIRSTKEY&quot;, &quot;GETC&quot;, &quot;NEXTKEY&quot;, &quot;OPEN&quot;, &quot;POP&quot;, &quot;PRINT&quot;, &quot;PRINTF&quot;, &quot;PUSH&quot;, &quot;READ&quot;, &quot;READLINE&quot;, &quot;SCALAR&quot;, &quot;SEEK&quot;, &quot;SHIFT&quot;, &quot;SPLICE&quot;, &quot;STORE&quot;, &quot;STORESIZE&quot;, &quot;TELL&quot;, &quot;TIEARRAY&quot;, &quot;TIEHANDLE&quot;, &quot;TIEHASH&quot;, &quot;TIESCALAR&quot;, &quot;UNSHIFT&quot;, &quot;UNTIE&quot;, &quot;WRITE&quot;</dd> 
<dt>documented in PerlIO::via</dt> 
<dd>&quot;BINMODE&quot;, &quot;CLEARERR&quot;, &quot;CLOSE&quot;, &quot;EOF&quot;, &quot;ERROR&quot;, &quot;FDOPEN&quot;, &quot;FILENO&quot;, &quot;FILL&quot;, &quot;FLUSH&quot;, &quot;OPEN&quot;, &quot;POPPED&quot;, &quot;PUSHED&quot;, &quot;READ&quot;, &quot;SEEK&quot;, &quot;SETLINEBUF&quot;, &quot;SYSOPEN&quot;, &quot;TELL&quot;, &quot;UNREAD&quot;, &quot;UTF8&quot;, &quot;WRITE&quot;</dd> 
<dt>documented in perlfunc</dt> 
<dd>&quot;import&quot;, &quot;unimport&quot;, &quot;INC&quot;</dd> 
<dt>documented in UNIVERSAL</dt> 
<dd>&quot;VERSION&quot;</dd> 
<dt>documented in perldebguts</dt> 
<dd>&quot;DB::DB&quot;, &quot;DB::sub&quot;, &quot;DB::lsub&quot;, &quot;DB::goto&quot;, &quot;DB::postponed&quot;</dd> 
<dt>undocumented, used internally by the overload feature</dt> 
<dd>any starting with &quot;(&quot;</dd>
</dl>
<p>The &quot;BEGIN&quot;, &quot;UNITCHECK&quot;, &quot;CHECK&quot;, &quot;INIT&quot; and &quot;END&quot; subroutines are not so much subroutines as named special code blocks, of which you can have more than one in a package, and which you can <b>not</b> call explicitly. See &quot;BEGIN, UNITCHECK, CHECK, INIT and END&quot; in perlmod</p> <h3>Signatures</h3>
<p>Perl has a facility to allow a subroutine's formal parameters to be declared by special syntax, separate from the procedural code of the subroutine body. The formal parameter list is known as a <i>signature</i>.</p>
<p>This facility must be enabled before it can be used. It is enabled automatically by a &quot;use v5.36&quot; (or higher) declaration, or more directly by &quot;use feature 'signatures'&quot;, in the current scope.</p>
<p>The signature is part of a subroutine's body. Normally the body of a subroutine is simply a braced block of code, but when using a signature, the signature is a parenthesised list that goes immediately before the block, after any name or attributes.</p>
<p>For example,</p>

<pre>    sub foo :lvalue ($x, $y = 1, @z) { .... }
</pre>
<p>The signature declares lexical variables that are in scope for the block. When the subroutine is called, the signature takes control first. It populates the signature variables from the list of arguments that were passed. If the argument list doesn't meet the requirements of the signature, then it will throw an exception. When the signature processing is complete, control passes to the block.</p>
<p>Positional parameters are handled by simply naming scalar variables in the signature. For example,</p>

<pre>    sub foo ($left, $right) {
        return $left + $right;
    }
</pre>
<p>takes two positional parameters, which must be filled at runtime by two arguments. By default the parameters are mandatory, and it is not permitted to pass more arguments than expected. So the above is equivalent to</p>

<pre>    sub foo {
        die &quot;Too many arguments for subroutine&quot; unless @_ &lt;= 2;
        die &quot;Too few arguments for subroutine&quot; unless @_ &gt;= 2;
        my $left = $_[0];
        my $right = $_[1];
        return $left + $right;
    }
</pre>
<p>An argument can be ignored by omitting the main part of the name from a parameter declaration, leaving just a bare &quot;$&quot; sigil. For example,</p>

<pre>    sub foo ($first, $, $third) {
        return &quot;first=$first, third=$third&quot;;
    }
</pre>
<p>Although the ignored argument doesn't go into a variable, it is still mandatory for the caller to pass it.</p>
<p>A positional parameter is made optional by giving a default value, separated from the parameter name by &quot;=&quot;:</p>

<pre>    sub foo ($left, $right = 0) {
        return $left + $right;
    }
</pre>
<p>The above subroutine may be called with either one or two arguments. The default value expression is evaluated when the subroutine is called, so it may provide different default values for different calls. It is only evaluated if the argument was actually omitted from the call. For example,</p>

<pre>    my $auto_id = 0;
    sub foo ($thing, $id = $auto_id++) {
        print &quot;$thing has ID $id&quot;;
    }
</pre>
<p>automatically assigns distinct sequential IDs to things for which no ID was supplied by the caller. A default value expression may also refer to parameters earlier in the signature, making the default for one parameter vary according to the earlier parameters. For example,</p>

<pre>    sub foo ($first_name, $surname, $nickname = $first_name) {
        print &quot;$first_name $surname is known as \&quot;$nickname\&quot;&quot;;
    }
</pre>
<p>Since Perl 5.38, a default value expression can also be written using the &quot;//=&quot; operator, where it will be evaluated and used if the caller omitted a value or the value provided was &quot;undef&quot;.</p>

<pre>    sub foo ($name //= &quot;world&quot;) {
        print &quot;Hello, $name&quot;;
    }
    foo(undef);  # will print &quot;Hello, world&quot;
</pre>
<p>Similarly since Perl 5.38, the &quot;||=&quot; operator can be used to provide a default expression to be used whenever the caller provided a false value (and remember that a missing or &quot;undef&quot; value are also false).</p>

<pre>    sub foo ($x ||= 10) {
        return 5 + $x;
    }
</pre>
<p>An optional parameter can be nameless just like a mandatory parameter. For example,</p>

<pre>    sub foo ($thing, $ = 1) {
        print $thing;
    }
</pre>
<p>The parameter's default value will still be evaluated if the corresponding argument isn't supplied, even though the value won't be stored anywhere. This is in case evaluating it has important side effects. However, it will be evaluated in void context, so if it doesn't have side effects and is not trivial it will generate a warning if the &quot;void&quot; warning category is enabled. If a nameless optional parameter's default value is not important, it may be omitted just as the parameter's name was:</p>

<pre>    sub foo ($thing, $=) {
        print $thing;
    }
</pre>
<p>Optional positional parameters must come after all mandatory positional parameters. (If there are no mandatory positional parameters then the optional positional parameters can be the first thing in the signature.) If there are multiple optional positional parameters and not enough arguments are supplied to fill them all, they will be filled from left to right.</p>
<p>After positional parameters, additional arguments may be captured in a slurpy parameter. The simplest form of this is just an array variable:</p>

<pre>    sub foo ($filter, @inputs) {
        print $filter-&gt;($_) foreach @inputs;
    }
</pre>
<p>With a slurpy parameter in the signature, there is no upper limit on how many arguments may be passed. A slurpy array parameter may be nameless just like a positional parameter, in which case its only effect is to turn off the argument limit that would otherwise apply:</p>

<pre>    sub foo ($thing, @) {
        print $thing;
    }
</pre>
<p>A slurpy parameter may instead be a hash, in which case the arguments available to it are interpreted as alternating keys and values. There must be as many keys as values: if there is an odd argument then an exception will be thrown. Keys will be stringified, and if there are duplicates then the later instance takes precedence over the earlier, as with standard hash construction.</p>

<pre>    sub foo ($filter, %inputs) {
        print $filter-&gt;($_, $inputs{$_}) foreach sort keys %inputs;
    }
</pre>
<p>A slurpy hash parameter may be nameless just like other kinds of parameter. It still insists that the number of arguments available to it be even, even though they're not being put into a variable.</p>

<pre>    sub foo ($thing, %) {
        print $thing;
    }
</pre>
<p>A slurpy parameter, either array or hash, must be the last thing in the signature. It may follow mandatory and optional positional parameters; it may also be the only thing in the signature. Slurpy parameters cannot have default values: if no arguments are supplied for them then you get an empty array or empty hash.</p>
<p>A signature may be entirely empty, in which case all it does is check that the caller passed no arguments:</p>

<pre>    sub foo () {
        return 123;
    }
</pre>
<p>Prior to Perl 5.36 these were considered experimental, and emitted a warning in the &quot;experimental::signatures&quot; category. From Perl 5.36 onwards this no longer happens, though the warning category still exists for back-compatibility with code that attempts to disable it with a statement such as:</p>

<pre>    no warnings 'experimental::signatures';
</pre>
<p>In the current Perl implementation, when using a signature the arguments are still also available in the special array variable @_. However, accessing them via this array is now discouraged, and should not be relied upon in newly-written code as this ability may change in a future version. Code that attempts to access the @_ array will produce warnings in the &quot;experimental::args_array_with_signatures&quot; category when compiled:</p>

<pre>    sub f ($x) {
        # This line emits the warning seen below
        print &quot;Arguments are @_&quot;;
    }
</pre>

<pre>    Use of @_ in join or string with signatured subroutine is
    experimental at ...
</pre>
<p>There is a difference between the two ways of accessing the arguments: @_ <i>aliases</i> the arguments, but the signature variables get <i>copies</i> of the arguments. So writing to a signature variable only changes that variable, and has no effect on the caller's variables, but writing to an element of @_ modifies whatever the caller used to supply that argument.</p>
<p>There is a potential syntactic ambiguity between signatures and prototypes (see &quot;Prototypes&quot;), because both start with an opening parenthesis and both can appear in some of the same places, such as just after the name in a subroutine declaration. For historical reasons, when signatures are not enabled, any opening parenthesis in such a context will trigger very forgiving prototype parsing. Most signatures will be interpreted as prototypes in those circumstances, but won't be valid prototypes. (A valid prototype cannot contain any alphabetic character.) This will lead to somewhat confusing error messages.</p>
<p>To avoid ambiguity, when signatures are enabled the special syntax for prototypes is disabled. There is no attempt to guess whether a parenthesised group was intended to be a prototype or a signature. To give a subroutine a prototype under these circumstances, use a prototype attribute. For example,</p>

<pre>    sub foo :prototype($) { $_[0] }
</pre>
<p>It is entirely possible for a subroutine to have both a prototype and a signature. They do different jobs: the prototype affects compilation of calls to the subroutine, and the signature puts argument values into lexical variables at runtime. You can therefore write</p>

<pre>    sub foo :prototype($$) ($left, $right) {
        return $left + $right;
    }
</pre>
<p>The prototype attribute, and any other attributes, must come before the signature. The signature always immediately precedes the block of the subroutine's body.</p> <h3>Private Variables via <b>my()</b></h3>
<p>Synopsis:</p>

<pre>    my $foo;            # declare $foo lexically local
    my (@wid, %get);    # declare list of variables local
    my $foo = &quot;flurp&quot;;  # declare $foo lexical, and init it
    my @oof = @bar;     # declare @oof lexical, and init it
    my $x : Foo = $y;   # similar, with an attribute applied
</pre>
<p><b>WARNING</b>: The use of attribute lists on &quot;my&quot; declarations is still evolving. The current semantics and interface are subject to change. See attributes and Attribute::Handlers.</p>
<p>The &quot;my&quot; operator declares the listed variables to be lexically confined to the enclosing block, conditional (&quot;if&quot;/&quot;unless&quot;/&quot;elsif&quot;/&quot;else&quot;), loop (&quot;for&quot;/&quot;foreach&quot;/&quot;while&quot;/&quot;until&quot;/&quot;continue&quot;), subroutine, &quot;eval&quot;, or &quot;do&quot;/&quot;require&quot;/&quot;use&quot;'d file. If more than one value is listed, the list must be placed in parentheses. All listed elements must be legal lvalues. Only alphanumeric identifiers may be lexically scoped--magical built-ins like $/ must currently be &quot;local&quot;ized with &quot;local&quot; instead to limit their scope dynamically.</p>
<p>Unlike global or package variables localized by the &quot;local&quot; operator, lexical variables declared with &quot;my&quot; are totally hidden from the outside world, including any called subroutines. This is true if it's the same subroutine called from itself or elsewhere--every call gets its own copy.</p>
<p>This doesn't mean that a &quot;my&quot; variable declared in a statically enclosing lexical scope would be invisible. Only dynamic scopes are cut off. For example, the bumpx() function below has access to the lexical $x variable because both the &quot;my&quot; and the &quot;sub&quot; occurred at the same scope, presumably file scope.</p>

<pre>    my $x = 10;
    sub bumpx { $x++ }
</pre>
<p>An eval(), however, can see lexical variables of the scope it is being evaluated in, so long as the names aren't hidden by declarations within the eval() itself. See perlref.</p>
<p>The parameter list to <b>my()</b> may be assigned to if desired, which allows you to initialize your variables. (If no initializer is given for a particular variable, it is created with the undefined value.) Commonly this is used to name input parameters to a subroutine. Examples:</p>

<pre>    $arg = &quot;fred&quot;;          # &quot;global&quot; variable
    $n = cube_root(27);
    print &quot;$arg thinks the root is $n\n&quot;;
    # outputs: fred thinks the root is 3
    sub cube_root {
        my $arg = shift;  # name doesn't matter
        $arg **= 1/3;
        return $arg;
    }
</pre>
<p>The &quot;my&quot; is simply a modifier on something you might assign to. So when you do assign to variables in its argument list, &quot;my&quot; doesn't change whether those variables are viewed as a scalar or an array. So</p>

<pre>    my ($foo) = &lt;STDIN&gt;;                # WRONG?
    my @FOO = &lt;STDIN&gt;;
</pre>
<p>both supply a list context to the right-hand side, while</p>

<pre>    my $foo = &lt;STDIN&gt;;
</pre>
<p>supplies a scalar context. But the following declares only one variable:</p>

<pre>    my $foo, $bar = 1;                  # WRONG
</pre>
<p>That has the same effect as</p>

<pre>    my $foo;
    $bar = 1;
</pre>
<p>The declared variable is not introduced (is not visible) until after the current statement. Thus,</p>

<pre>    my $x = $x;
</pre>
<p>can be used to initialize a new $x with the value of the old $x, and the expression</p>

<pre>    my $x = 123 and $x == 123
</pre>
<p>is false unless the old $x happened to have the value 123.</p>
<p>Lexical scopes of control structures are not bounded precisely by the braces that delimit their controlled blocks; control expressions are part of that scope, too. Thus in the loop</p>

<pre>    while (my $line = &lt;&gt;) {
        $line = lc $line;
    } continue {
        print $line;
    }
</pre>
<p>the scope of $line extends from its declaration throughout the rest of the loop construct (including the &quot;continue&quot; clause), but not beyond it. Similarly, in the conditional</p>

<pre>    if ((my $answer = &lt;STDIN&gt;) =~ /^yes$/i) {
        user_agrees();
    } elsif ($answer =~ /^no$/i) {
        user_disagrees();
    } else {
        chomp $answer;
        die &quot;'$answer' is neither 'yes' nor 'no'&quot;;
    }
</pre>
<p>the scope of $answer extends from its declaration through the rest of that conditional, including any &quot;elsif&quot; and &quot;else&quot; clauses, but not beyond it. See &quot;Simple Statements&quot; in perlsyn for information on the scope of variables in statements with modifiers.</p>
<p>The &quot;foreach&quot; loop defaults to scoping its index variable dynamically in the manner of &quot;local&quot;. However, if the index variable is prefixed with the keyword &quot;my&quot;, or if there is already a lexical by that name in scope, then a new lexical is created instead. Thus in the loop</p>

<pre>    for my $i (1, 2, 3) {
        some_function();
    }
</pre>
<p>the scope of $i extends to the end of the loop, but not beyond it, rendering the value of $i inaccessible within some_function().</p>
<p>Some users may wish to encourage the use of lexically scoped variables. As an aid to catching implicit uses to package variables, which are always global, if you say</p>

<pre>    use strict 'vars';
</pre>
<p>then any variable mentioned from there to the end of the enclosing block must either refer to a lexical variable, be predeclared via &quot;our&quot; or &quot;use vars&quot;, or else must be fully qualified with the package name. A compilation error results otherwise. An inner block may countermand this with &quot;no strict 'vars'&quot;.</p>
<p>A &quot;my&quot; has both a compile-time and a run-time effect. At compile time, the compiler takes notice of it. The principal usefulness of this is to quiet &quot;use strict 'vars'&quot;, but it is also essential for generation of closures as detailed in perlref. Actual initialization is delayed until run time, though, so it gets executed at the appropriate time, such as each time through a loop, for example.</p>
<p>Variables declared with &quot;my&quot; are not part of any package and are therefore never fully qualified with the package name. In particular, you're not allowed to try to make a package variable (or other global) lexical:</p>

<pre>    my $pack::var;      # ERROR!  Illegal syntax
</pre>
<p>In fact, a package or global variable is still accessible using the fully qualified &quot;::&quot; notation even while a lexical of the same name is also visible:</p>

<pre>    package main;
    our $x = 10;
    my  $x = 20;
    print &quot;$x and $::x\n&quot;;
</pre>
<p>That will print out 20 and 10.</p>
<p>You may declare &quot;my&quot; variables at the outermost scope of a file to hide any such identifiers from the world outside that file. This is similar in spirit to C's static variables when they are used at the file level. To do this with a subroutine requires the use of a closure (an anonymous function that accesses enclosing lexicals). If you want to create a private subroutine that cannot be called from outside that block, it can declare a lexical variable containing an anonymous sub reference:</p>

<pre>    my $secret_version = '1.001-beta';
    my $secret_sub = sub { print $secret_version };
    $secret_sub-&gt;();
</pre>
<p>As long as the reference is never returned by any function within the module, no outside module can see the subroutine, because its name is not in any package's symbol table. Remember that it's not <i>REALLY</i> called $some_pack::secret_version or anything; it's just $secret_version, unqualified and unqualifiable.</p>
<p>This does not work with object methods, however; all object methods have to be in the symbol table of some package to be found. See &quot;Function Templates&quot; in perlref for something of a work-around to this.</p> <h3>Persistent Private Variables</h3>
<p>There are two ways to build persistent private variables in Perl 5.10. First, you can simply use the &quot;state&quot; feature. Or, you can use closures, if you want to stay compatible with releases older than 5.10.</p>
<p><i>Persistent variables via </i><b><i>state()</i></b></p>
<p>Beginning with Perl 5.10.0, you can declare variables with the &quot;state&quot; keyword in place of &quot;my&quot;. For that to work, though, you must have enabled that feature beforehand, either by using the &quot;feature&quot; pragma, or by using &quot;-E&quot; on one-liners (see feature). Beginning with Perl 5.16, the &quot;CORE::state&quot; form does not require the &quot;feature&quot; pragma.</p>
<p>The &quot;state&quot; keyword creates a lexical variable (following the same scoping rules as &quot;my&quot;) that persists from one subroutine call to the next. If a state variable resides inside an anonymous subroutine, then each copy of the subroutine has its own copy of the state variable. However, the value of the state variable will still persist between calls to the same copy of the anonymous subroutine. (Don't forget that &quot;sub { ... }&quot; creates a new subroutine each time it is executed.)</p>
<p>For example, the following code maintains a private counter, incremented each time the <b>gimme_another()</b> function is called:</p>

<pre>    use feature 'state';
    sub gimme_another { state $x; return ++$x }
</pre>
<p>And this example uses anonymous subroutines to create separate counters:</p>

<pre>    use feature 'state';
    sub create_counter {
        return sub { state $x; return ++$x }
    }
</pre>
<p>Also, since $x is lexical, it can't be reached or modified by any Perl code outside.</p>
<p>When combined with variable declaration, simple assignment to &quot;state&quot; variables (as in &quot;state $x = 42&quot;) is executed only the first time. When such statements are evaluated subsequent times, the assignment is ignored. The behavior of assignment to &quot;state&quot; declarations where the left hand side of the assignment involves any parentheses is currently undefined.</p>
<p><i>Persistent variables with closures</i></p>
<p>Just because a lexical variable is lexically (also called statically) scoped to its enclosing block, &quot;eval&quot;, or &quot;do&quot; FILE, this doesn't mean that within a function it works like a C static. It normally works more like a C auto, but with implicit garbage collection.</p>
<p>Unlike local variables in C or C++, Perl's lexical variables don't necessarily get recycled just because their scope has exited. If something more permanent is still aware of the lexical, it will stick around. So long as something else references a lexical, that lexical won't be freed--which is as it should be. You wouldn't want memory being free until you were done using it, or kept around once you were done. Automatic garbage collection takes care of this for you.</p>
<p>This means that you can pass back or save away references to lexical variables, whereas to return a pointer to a C auto is a grave error. It also gives us a way to simulate C's function statics. Here's a mechanism for giving a function private variables with both lexical scoping and a static lifetime. If you do want to create something like C's static variables, just enclose the whole function in an extra block, and put the static variable outside the function but in the block.</p>

<pre>    {
        my $secret_val = 0;
        sub gimme_another {
            return ++$secret_val;
        }
    }
    # $secret_val now becomes unreachable by the outside
    # world, but retains its value between calls to gimme_another
</pre>
<p>If this function is being sourced in from a separate file via &quot;require&quot; or &quot;use&quot;, then this is probably just fine. If it's all in the main program, you'll need to arrange for the &quot;my&quot; to be executed early, either by putting the whole block above your main program, or more likely, placing merely a &quot;BEGIN&quot; code block around it to make sure it gets executed before your program starts to run:</p>

<pre>    BEGIN {
        my $secret_val = 0;
        sub gimme_another {
            return ++$secret_val;
        }
    }
</pre>
<p>See &quot;BEGIN, UNITCHECK, CHECK, INIT and END&quot; in perlmod about the special triggered code blocks, &quot;BEGIN&quot;, &quot;UNITCHECK&quot;, &quot;CHECK&quot;, &quot;INIT&quot; and &quot;END&quot;.</p>
<p>If declared at the outermost scope (the file scope), then lexicals work somewhat like C's file statics. They are available to all functions in that same file declared below them, but are inaccessible from outside that file. This strategy is sometimes used in modules to create private variables that the whole module can see.</p> <h3>Temporary Values via <b>local()</b></h3>
<p><b>WARNING</b>: In general, you should be using &quot;my&quot; instead of &quot;local&quot;, because it's faster and safer. Exceptions to this include the global punctuation variables, global filehandles and formats, and direct manipulation of the Perl symbol table itself. &quot;local&quot; is mostly used when the current value of a variable must be visible to called subroutines.</p>
<p>Synopsis:</p>

<pre>    # localization of values
    local $foo;                # make $foo dynamically local
    local (@wid, %get);        # make list of variables local
    local $foo = &quot;flurp&quot;;      # make $foo dynamic, and init it
    local @oof = @bar;         # make @oof dynamic, and init it
    local $hash{key} = &quot;val&quot;;  # sets a local value for this hash entry
    delete local $hash{key};   # delete this entry for the current block
    local ($cond ? $v1 : $v2); # several types of lvalues support
                               # localization
    # localization of symbols
    local *FH;                 # localize $FH, @FH, %FH, &amp;FH  ...
    local *merlyn = *randal;   # now $merlyn is really $randal, plus
                               #     @merlyn is really @randal, etc
    local *merlyn = 'randal';  # SAME THING: promote 'randal' to *randal
    local *merlyn = \$randal;  # just alias $merlyn, not @merlyn etc
</pre>
<p>A &quot;local&quot; modifies its listed variables to be &quot;local&quot; to the enclosing block, &quot;eval&quot;, or &quot;do FILE&quot;--and to <i>any subroutine</i> <i>called from within that block</i>. A &quot;local&quot; just gives temporary values to global (meaning package) variables. It does <i>not</i> create a local variable. This is known as dynamic scoping. Lexical scoping is done with &quot;my&quot;, which works more like C's auto declarations.</p>
<p>Some types of lvalues can be localized as well: hash and array elements and slices, conditionals (provided that their result is always localizable), and symbolic references. As for simple variables, this creates new, dynamically scoped values.</p>
<p>If more than one variable or expression is given to &quot;local&quot;, they must be placed in parentheses. This operator works by saving the current values of those variables in its argument list on a hidden stack and restoring them upon exiting the block, subroutine, or eval. This means that called subroutines can also reference the local variable, but not the global one. The argument list may be assigned to if desired, which allows you to initialize your local variables. (If no initializer is given for a particular variable, it is created with an undefined value.)</p>
<p>Because &quot;local&quot; is a run-time operator, it gets executed each time through a loop. Consequently, it's more efficient to localize your variables outside the loop.</p>
<p><i>Grammatical note on </i><b><i>local()</i></b></p>
<p>A &quot;local&quot; is simply a modifier on an lvalue expression. When you assign to a &quot;local&quot;ized variable, the &quot;local&quot; doesn't change whether its list is viewed as a scalar or an array. So</p>

<pre>    local($foo) = &lt;STDIN&gt;;
    local @FOO = &lt;STDIN&gt;;
</pre>
<p>both supply a list context to the right-hand side, while</p>

<pre>    local $foo = &lt;STDIN&gt;;
</pre>
<p>supplies a scalar context.</p>
<p><i>Localization of special variables</i></p>
<p>If you localize a special variable, you'll be giving a new value to it, but its magic won't go away. That means that all side-effects related to this magic still work with the localized value.</p>
<p>This feature allows code like this to work :</p>

<pre>    # Read the whole contents of FILE in $slurp
    { local $/ = undef; $slurp = &lt;FILE&gt;; }
</pre>
<p>Note, however, that this restricts localization of some values ; for example, the following statement dies, as of Perl 5.10.0, with an error <i>Modification of a read-only value attempted</i>, because the $1 variable is magical and read-only :</p>

<pre>    local $1 = 2;
</pre>
<p>One exception is the default scalar variable: starting with Perl 5.14 local($_) will always strip all magic from $_, to make it possible to safely reuse $_ in a subroutine.</p>
<p><b>WARNING</b>: Localization of tied arrays and hashes does not currently work as described. This will be fixed in a future release of Perl; in the meantime, avoid code that relies on any particular behavior of localising tied arrays or hashes (localising individual elements is still okay). See &quot;Localising Tied Arrays and Hashes Is Broken&quot; in perl58delta for more details.</p>
<p><i>Localization of globs</i></p>
<p>The construct</p>

<pre>    local *name;
</pre>
<p>creates a whole new symbol table entry for the glob &quot;name&quot; in the current package. That means that all variables in its glob slot ($name, @name, %name, &amp;name, and the &quot;name&quot; filehandle) are dynamically reset.</p>
<p>This implies, among other things, that any magic eventually carried by those variables is locally lost. In other words, saying &quot;local */&quot; will not have any effect on the internal value of the input record separator.</p>
<p><i>Localization of elements of composite types</i></p>
<p>It's also worth taking a moment to explain what happens when you &quot;local&quot;ize a member of a composite type (i.e. an array or hash element). In this case, the element is &quot;local&quot;ized <i>by name</i>. This means that when the scope of the local() ends, the saved value will be restored to the hash element whose key was named in the local(), or the array element whose index was named in the local(). If that element was deleted while the local() was in effect (e.g. by a delete() from a hash or a shift() of an array), it will spring back into existence, possibly extending an array and filling in the skipped elements with &quot;undef&quot;. For instance, if you say</p>

<pre>    %hash = ( 'This' =&gt; 'is', 'a' =&gt; 'test' );
    @ary  = ( 0..5 );
    {
        local($ary[5]) = 6;
        local($hash{'a'}) = 'drill';
        while (my $e = pop(@ary)) {
            print &quot;$e . . .\n&quot;;
            last unless $e &gt; 3;
        }
        if (@ary) {
            $hash{'only a'} = 'test';
            delete $hash{'a'};
        }
    }
    print join(' ', map { &quot;$_ $hash{$_}&quot; } sort keys %hash),&quot;.\n&quot;;
    print &quot;The array has &quot;,scalar(@ary),&quot; elements: &quot;,
        join(', ', map { defined $_ ? $_ : 'undef' } @ary),&quot;\n&quot;;
</pre>
<p>Perl will print</p>

<pre>    6 . . .
    4 . . .
    3 . . .
    This is a test only a test.
    The array has 6 elements: 0, 1, 2, undef, undef, 5
</pre>
<p>The behavior of <b>local()</b> on non-existent members of composite types is subject to change in future. The behavior of <b>local()</b> on array elements specified using negative indexes is particularly surprising, and is very likely to change.</p>
<p><i>Localized deletion of elements of composite types</i></p>
<p>You can use the &quot;delete local $array[$idx]&quot; and &quot;delete local $hash{key}&quot; constructs to delete a composite type entry for the current block and restore it when it ends. They return the array/hash value before the localization, which means that they are respectively equivalent to</p>

<pre>    do {
        my $val = $array[$idx];
        local  $array[$idx];
        delete $array[$idx];
        $val
    }
</pre>
<p>and</p>

<pre>    do {
        my $val = $hash{key};
        local  $hash{key};
        delete $hash{key};
        $val
    }
</pre>
<p>except that for those the &quot;local&quot; is scoped to the &quot;do&quot; block. Slices are also accepted.</p>

<pre>    my %hash = (
        a =&gt; [ 7, 8, 9 ],
        b =&gt; 1,
    )
    {
        my $x = delete local $hash{a};
        # $x is [ 7, 8, 9 ]
        # %hash is (b =&gt; 1)
        {
            my @nums = delete local @$x[0, 2]
            # @nums is (7, 9)
            # $x is [ undef, 8 ]
            $x[0] = 999; # will be erased when the scope ends
        }
        # $x is back to [ 7, 8, 9 ]
    }
    # %hash is back to its original state
</pre>
<p>This construct is supported since Perl v5.12.</p> <h3>Lvalue subroutines</h3>
<p>It is possible to return a modifiable value from a subroutine. To do this, you have to declare the subroutine to return an lvalue.</p>

<pre>    my $val;
    sub canmod : lvalue {
        $val;  # or:  return $val;
    }
    sub nomod {
        $val;
    }
    canmod() = 5;   # assigns to $val
    nomod()  = 5;   # ERROR
</pre>
<p>The scalar/list context for the subroutine and for the right-hand side of assignment is determined as if the subroutine call is replaced by a scalar. For example, consider:</p>

<pre>    data(2,3) = get_data(3,4);
</pre>
<p>Both subroutines here are called in a scalar context, while in:</p>

<pre>    (data(2,3)) = get_data(3,4);
</pre>
<p>and in:</p>

<pre>    (data(2),data(3)) = get_data(3,4);
</pre>
<p>all the subroutines are called in a list context.</p>
<p>Lvalue subroutines are convenient, but you have to keep in mind that, when used with objects, they may violate encapsulation. A normal mutator can check the supplied argument before setting the attribute it is protecting, an lvalue subroutine cannot. If you require any special processing when storing and retrieving the values, consider using the CPAN module Sentinel or something similar.</p> <h3>Lexical Subroutines</h3>
<p>Beginning with Perl 5.18, you can declare a private subroutine with &quot;my&quot; or &quot;state&quot;. As with state variables, the &quot;state&quot; keyword is only available under &quot;use feature 'state'&quot; or &quot;use v5.10&quot; or higher.</p>
<p>Prior to Perl 5.26, lexical subroutines were deemed experimental and were available only under the &quot;use feature 'lexical_subs'&quot; pragma. They also produced a warning unless the &quot;experimental::lexical_subs&quot; warnings category was disabled.</p>
<p>These subroutines are only visible within the block in which they are declared, and only after that declaration:</p>

<pre>    # Include these two lines if your code is intended to run under Perl
    # versions earlier than 5.26.
    no warnings &quot;experimental::lexical_subs&quot;;
    use feature 'lexical_subs';
    foo();              # calls the package/global subroutine
    state sub foo {
        foo();          # also calls the package subroutine
    }
    foo();              # calls &quot;state&quot; sub
    my $ref = \&amp;foo;    # take a reference to &quot;state&quot; sub
    my sub bar { ... }
    bar();              # calls &quot;my&quot; sub
</pre>
<p>You can't (directly) write a recursive lexical subroutine:</p>

<pre>    # WRONG
    my sub baz {
        baz();
    }
</pre>
<p>This example fails because baz() refers to the package/global subroutine &quot;baz&quot;, not the lexical subroutine currently being defined.</p>
<p>The solution is to use &quot;__SUB__&quot;:</p>

<pre>    my sub baz {
        __SUB__-&gt;();    # calls itself
    }
</pre>
<p>It is possible to predeclare a lexical subroutine. The &quot;sub foo {...}&quot; subroutine definition syntax respects any previous &quot;my sub;&quot; or &quot;state sub;&quot; declaration. Using this to define recursive subroutines is a bad idea, however:</p>

<pre>    my sub baz;         # predeclaration
    sub baz {           # define the &quot;my&quot; sub
        baz();          # WRONG: calls itself, but leaks memory
    }
</pre>
<p>Just like &quot;my $f; $f = sub { $f-&gt;() }&quot;, this example leaks memory. The name &quot;baz&quot; is a reference to the subroutine, and the subroutine uses the name &quot;baz&quot;; they keep each other alive (see &quot;Circular References&quot; in perlref).</p>
<p><i>&quot;state sub&quot;</i><i> vs </i><i>&quot;my sub&quot;</i><i></i></p>
<p>What is the difference between &quot;state&quot; subs and &quot;my&quot; subs? Each time that execution enters a block when &quot;my&quot; subs are declared, a new copy of each sub is created. &quot;State&quot; subroutines persist from one execution of the containing block to the next.</p>
<p>So, in general, &quot;state&quot; subroutines are faster. But &quot;my&quot; subs are necessary if you want to create closures:</p>

<pre>    sub whatever {
        my $x = shift;
        my sub inner {
            ... do something with $x ...
        }
        inner();
    }
</pre>
<p>In this example, a new $x is created when &quot;whatever&quot; is called, and also a new &quot;inner&quot;, which can see the new $x. A &quot;state&quot; sub will only see the $x from the first call to &quot;whatever&quot;.</p>
<p><i>&quot;our&quot;</i><i> subroutines</i></p>
<p>Like &quot;our $variable&quot;, &quot;our sub&quot; creates a lexical alias to the package subroutine of the same name.</p>
<p>The two main uses for this are to switch back to using the package sub inside an inner scope:</p>

<pre>    sub foo { ... }
    sub bar {
        my sub foo { ... }
        {
            # need to use the outer foo here
            our sub foo;
            foo();
        }
    }
</pre>
<p>and to make a subroutine visible to other packages in the same scope:</p>

<pre>    package MySneakyModule;
    our sub do_something { ... }
    sub do_something_with_caller {
        package DB;
        () = caller 1;          # sets @DB::args
        do_something(@args);    # uses MySneakyModule::do_something
    }
</pre> <h3>Passing Symbol Table Entries (typeglobs)</h3>
<p><b>WARNING</b>: The mechanism described in this section was originally the only way to simulate pass-by-reference in older versions of Perl. While it still works fine in modern versions, the new reference mechanism is generally easier to work with. See below.</p>
<p>Sometimes you don't want to pass the value of an array to a subroutine but rather the name of it, so that the subroutine can modify the global copy of it rather than working with a local copy. In Perl you can refer to all objects of a particular name by prefixing the name with a star: *foo. This is often known as a &quot;typeglob&quot;, because the star on the front can be thought of as a wildcard match for all the funny prefix characters on variables and subroutines and such.</p>
<p>When evaluated, the typeglob produces a scalar value that represents all the objects of that name, including any filehandle, format, or subroutine. When assigned to, it causes the name mentioned to refer to whatever &quot;*&quot; value was assigned to it. Example:</p>

<pre>    sub doubleary {
        local(*someary) = @_;
        foreach $elem (@someary) {
            $elem *= 2;
        }
    }
    doubleary(*foo);
    doubleary(*bar);
</pre>
<p>Scalars are already passed by reference, so you can modify scalar arguments without using this mechanism by referring explicitly to $_[0] etc. You can modify all the elements of an array by passing all the elements as scalars, but you have to use the &quot;*&quot; mechanism (or the equivalent reference mechanism) to &quot;push&quot;, &quot;pop&quot;, or change the size of an array. It will certainly be faster to pass the typeglob (or reference).</p>
<p>Even if you don't want to modify an array, this mechanism is useful for passing multiple arrays in a single LIST, because normally the LIST mechanism will merge all the array values so that you can't extract out the individual arrays. For more on typeglobs, see &quot;Typeglobs and Filehandles&quot; in perldata.</p> <h3>When to Still Use <b>local()</b></h3>
<p>Despite the existence of &quot;my&quot;, there are still three places where the &quot;local&quot; operator still shines. In fact, in these three places, you <i>must</i> use &quot;local&quot; instead of &quot;my&quot;.</p>
<dl> 
<dt>1.</dt> 
<dd>You need to give a global variable a temporary value, especially $_. <p>The global variables, like @ARGV or the punctuation variables, must be &quot;local&quot;ized with local(). This block reads in <i>/etc/motd</i>, and splits it up into chunks separated by lines of equal signs, which are placed in @Fields.</p>  <pre>    {
        local @ARGV = (&quot;/etc/motd&quot;);
        local $/ = undef;
        local $_ = &lt;&gt;;
        @Fields = split /^\s*=+\s*$/;
    }
    </pre> <p>In particular, it's important to &quot;local&quot;ize $_ in any routine that assigns to it. Look out for implicit assignments in &quot;while&quot; conditionals.</p> </dd> 
<dt>2.</dt> 
<dd>You need to create a local file or directory handle or a local function. <p>A function that needs a filehandle of its own must use local() on a complete typeglob. This can be used to create new symbol table entries:</p>  <pre>    sub ioqueue {
        local  (*READER, *WRITER);    # not my!
        pipe    (READER,  WRITER)     or die &quot;pipe: $!&quot;;
        return (*READER, *WRITER);
    }
    ($head, $tail) = ioqueue();
    </pre> <p>See the Symbol module for a way to create anonymous symbol table entries.</p> <p>Because assignment of a reference to a typeglob creates an alias, this can be used to create what is effectively a local function, or at least, a local alias.</p>  <pre>    {
        local *grow = \&amp;shrink; # only until this block exits
        grow();                # really calls shrink()
        move();                # if move() grow()s, it shrink()s too
    }
    grow();                    # get the real grow() again
    </pre> <p>See &quot;Function Templates&quot; in perlref for more about manipulating functions by name in this way.</p> </dd> 
<dt>3.</dt> 
<dd>You want to temporarily change just one element of an array or hash. <p>You can &quot;local&quot;ize just one element of an aggregate. Usually this is done on dynamics:</p>  <pre>    {
        local $SIG{INT} = 'IGNORE';
        funct();                            # uninterruptible
    }
    # interruptibility automatically restored here
    </pre> <p>But it also works on lexically declared aggregates.</p> </dd>
</dl> <h3>Pass by Reference</h3>
<p>If you want to pass more than one array or hash into a function--or return them from it--and have them maintain their integrity, then you're going to have to use an explicit pass-by-reference. Before you do that, you need to understand references as detailed in perlref. This section may not make much sense to you otherwise.</p>
<p>Here are a few simple examples. First, let's pass in several arrays to a function and have it &quot;pop&quot; all of them, returning a new list of all their former last elements:</p>

<pre>    @tailings = popmany ( \@w, \@x, \@y, \@z );
    sub popmany {
        my $aref;
        my @retlist;
        foreach $aref ( @_ ) {
            push @retlist, pop @$aref;
        }
        return @retlist;
    }
</pre>
<p>Here's how you might write a function that returns a list of keys occurring in all the hashes passed to it:</p>

<pre>    @common = inter( \%foo, \%bar, \%joe );
    sub inter {
        my ($k, $href, %seen); # locals
        foreach $href (@_) {
            while ( $k = each %$href ) {
                $seen{$k}++;
            }
        }
        return grep { $seen{$_} == @_ } keys %seen;
    }
</pre>
<p>So far, we're using just the normal list return mechanism. What happens if you want to pass or return a hash? Well, if you're using only one of them, or you don't mind them concatenating, then the normal calling convention is ok, although a little expensive.</p>
<p>Where people get into trouble is here:</p>

<pre>    (@w, @x) = func(@y, @z);
or
    (%w, %x) = func(%y, %z);
</pre>
<p>That syntax simply won't work. It sets just @w or %w and clears the @x or %x. Plus the function didn't get passed into two separate arrays or hashes: it got one long list in @_, as always.</p>
<p>If you can arrange for everyone to deal with this through references, it's cleaner code, although not so nice to look at. Here's a function that takes two array references as arguments, returning the two array elements in order of how many elements they have in them:</p>

<pre>    ($wref, $xref) = func(\@y, \@z);
    print &quot;@$wref has more than @$xref\n&quot;;
    sub func {
        my ($yref, $zref) = @_;
        if (@$yref &gt; @$zref) {
            return ($yref, $zref);
        } else {
            return ($zref, $yref);
        }
    }
</pre>
<p>It turns out that you can actually do this also:</p>

<pre>    (*w, *x) = func(\@y, \@z);
    print &quot;@w has more than @x\n&quot;;
    sub func {
        local (*y, *z) = @_;
        if (@y &gt; @z) {
            return (\@y, \@z);
        } else {
            return (\@z, \@y);
        }
    }
</pre>
<p>Here we're using the typeglobs to do symbol table aliasing. It's a tad subtle, though, and also won't work if you're using &quot;my&quot; variables, because only globals (even in disguise as &quot;local&quot;s) are in the symbol table.</p>
<p>If you're passing around filehandles, you could usually just use the bare typeglob, like *STDOUT, but typeglobs references work, too. For example:</p>

<pre>    splutter(\*STDOUT);
    sub splutter {
        my $fh = shift;
        print $fh &quot;her um well a hmmm\n&quot;;
    }
    $rec = get_rec(\*STDIN);
    sub get_rec {
        my $fh = shift;
        return scalar &lt;$fh&gt;;
    }
</pre>
<p>If you're planning on generating new filehandles, you could do this. Notice to pass back just the bare *FH, not its reference.</p>

<pre>    sub openit {
        my $path = shift;
        local *FH;
        return open (FH, $path) ? *FH : undef;
    }
</pre> <h3>Prototypes</h3>
<p>Perl supports a very limited kind of compile-time argument checking using function prototyping. This can be declared in either the PROTO section or with a prototype attribute. If you declare either of</p>

<pre>    sub mypush (\@@)
    sub mypush :prototype(\@@)
</pre>
<p>then mypush() takes arguments exactly like push() does.</p>
<p>If subroutine signatures are enabled (see &quot;Signatures&quot;), then the shorter PROTO syntax is unavailable, because it would clash with signatures. In that case, a prototype can only be declared in the form of an attribute.</p>
<p>The function declaration must be visible at compile time. The prototype affects only interpretation of regular calls to the function, where regular is defined as not using the &quot;&amp;&quot; sigil. In other words, if you call it like a built-in function, then it behaves like a built-in function. If you call it like an old-fashioned (perl4) subroutine, then it behaves like an old-fashioned subroutine. It naturally falls out from this rule that prototypes have no influence on subroutine references like &quot;\&amp;foo&quot; or on indirect subroutine calls like &quot;&amp;{$subref}()&quot; or $subref-&gt;().</p>
<p>Method calls are not influenced by prototypes either, because the function to be called is indeterminate at compile time, since the exact code called depends on inheritance.</p>
<p>Because the intent of this feature is primarily to let you define subroutines that work like built-in functions, here are prototypes for some other functions that parse almost exactly like the corresponding built-in.</p>

<pre>    Declared as             Called as
    sub mylink ($$)         mylink $old, $new
    sub myvec ($$$)         myvec $var, $offset, 1
    sub myindex ($$;$)      myindex getstring(), &quot;substr&quot;
    sub mysyswrite ($$$;$)  mysyswrite $buf, 0, length($buf) - $off, $off
    sub myreverse (@)       myreverse $x, $y, $z
    sub myjoin ($@)         myjoin &quot;:&quot;, $x, $y, $z
    sub mypop (\@)          mypop @array
    sub mysplice (\@$$@)    mysplice @array, 0, 2, @pushme
    sub mykeys (\[%@])      mykeys $hashref-&gt;%*
    sub myopen (*;$)        myopen HANDLE, $name
    sub mypipe (**)         mypipe READHANDLE, WRITEHANDLE
    sub mygrep (&amp;@)         mygrep { /foo/ } $x, $y, $z
    sub myrand (;$)         myrand 42
    sub mytime ()           mytime
</pre>
<p>Any backslashed prototype character represents an actual argument that must start with that character (optionally preceded by &quot;my&quot;, &quot;our&quot; or &quot;local&quot;), with the exception of &quot;$&quot;, which will accept any scalar lvalue expression, such as &quot;$foo = 7&quot; or &quot;my_function()-&gt;[0]&quot;. The value passed as part of @_ will be a reference to the actual argument given in the subroutine call, obtained by applying &quot;\&quot; to that argument.</p>
<p>You can use the &quot;\[]&quot; backslash group notation to specify more than one allowed argument type. For example:</p>

<pre>    sub myref (\[$@%&amp;*])
</pre>
<p>will allow calling <b>myref()</b> as</p>

<pre>    myref $var
    myref @array
    myref %hash
    myref &amp;sub
    myref *glob
</pre>
<p>and the first argument of <b>myref()</b> will be a reference to a scalar, an array, a hash, a subroutine, or a glob.</p>
<p>Unbackslashed prototype characters have special meanings. Any unbackslashed &quot;@&quot; or &quot;%&quot; eats all remaining arguments, and forces list context. An argument represented by &quot;$&quot; forces scalar context. An &quot;&amp;&quot; requires an anonymous subroutine, which, if passed as the first argument, may look like a bare block: It does not require the &quot;sub&quot; keyword or a subsequent comma.</p>
<p>A &quot;*&quot; allows the subroutine to accept a bareword, constant, scalar expression, typeglob, or a reference to a typeglob in that slot. The value will be available to the subroutine either as a simple scalar, or (in the latter two cases) as a reference to the typeglob. If you wish to always convert such arguments to a typeglob reference, use <b>Symbol::qualify_to_ref()</b> as follows:</p>

<pre>    use Symbol 'qualify_to_ref';
    sub foo (*) {
        my $fh = qualify_to_ref(shift, caller);
        ...
    }
</pre>
<p>The &quot;+&quot; prototype is a special alternative to &quot;$&quot; that will act like &quot;\[@%]&quot; when given a literal array or hash variable, but will otherwise force scalar context on the argument. This is useful for functions which should accept either a literal array or an array reference as the argument:</p>

<pre>    sub mypush (+@) {
        my $aref = shift;
        die &quot;Not an array or arrayref&quot; unless ref $aref eq 'ARRAY';
        push @$aref, @_;
    }
</pre>
<p>When using the &quot;+&quot; prototype, your function must check that the argument is of an acceptable type.</p>
<p>A semicolon (&quot;;&quot;) separates mandatory arguments from optional arguments. It is redundant before &quot;@&quot; or &quot;%&quot;, which gobble up everything else.</p>
<p>As the last character of a prototype, or just before a semicolon, a &quot;@&quot; or a &quot;%&quot;, you can use &quot;_&quot; in place of &quot;$&quot;: if this argument is not provided, $_ will be used instead.</p>
<p>Note how the last three examples in the table above are treated specially by the parser. mygrep() is parsed as a true list operator, myrand() is parsed as a true unary operator with unary precedence the same as rand(), and mytime() is truly without arguments, just like time(). That is, if you say</p>

<pre>    mytime +2;
</pre>
<p>you'll get &quot;mytime() + 2&quot;, not mytime(2), which is how it would be parsed without a prototype. If you want to force a unary function to have the same precedence as a list operator, add &quot;;&quot; to the end of the prototype:</p>

<pre>    sub mygetprotobynumber($;);
    mygetprotobynumber $x &gt; $y; # parsed as mygetprotobynumber($x &gt; $y)
</pre>
<p>The interesting thing about &quot;&amp;&quot; is that you can generate new syntax with it, provided it's in the initial position:</p>

<pre>    sub try (&amp;@) {
        my($try,$catch) = @_;
        eval { &amp;$try };
        if ($@) {
            local $_ = $@;
            &amp;$catch;
        }
    }
    sub catch (&amp;) { $_[0] }
    try {
        die &quot;phooey&quot;;
    } catch {
        /phooey/ and print &quot;unphooey\n&quot;;
    };
</pre>
<p>That prints &quot;unphooey&quot;. (Yes, there are still unresolved issues having to do with visibility of @_. I'm ignoring that question for the moment. (But note that if we make @_ lexically scoped, those anonymous subroutines can act like closures... (Gee, is this sounding a little Lispish? (Never mind.))))</p>
<p>And here's a reimplementation of the Perl &quot;grep&quot; operator:</p>

<pre>    sub mygrep (&amp;@) {
        my $code = shift;
        my @result;
        foreach $_ (@_) {
            push(@result, $_) if &amp;$code;
        }
        @result;
    }
</pre>
<p>Some folks would prefer full alphanumeric prototypes. Alphanumerics have been intentionally left out of prototypes for the express purpose of someday in the future adding named, formal parameters. The current mechanism's main goal is to let module writers provide better diagnostics for module users. Larry feels the notation quite understandable to Perl programmers, and that it will not intrude greatly upon the meat of the module, nor make it harder to read. The line noise is visually encapsulated into a small pill that's easy to swallow.</p>
<p>If you try to use an alphanumeric sequence in a prototype you will generate an optional warning - &quot;Illegal character in prototype...&quot;. Unfortunately earlier versions of Perl allowed the prototype to be used as long as its prefix was a valid prototype. The warning may be upgraded to a fatal error in a future version of Perl once the majority of offending code is fixed.</p>
<p>It's probably best to prototype new functions, not retrofit prototyping into older ones. That's because you must be especially careful about silent impositions of differing list versus scalar contexts. For example, if you decide that a function should take just one parameter, like this:</p>

<pre>    sub func ($) {
        my $n = shift;
        print &quot;you gave me $n\n&quot;;
    }
</pre>
<p>and someone has been calling it with an array or expression returning a list:</p>

<pre>    func(@foo);
    func( $text =~ /\w+/g );
</pre>
<p>Then you've just supplied an automatic &quot;scalar&quot; in front of their argument, which can be more than a bit surprising. The old @foo which used to hold one thing doesn't get passed in. Instead, func() now gets passed in a 1; that is, the number of elements in @foo. And the &quot;m//g&quot; gets called in scalar context so instead of a list of words it returns a boolean result and advances pos($text). Ouch!</p>
<p>If a sub has both a PROTO and a BLOCK, the prototype is not applied until after the BLOCK is completely defined. This means that a recursive function with a prototype has to be predeclared for the prototype to take effect, like so:</p>

<pre>    sub foo($$);
    sub foo($$) {
        foo 1, 2;
    }
</pre>
<p>This is all very powerful, of course, and should be used only in moderation to make the world a better place.</p> <h3>Constant Functions</h3>
<p>Functions with a prototype of &quot;()&quot; are potential candidates for inlining. If the result after optimization and constant folding is either a constant or a lexically-scoped scalar which has no other references, then it will be used in place of function calls made without &quot;&amp;&quot;. Calls made using &quot;&amp;&quot; are never inlined. (See constant for an easy way to declare most constants.)</p>
<p>The following functions would all be inlined:</p>

<pre>    sub pi ()           { 3.14159 }             # Not exact, but close.
    sub PI ()           { 4 * atan2 1, 1 }      # As good as it gets,
                                                # and it's inlined, too!
    sub ST_DEV ()       { 0 }
    sub ST_INO ()       { 1 }
    sub FLAG_FOO ()     { 1 &lt;&lt; 8 }
    sub FLAG_BAR ()     { 1 &lt;&lt; 9 }
    sub FLAG_MASK ()    { FLAG_FOO | FLAG_BAR }
    sub OPT_BAZ ()      { not (0x1B58 &amp; FLAG_MASK) }
    sub N () { int(OPT_BAZ) / 3 }
    sub FOO_SET () { 1 if FLAG_MASK &amp; FLAG_FOO }
    sub FOO_SET2 () { if (FLAG_MASK &amp; FLAG_FOO) { 1 } }
</pre>
<p>(Be aware that the last example was not always inlined in Perl 5.20 and earlier, which did not behave consistently with subroutines containing inner scopes.) You can countermand inlining by using an explicit &quot;return&quot;:</p>

<pre>    sub baz_val () {
        if (OPT_BAZ) {
            return 23;
        }
        else {
            return 42;
        }
    }
    sub bonk_val () { return 12345 }
</pre>
<p>As alluded to earlier you can also declare inlined subs dynamically at BEGIN time if their body consists of a lexically-scoped scalar which has no other references. Only the first example here will be inlined:</p>

<pre>    BEGIN {
        my $var = 1;
        no strict 'refs';
        *INLINED = sub () { $var };
    }
    BEGIN {
        my $var = 1;
        my $ref = \$var;
        no strict 'refs';
        *NOT_INLINED = sub () { $var };
    }
</pre>
<p>A not so obvious caveat with this (see [RT #79908]) is what happens if the variable is potentially modifiable. For example:</p>

<pre>    BEGIN {
        my $x = 10;
        *FOO = sub () { $x };
        $x++;
    }
    print FOO(); # printed 10 prior to 5.32.0
</pre>
<p>From Perl 5.22 onwards this gave a deprecation warning, and from Perl 5.32 onwards it became a run-time error. Previously the variable was immediately inlined, and stopped behaving like a normal lexical variable; so it printed 10, not 11.</p>
<p>If you still want such a subroutine to be inlined (with no warning), make sure the variable is not used in a context where it could be modified aside from where it is declared.</p>

<pre>    # Fine, no warning
    BEGIN {
        my $x = 54321;
        *INLINED = sub () { $x };
    }
    # Error
    BEGIN {
        my $x;
        $x = 54321;
        *ALSO_INLINED = sub () { $x };
    }
</pre>
<p>Perl 5.22 also introduced the &quot;const&quot; attribute as an alternative. It was initially experimental, but made stable in Perl 5.40. When applied to an anonymous subroutine, it forces the sub to be called when the &quot;sub&quot; expression is evaluated. The return value is captured and turned into a constant subroutine:</p>

<pre>    my $x = 54321;
    *INLINED = sub : const { $x };
    $x++;
</pre>
<p>The return value of &quot;INLINED&quot; in this example will always be 54321, regardless of later modifications to $x. You can also put any arbitrary code inside the sub, at it will be executed immediately and its return value captured the same way.</p>
<p>If you really want a subroutine with a &quot;()&quot; prototype that returns a lexical variable you can easily force it to not be inlined by adding an explicit &quot;return&quot;:</p>

<pre>    BEGIN {
        my $x = 10;
        *FOO = sub () { return $x };
        $x++;
    }
    print FOO(); # prints 11
</pre>
<p>The easiest way to tell if a subroutine was inlined is by using B::Deparse. Consider this example of two subroutines returning 1, one with a &quot;()&quot; prototype causing it to be inlined, and one without (with deparse output truncated for clarity):</p>

<pre>    $ perl -MO=Deparse -e 'sub ONE { 1 } if (ONE) { print ONE if ONE }'
    sub ONE {
        1;
    }
    if (ONE ) {
        print ONE() if ONE ;
    }
    $ perl -MO=Deparse -e 'sub ONE () { 1 } if (ONE) { print ONE if ONE }'
    sub ONE () { 1 }
    do {
        print 1
    };
</pre>
<p>If you redefine a subroutine that was eligible for inlining, you'll get a warning by default. You can use this warning to tell whether or not a particular subroutine is considered inlinable, since it's different than the warning for overriding non-inlined subroutines:</p>

<pre>    $ perl -e 'sub one () {1} sub one () {2}'
    Constant subroutine one redefined at -e line 1.
    $ perl -we 'sub one {1} sub one {2}'
    Subroutine one redefined at -e line 1.
</pre>
<p>The warning is considered severe enough not to be affected by the <b>-w</b> switch (or its absence) because previously compiled invocations of the function will still be using the old value of the function. If you need to be able to redefine the subroutine, you need to ensure that it isn't inlined, either by dropping the &quot;()&quot; prototype (which changes calling semantics, so beware) or by thwarting the inlining mechanism in some other way, e.g. by adding an explicit &quot;return&quot;, as mentioned above:</p>

<pre>    sub not_inlined () { return 23 }
</pre> <h3>Overriding Built-in Functions</h3>
<p>Many built-in functions may be overridden, though this should be tried only occasionally and for good reason. Typically this might be done by a package attempting to emulate missing built-in functionality on a non-Unix system.</p>
<p>Overriding may be done only by importing the name from a module at compile time--ordinary predeclaration isn't good enough. However, the &quot;use subs&quot; pragma lets you, in effect, predeclare subs via the import syntax, and these names may then override built-in ones:</p>

<pre>    use subs 'chdir', 'chroot', 'chmod', 'chown';
    chdir $somewhere;
    sub chdir { ... }
</pre>
<p>To unambiguously refer to the built-in form, precede the built-in name with the special package qualifier &quot;CORE::&quot;. For example, saying CORE::open() always refers to the built-in open(), even if the current package has imported some other subroutine called &amp;open() from elsewhere. Even though it looks like a regular function call, it isn't: the &quot;CORE::&quot; prefix in that case is part of Perl's syntax, and works for any keyword, regardless of what is in the &quot;CORE&quot; package. Taking a reference to it, that is, &quot;\&amp;CORE::open&quot;, only works for some keywords. See CORE.</p>
<p>Library modules should not in general export built-in names like &quot;open&quot; or &quot;chdir&quot; as part of their default @EXPORT list, because these may sneak into someone else's namespace and change the semantics unexpectedly. Instead, if the module adds that name to @EXPORT_OK, then it's possible for a user to import the name explicitly, but not implicitly. That is, they could say</p>

<pre>    use Module 'open';
</pre>
<p>and it would import the &quot;open&quot; override. But if they said</p>

<pre>    use Module;
</pre>
<p>they would get the default imports without overrides.</p>
<p>The foregoing mechanism for overriding built-in is restricted, quite deliberately, to the package that requests the import. There is a second method that is sometimes applicable when you wish to override a built-in everywhere, without regard to namespace boundaries. This is achieved by importing a sub into the special namespace &quot;CORE::GLOBAL::&quot;. Here is an example that quite brazenly replaces the &quot;glob&quot; operator with something that understands regular expressions.</p>

<pre>    package REGlob;
    require Exporter;
    @ISA = 'Exporter';
    @EXPORT_OK = 'glob';
    sub import {
        my $pkg = shift;
        return unless @_;
        my $sym = shift;
        my $where = ($sym =~ s/^GLOBAL_// ? 'CORE::GLOBAL' : caller(0));
        $pkg-&gt;export($where, $sym, @_);
    }
    sub glob {
        my $pat = shift;
        my @got;
        if (opendir my $d, '.') {
            @got = grep /$pat/, readdir $d;
            closedir $d;
        }
        return @got;
    }
    1;
</pre>
<p>And here's how it could be (ab)used:</p>

<pre>    #use REGlob 'GLOBAL_glob';      # override glob() in ALL namespaces
    package Foo;
    use REGlob 'glob';              # override glob() in Foo:: only
    print for &lt;^[a-z_]+\.pm\$&gt;;     # show all pragmatic modules
</pre>
<p>The initial comment shows a contrived, even dangerous example. By overriding &quot;glob&quot; globally, you would be forcing the new (and subversive) behavior for the &quot;glob&quot; operator for <i>every</i> namespace, without the complete cognizance or cooperation of the modules that own those namespaces. Naturally, this should be done with extreme caution--if it must be done at all.</p>
<p>The &quot;REGlob&quot; example above does not implement all the support needed to cleanly override Perl's &quot;glob&quot; operator. The built-in &quot;glob&quot; has different behaviors depending on whether it appears in a scalar or list context, but our &quot;REGlob&quot; doesn't. Indeed, many Perl built-ins have such context sensitive behaviors, and these must be adequately supported by a properly written override. For a fully functional example of overriding &quot;glob&quot;, study the implementation of &quot;File::DosGlob&quot; in the standard library.</p>
<p>When you override a built-in, your replacement should be consistent (if possible) with the built-in native syntax. You can achieve this by using a suitable prototype. To get the prototype of an overridable built-in, use the &quot;prototype&quot; function with an argument of &quot;CORE::builtin_name&quot; (see &quot;prototype&quot; in perlfunc).</p>
<p>Note however that some built-ins can't have their syntax expressed by a prototype (such as &quot;system&quot; or &quot;chomp&quot;). If you override them you won't be able to fully mimic their original syntax.</p>
<p>The built-ins &quot;do&quot;, &quot;require&quot; and &quot;glob&quot; can also be overridden, but due to special magic, their original syntax is preserved, and you don't have to define a prototype for their replacements. (You can't override the &quot;do BLOCK&quot; syntax, though).</p>
<p>&quot;require&quot; has special additional dark magic: if you invoke your &quot;require&quot; replacement as &quot;require Foo::Bar&quot;, it will actually receive the argument &quot;Foo/Bar.pm&quot; in @_. See &quot;require&quot; in perlfunc.</p>
<p>And, as you'll have noticed from the previous example, if you override &quot;glob&quot;, the &quot;&lt;*&gt;&quot; glob operator is overridden as well.</p>
<p>In a similar fashion, overriding the &quot;readline&quot; function also overrides the equivalent I/O operator &quot;&lt;FILEHANDLE&gt;&quot;. Also, overriding &quot;readpipe&quot; also overrides the operators `` and &quot;qx//&quot;.</p>
<p>Finally, some built-ins (e.g. &quot;exists&quot; or &quot;grep&quot;) can't be overridden.</p> <h3>Autoloading</h3>
<p>If you call a subroutine that is undefined, you would ordinarily get an immediate, fatal error complaining that the subroutine doesn't exist. (Likewise for subroutines being used as methods, when the method doesn't exist in any base class of the class's package.) However, if an &quot;AUTOLOAD&quot; subroutine is defined in the package or packages used to locate the original subroutine, then that &quot;AUTOLOAD&quot; subroutine is called with the arguments that would have been passed to the original subroutine. The fully qualified name of the original subroutine magically appears in the global $AUTOLOAD variable of the same package as the &quot;AUTOLOAD&quot; routine. The name is not passed as an ordinary argument because, er, well, just because, that's why. (As an exception, a method call to a nonexistent &quot;import&quot; or &quot;unimport&quot; method is just skipped instead. Also, if the AUTOLOAD subroutine is an XSUB, there are other ways to retrieve the subroutine name. See &quot;Autoloading with XSUBs&quot; in perlguts for details.)</p>
<p>Many &quot;AUTOLOAD&quot; routines load in a definition for the requested subroutine using <b>eval()</b>, then execute that subroutine using a special form of <b>goto()</b> that erases the stack frame of the &quot;AUTOLOAD&quot; routine without a trace. (See the source to the standard module documented in AutoLoader, for example.) But an &quot;AUTOLOAD&quot; routine can also just emulate the routine and never define it. For example, let's pretend that a function that wasn't defined should just invoke &quot;system&quot; with those arguments. All you'd do is:</p>

<pre>    sub AUTOLOAD {
        our $AUTOLOAD;              # keep 'use strict' happy
        my $program = $AUTOLOAD;
        $program =~ s/.*:://;
        system($program, @_);
    }
    date();
    who();
    ls('-l');
</pre>
<p>In fact, if you predeclare functions you want to call that way, you don't even need parentheses:</p>

<pre>    use subs qw(date who ls);
    date;
    who;
    ls '-l';
</pre>
<p>A more complete example of this is the Shell module on CPAN, which can treat undefined subroutine calls as calls to external programs.</p>
<p>Mechanisms are available to help modules writers split their modules into autoloadable files. See the standard AutoLoader module described in AutoLoader and in AutoSplit, the standard SelfLoader modules in SelfLoader, and the document on adding C functions to Perl code in perlxs.</p> <h3>Subroutine Attributes</h3>
<p>A subroutine declaration or definition may have a list of attributes associated with it. If such an attribute list is present, it is broken up at space or colon boundaries and treated as though a &quot;use attributes&quot; had been seen. See attributes for details about what attributes are currently supported. Unlike the limitation with the obsolescent &quot;use attrs&quot;, the &quot;sub : ATTRLIST&quot; syntax works to associate the attributes with a pre-declaration, and not just with a subroutine definition.</p>
<p>The attributes must be valid as simple identifier names (without any punctuation other than the '_' character). They may have a parameter list appended, which is only checked for whether its parentheses ('(',')') nest properly.</p>
<p>Examples of valid syntax (even though the attributes are unknown):</p>

<pre>    sub fnord (&amp;\%) : switch(10,foo(7,3))  :  expensive;
    sub plugh () : Ugly('\(&quot;) :Bad;
    sub xyzzy : _5x5 { ... }
</pre>
<p>Examples of invalid syntax:</p>

<pre>    sub fnord : switch(10,foo();    # ()-string not balanced
    sub snoid : Ugly('(');          # ()-string not balanced
    sub xyzzy : 5x5;                # &quot;5x5&quot; not a valid identifier
    sub plugh : Y2::north;          # &quot;Y2::north&quot; not a simple identifier
    sub snurt : foo + bar;          # &quot;+&quot; not a colon or space
</pre>
<p>The attribute list is passed as a list of constant strings to the code which associates them with the subroutine. In particular, the second example of valid syntax above currently looks like this in terms of how it's parsed and invoked:</p>

<pre>    use attributes __PACKAGE__, \&amp;plugh, q[Ugly('\(&quot;)], 'Bad';
</pre>
<p>For further details on attribute lists and their manipulation, see attributes and Attribute::Handlers.</p> <h2>SEE ALSO</h2>
<p>See &quot;Function Templates&quot; in perlref for more about references and closures. See perlxs if you'd like to learn about calling C subroutines from Perl. See perlembed if you'd like to learn about calling Perl subroutines from C. See perlmod to learn about bundling up your functions in separate files. See perlmodlib to learn what library modules come standard on your system. See perlootut to learn how to make object method calls.</p>
