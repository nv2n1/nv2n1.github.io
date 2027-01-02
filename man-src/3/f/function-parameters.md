---
title: "Function::Parameters(3)"
name: "function-parameters"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-parameters/"
description: "Function::Parameters – define functions and methods with parameter lists (\"subroutine signatures\")"
---

<p>Function::Parameters – define functions and methods with parameter lists (&quot;subroutine signatures&quot;)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Function::Parameters;
    # plain function
    fun foo($x, $y, $z = 5) {
        return $x + $y + $z;
    }
    print foo(1, 2), "\n";  # 8
    # method with implicit $self
    method bar($label, $n) {
        return "$label: " . ($n * $self-&gt;scale);
    }
    # named arguments: order doesn't matter in the call
    fun create_point(:$x, :$y, :$color) {
        print "creating a $color point at ($x, $y)\n";
    }
    create_point(
        color =&gt; "red",
        x     =&gt; 10,
        y     =&gt; 5,
    );
    package Derived {
        use Function::Parameters qw(:std :modifiers);
        use Moo;
        extends 'Base';
        has 'go_big' =&gt; (
            is =&gt; 'ro',
        );
        # "around" method with implicit $orig and $self
        around size() {
            return $self-&gt;$orig() * 2 if $self-&gt;go_big;
            return $self-&gt;$orig();
        }
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module provides two new keywords, &quot;fun&quot; and &quot;method&quot;, for defining functions and methods with parameter lists. At minimum this saves you from having to unpack @_ manually, but this module can do much more for you.</p>
<p>The parameter lists provided by this module are similar to the &quot;signatures&quot; feature available in perl v5.20+. However, this module supports all perl versions starting from v5.14 and it offers far more features than core signatures. The downside is that you need a C compiler if you want to install it from source, as it uses Perl's keyword plugin API in order to work reliably without requiring a source filter.</p> <h3>Default functionality</h3>
<p>This module is a lexically scoped pragma: If you &quot;use Function::Parameters&quot; inside a block or file, the keywords won't be available outside of that block or file.</p>
<p>You can also disable &quot;Function::Parameters&quot; within a block:</p>

<pre>    {
        no Function::Parameters;  # disable all keywords
        ...
    }
</pre>
<p>Or explicitly list the keywords you want to disable:</p>

<pre>    {
        no Function::Parameters qw(method);
        # 'method' is a normal identifier here
        ...
    }
</pre>
<p>You can also explicitly list the keywords you want to enable:</p>

<pre>    use Function::Parameters qw(fun);  # provides 'fun' but not 'method'
    use Function::Parameters qw(method);  # provides 'method' but not 'fun'
</pre>
<p><i>Simple parameter lists</i></p>
<p>By default you get two keywords, &quot;fun&quot; and &quot;method&quot; (but see &quot;Customizing and extending&quot; below). &quot;fun&quot; is very similar to &quot;sub&quot;. You can use it to define both named and anonymous functions:</p>

<pre>    fun left_pad($str, $n) {
        return sprintf '%*s', $n, $str;
    }
    print left_pad(&quot;hello&quot;, 10), &quot;\n&quot;;
    my $twice = fun ($x) { $x * 2 };
    print $twice-&gt;(21), &quot;\n&quot;;
</pre>
<p>In the simplest case the parameter list is just a comma-separated list of zero or more scalar variables (enclosed in parentheses, following the function name, if any).</p>
<p>&quot;Function::Parameters&quot; automatically validates the arguments your function is called with. If the number of arguments doesn't match the parameter list, an exception is thrown.</p>
<p>Apart from that, the parameter variables are defined and initialized as if by:</p>

<pre>    sub left_pad {
        sub left_pad;
        my ($str, $n) = @_;
        ...
    }
</pre>
<p>In particular, @_ is still available in functions defined by &quot;fun&quot; and holds the original argument list.</p>
<p>The inner &quot;sub left_pad;&quot; declaration is intended to illustrate that the name of the function being defined is in scope in its own body, meaning you can call it recursively without having to use parentheses:</p>

<pre>    fun fac($n) {
        return 1 if $n &lt; 2;
        return $n * fac $n - 1;
    }
</pre>
<p>In a normal &quot;sub&quot; the last line would have had to be written &quot;return $n * fac($n - 1);&quot;.</p>
<p>&quot;method&quot; is almost the same as &quot;fun&quot; but automatically creates a $self variable as the first parameter (which is removed from @_):</p>

<pre>    method foo($x, $y) {
        ...
    }
    # works like:
    sub foo :method {
        my $self = shift;
        my ($x, $y) = @_;
        ...
    }
</pre>
<p>As you can see, the &quot;:method&quot; attribute is also added automatically (see &quot;method&quot; in attributes for details).</p>
<p>In some cases (e.g. class methods) $self is not the best name for the invocant of the method. You can override it on a case-by-case basis by putting a variable name followed by a &quot;:&quot; (colon) as the first thing in the parameter list:</p>

<pre>    method new($class: $x, $y) {
        return bless { x =&gt; $x, y =&gt; $y }, $class;
    }
</pre>
<p>Here the invocant is named $class, not $self. It looks a bit weird but still works the same way if the remaining parameter list is empty:</p>

<pre>    method from_env($class:) {
        return $class-&gt;new($ENV{x}, $ENV{y});
    }
</pre>
<p><i>Default arguments</i></p>
<p>(Most of the following examples use &quot;fun&quot; only. Unless specified otherwise, everything applies to &quot;method&quot; as well.)</p>
<p>You can make some arguments optional by giving them default values.</p>

<pre>    fun passthrough($x, $y //= 42, $z = []) {
        return ($x, $y, $z);
    }
</pre>
<p>In this example the first parameter $x is required, but $y and $z are optional.</p>

<pre>    passthrough('a', 'b', 'c', 'd')   # error: Too many arguments
    passthrough('a', 'b', 'c')        # returns ('a', 'b', 'c')
    passthrough('a', 'b', undef)      # returns ('a', 'b', undef)
    passthrough('a', 'b')             # returns ('a', 'b', [])
    passthrough('a', undef)           # returns ('a', 42, [])
    passthrough('a', undef, 'c')      # returns ('a', 42, 'c')
    passthrough('a')                  # returns ('a', 42, [])
    passthrough()                     # error: Too few arguments
</pre>
<p>Default arguments specified with &quot;=&quot; are evaluated whenever a corresponding real argument is not passed in by the caller. &quot;undef&quot; counts as a real argument; you can't use the default value for parameter <i>N</i> and still pass a value for parameter <i>N+1</i>.</p>
<p>Default arguments specified with &quot;//=&quot; are evaluated whenever a corresponding real argument is not passed in or when that argument is &quot;undef&quot;. That is, passing in &quot;undef&quot; to a &quot;//=&quot; parameter lets you explicitly request the default.</p>
<p>Both &quot;=&quot; and &quot;//=&quot; default arguments can be mixed freely in the same parameter list.</p>
<p>&quot;$z = []&quot; means each call that doesn't pass a third argument gets a new array reference (they're not shared between calls).</p>
<p>Default arguments are evaluated as part of the function body, allowing for silliness such as:</p>

<pre>    fun weird($name = return &quot;nope&quot;) {
        print &quot;Hello, $name!\n&quot;;
        return $name;
    }
    weird(&quot;Larry&quot;);  # prints &quot;Hello, Larry!&quot; and returns &quot;Larry&quot;
    weird();         # returns &quot;nope&quot; immediately; function body doesn't run
</pre>
<p>Preceding parameters are in scope for default arguments:</p>

<pre>    fun dynamic_default($x, $y = length $x) {
        return &quot;$x/$y&quot;;
    }
    dynamic_default(&quot;hello&quot;, 0)  # returns &quot;hello/0&quot;
    dynamic_default(&quot;hello&quot;)     # returns &quot;hello/5&quot;
    dynamic_default(&quot;abc&quot;)       # returns &quot;abc/3&quot;
</pre>
<p>If you just want to make a parameter optional without giving it a special value, write &quot;$param = undef&quot;. There is a special shortcut syntax for this case: &quot;$param = undef&quot; can also be written &quot;$param =&quot; (with no following expression).</p>

<pre>    fun foo($x = undef, $y = undef, $z = undef) {
        # three arguments, all optional
        ...
    }
    fun foo($x=, $y=, $z=) {
        # shorter syntax, same meaning
        ...
    }
</pre>
<p>Optional parameters must come at the end. It is not possible to have a required parameter after an optional one.</p>
<p><i>Slurpy/rest parameters</i></p>
<p>The last parameter of a function or method can be an array. This lets you slurp up any number of arguments the caller passes (0 or more).</p>

<pre>    fun scale($factor, @values) {
        return map { $_ * $factor } @values;
    }
    scale(10, 1 .. 4)  # returns (10, 20, 30, 40)
    scale(10)          # returns ()
</pre>
<p>You can also use a hash, but then the number of arguments has to be even.</p>
<p><i>Named parameters</i></p>
<p>As soon as your functions take more than three arguments, it gets harder to keep track of which argument means what:</p>

<pre>    foo($handle, $w, $h * 2 + 15, 1, 24, 'icon');
    # what do these arguments mean?
</pre>
<p>&quot;Function::Parameters&quot; offers an alternative for these kinds of situations in the form of named parameters. Unlike the parameters described previously, which are identified by position, these parameters are identified by name:</p>

<pre>    fun create_point(:$x, :$y, :$color) {
        ...
    }
    # Case 1
    create_point(
        x     =&gt; 50,
        y     =&gt; 50,
        color =&gt; 0xff_00_00,
    );
</pre>
<p>To create a named parameter, put a &quot;:&quot; (colon) in front of it in the parameter list. When the function is called, the arguments have to be supplied in the form of a hash initializer (a list of alternating keys/values). As with a hash, the order of key/value pairs doesn't matter (except in the case of duplicate keys, where the last occurrence wins):</p>

<pre>    # Case 2
    create_point(
        color =&gt; 0xff_00_00,
        x     =&gt; 50,
        y     =&gt; 50,
    );
    # Case 3
    create_point(
        x     =&gt; 200,
        color =&gt; 0x12_34_56,
        color =&gt; 0xff_00_00,
        x     =&gt; 50,
        y     =&gt; 50,
    );
</pre>
<p>Case 1, Case 2, and Case 3 all mean the same thing.</p>
<p>As with positional parameters, you can make named parameters optional by supplying a default argument with &quot;=&quot; or &quot;//=&quot;:</p>

<pre>    # use default if no 'color' key exists in the argument list
    fun create_point(:$x, :$y, :$color = 0x00_00_00) {
        ...
    }
    create_point(x =&gt; 0, y =&gt; 64)  # color =&gt; 0x00_00_00 is implicit
</pre>
<p>Or:</p>

<pre>    # use default if 'color' value is not defined
    fun create_point(:$x, :$y, :$color //= 0x00_00_00) {
        ...
    }
    create_point(x =&gt; 0, y =&gt; 64, color =&gt; undef)  # color =&gt; 0x00_00_00 is implicit
</pre>
<p>If you want to accept any key/value pairs, you can add a rest parameter (hashes are particularly useful):</p>

<pre>    fun accept_all_keys(:$name, :$age, %rest) {
        ...
    }
    accept_all_keys(
        age     =&gt; 42,
        gender  =&gt; 2,
        name    =&gt; &quot;Jamie&quot;,
        marbles =&gt; [],
    );
    # $name = &quot;Jamie&quot;;
    # $age = 42;
    # %rest = (
    #     gender  =&gt; 2,
    #     marbles =&gt; [],
    # );
</pre>
<p>You can combine positional and named parameters, but all positional parameters have to come first:</p>

<pre>    method output(
        $data,
        :$handle       = $self-&gt;output_handle,
        :$separator    = $self-&gt;separator,
        :$quote_fields = 0,
    ) {
        ...
    }
    $obj-&gt;output([&quot;greetings&quot;, &quot;from&quot;, &quot;space&quot;]);
    $obj-&gt;output(
        [&quot;a&quot;, &quot;random&quot;, &quot;example&quot;],
        quote_fields =&gt; 1,
        separator    =&gt; &quot;;&quot;,
    );
</pre>
<p><i>Unnamed parameters</i></p>
<p>If your function doesn't use a particular parameter at all, you can omit its name and just write a sigil in the parameter list:</p>

<pre>    register_callback('click', fun ($target, $) {
        ...
    });
</pre>
<p>Here we're calling a hypothetical &quot;register_callback&quot; function that registers our coderef to be called in response to a &quot;click&quot; event. It will pass two arguments to the click handler, but the coderef only cares about the first one ($target). The second parameter doesn't even get a name (just a sigil, &quot;$&quot;). This marks it as unused.</p>
<p>This case typically occurs when your functions have to conform to an externally imposed interface, e.g. because they're called by someone else. It can happen with callbacks or methods that don't need all of the arguments they get.</p>
<p>You can use unnamed slurpy parameters to accept and ignore all following arguments. In particular, &quot;fun foo(@)&quot; is a lot like &quot;sub foo&quot; in that it accepts and ignores any number of arguments (and just leaves them in @_).</p>
<p><i>Type constraints</i></p>
<p>It is possible to automatically check the types of arguments passed to your function. There are two ways to do this.</p>
<dl> 
<dt>1.</dt> 
<dd> <pre>    use Types::Standard qw(Str Int ArrayRef);
    fun foo(Str $label, ArrayRef[Int] $counts) {
        ...
    }
    </pre> <p>In this variant you simply put the name of a type in front of a parameter. The way this works is that &quot;Function::Parameters&quot; parses the type using a restrictive set of rules:</p> </dd>
</dl> <ul> <li>A <i>type</i> is a simplified expression that only uses &quot;(&quot;, &quot;)&quot;, &quot;|&quot;, &quot;&amp;&quot;, &quot;/&quot;, &quot;~&quot;, and simple types, except the first character cannot be &quot;(&quot; (see syntax #2 below). The relative operator precedence is as in Perl; see perlop.</li> <li>&quot;(&quot; &quot;)&quot; can be used for grouping, but have no effect otherwise.</li> <li>&quot;~&quot; (highest precedence) is a unary prefix operator meant for complementary types (as provided by Type::Tiny).</li> <li>&quot;/&quot; is a binary infix operator meant for alternative types (as provided by Type::Tiny).</li> <li>&quot;&amp;&quot; is a binary infix operator meant for intersection types (as provided by Type::Tiny).</li> <li>&quot;|&quot; (lowest precedence) is a binary infix operator meant for union types (as provided by basically everyone doing type constraints, including Moose (see &quot;TYPE UNIONS&quot; in Moose::Manual::Types and MooseX::Types) and Type::Tiny).</li> <li>A <i>simple type</i> is an identifier, optionally followed by a list of one or more types, separated by &quot;,&quot; (comma), enclosed in &quot;[&quot; &quot;]&quot; (square brackets).</li>
</ul> <p>&quot;Function::Parameters&quot; then resolves simple types by looking for functions of the same name in your current package. A type specification like &quot;Str | ArrayRef[Int]&quot; ends up running the Perl code &quot;Str() | ArrayRef([Int()])&quot; (at compile time, while the function definition is being processed). In other words, &quot;Function::Parameters&quot; doesn't support any types natively; it simply uses whatever is in scope.</p>
<p>You don't have to define these type constraints yourself; you can import them from a type library such as Types::Standard or MooseX::Types::Moose.</p>
<p>The only requirement is that the returned value (here referred to as $tc, for &quot;type constraint&quot;) is an object that provides &quot;$tc-&gt;check($value)&quot; and &quot;$tc-&gt;get_message($value)&quot; methods. &quot;check&quot; is called to determine whether a particular value is valid; it should return a true or false value. &quot;get_message&quot; is called on values that fail the &quot;check&quot; test; it should return a string that describes the error.</p>
<p>Type constraints can optionally support two additional features:</p>
<ul> <li>Coercion. If the &quot;$tc-&gt;has_coercion&quot; method exists and returns a true value, every incoming argument is automatically transformed by &quot;$value = $tc-&gt;coerce($value)&quot; before being type-checked.</li> <li>Inlining. If the &quot;$tc-&gt;can_be_inlined&quot; method exists and returns a true value, the call to &quot;$tc-&gt;check($value)&quot; is automatically replaced by the code returned (in string form) from &quot;$tc-&gt;inline_check('$value')&quot;. (For compatibility with Moose, if $tc has no &quot;inline_check&quot; method, &quot;$tc-&gt;_inline_check('$value')&quot; is used instead.)</li>
</ul> 
<dl> 
<dt>2.</dt> 
<dd> <pre>    my ($my_type, $some_other_type);
    BEGIN {
        $my_type = Some::Constraint::Class-&gt;new;
        $some_other_type = Some::Other::Class-&gt;new;
    }
    fun foo(($my_type) $label, ($some_other_type) $counts) {
        ...
    }
    </pre> <p>In this variant you enclose an arbitrary Perl expression in &quot;(&quot; &quot;)&quot; (parentheses) and put it in front of a parameter. This expression is evaluated at compile time and must return a type constraint object as described above. (If you use variables here, make sure they're defined at compile time.)</p> </dd>
</dl>
<p><i>Method modifiers</i></p>
<p>&quot;Function::Parameters&quot; has support for method modifiers as provided by Moo or Moose. They're not exported by default, so you have to say</p>

<pre>    use Function::Parameters qw(:modifiers);
</pre>
<p>to get them. This line gives you method modifiers <i>only</i>; &quot;fun&quot; and &quot;method&quot; are not defined. To get both the standard keywords and method modifiers, you can either write two &quot;use&quot; lines:</p>

<pre>    use Function::Parameters;
    use Function::Parameters qw(:modifiers);
</pre>
<p>or explicitly list the keywords you want:</p>

<pre>    use Function::Parameters qw(fun method :modifiers);
</pre>
<p>or add the &quot;:std&quot; import tag (which gives you the default import behavior):</p>

<pre>    use Function::Parameters qw(:std :modifiers);
</pre>
<p>This defines the following additional keywords: &quot;before&quot;, &quot;after&quot;, &quot;around&quot;, &quot;augment&quot;, &quot;override&quot;. These work mostly like &quot;method&quot;, but they don't install the function into your package themselves. Instead they invoke whatever &quot;before&quot;, &quot;after&quot;, &quot;around&quot;, &quot;augment&quot;, or &quot;override&quot; function (respectively) is in scope to do the job.</p>

<pre>    before foo($x, $y, $z) {
        ...
    }
</pre>
<p>works like</p>

<pre>    &amp;before('foo', method ($x, $y, $z) {
        ...
    });
</pre>
<p>&quot;after&quot;, &quot;augment&quot;, and &quot;override&quot; work the same way.</p>
<p>&quot;around&quot; is slightly different: Instead of shifting off the first element of @_ into $self (as &quot;method&quot; does), it shifts off <i>two</i> values:</p>

<pre>    around foo($x, $y, $z) {
        ...
    }
</pre>
<p>works like</p>

<pre>    &amp;around('foo', sub :method {
        my $orig = shift;
        my $self = shift;
        my ($x, $y, $z) = @_;
        ...
    });
</pre>
<p>(except you also get the usual &quot;Function::Parameters&quot; features such as checking the number of arguments, etc).</p>
<p>$orig and $self both count as invocants and you can override their names like this:</p>

<pre>    around foo($original, $object: $x, $y, $z) {
        # $original is a reference to the wrapped method;
        # $object is the object we're being called on
        ...
    }
</pre>
<p>If you use &quot;:&quot; to pick your own invocant names in the parameter list of &quot;around&quot;, you must specify exactly two variables.</p>
<p>These modifiers also differ from &quot;fun&quot; and &quot;method&quot; (and &quot;sub&quot;) in that they require a function name (there are no anonymous method modifiers) and they take effect at runtime, not compile time. When you say &quot;fun foo() {}&quot;, the &quot;foo&quot; function is defined right after the closing &quot;}&quot; of the function body is parsed. But with e.g. &quot;before foo() {}&quot;, the declaration becomes a normal function call (to the &quot;before&quot; function in the current package), which is performed at runtime.</p>
<p><i>Prototypes and attributes</i></p>
<p>You can specify attributes (see &quot;Subroutine Attributes&quot; in perlsub) for your functions using the usual syntax:</p>

<pre>    fun deref($x) :lvalue {
        ${$x}
    }
    my $silly;
    deref(\$silly) = 42;
</pre>
<p>To specify a prototype (see &quot;Prototypes&quot; in perlsub), use the &quot;prototype&quot; attribute:</p>

<pre>    fun mypush($aref, @values) :prototype(\@@) {
        push @{$aref}, @values;
    }
</pre>
<p><i>Introspection</i></p>
<p>The function &quot;Function::Parameters::info&quot; lets you introspect parameter lists at runtime. It is not exported, so you have to call it by its full name.</p>
<p>It takes a reference to a function and returns either &quot;undef&quot; (if it knows nothing about the function) or an object that describes the parameter list of the given function. See Function::Parameters::Info for details.</p> <h3>Customizing and extending</h3>
<p><i>Wrapping </i><i>&quot;Function::Parameters&quot;</i></p>
<p>Due to its nature as a lexical pragma, importing from &quot;Function::Parameters&quot; always affects the scope that is currently being compiled. If you want to write a wrapper module that enables &quot;Function::Parameters&quot; automatically, just call &quot;Function::Parameters-&gt;import&quot; from your own &quot;import&quot; method (and &quot;Function::Parameters-&gt;unimport&quot; from your &quot;unimport&quot;, as required).</p>
<p><i>Gory details of importing</i></p>
<p>At the lowest layer &quot;use Function::Parameters ...&quot; takes a list of one or more hash references. Each key is a keyword to be defined as specified by the corresponding value, which must be another hash reference containing configuration options.</p>

<pre>    use Function::Parameters
        {
            keyword_1 =&gt; { ... },
            keyword_2 =&gt; { ... },
        },
        {
            keyword_3 =&gt; { ... },
        };
</pre>
<p>If you don't specify a particular option, its default value is used. The available configuration options are:</p>
<dl> 
<dt>&quot;attributes&quot;</dt> 
<dd>(string) The attributes that every function declared with this keyword should have (in the form of source code, with a leading &quot;:&quot;). <p>Default: nothing</p> </dd> 
<dt>&quot;check_argument_count&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should check how many arguments they are called with. If false, omitting a required argument sets it to &quot;undef&quot; and excess arguments are silently ignored. If true, an exception is thrown if too few or too many arguments are passed. <p>Default: 1</p> </dd> 
<dt>&quot;check_argument_types&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should check the types of the arguments they are called with. If false, type constraints are parsed but silently ignored. If true, an exception is thrown if an argument fails a type check. <p>Default: 1</p> </dd> 
<dt>&quot;default_arguments&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should allow default arguments in their parameter list. If false, default arguments are a compile-time error. <p>Default: 1</p> </dd> 
<dt>&quot;install_sub&quot;</dt> 
<dd>(sub name or reference) If this is set, named functions declared with this keyword are not entered into the symbol table directly. Instead the subroutine specified here (by name or reference) is called with two arguments, the name of the function being declared and a reference to its body. <p>Default: nothing</p> </dd> 
<dt>&quot;invocant&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should allow explicitly specifying invocant(s) at the beginning of the parameter list (as in &quot;($invocant: ...)&quot; or &quot;($invocant1, $invocant2, $invocant3: ...)&quot;). <p>Default: 0</p> </dd> 
<dt>&quot;name&quot;</dt> 
<dd>(string) There are three possible values for this option. 'required' means functions declared with this keyword must have a name. 'prohibited' means specifying a name is not allowed. 'optional' means this keyword can be used for both named and anonymous functions. <p>Default: 'optional'</p> </dd> 
<dt>&quot;named_parameters&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should allow named parameters. If false, named parameters are a compile-time error. <p>Default: 1</p> </dd> 
<dt>&quot;reify_type&quot;</dt> 
<dd>(coderef or 'auto' or 'moose') The code reference used to resolve type constraints in functions declared with this keyword. It is called once for each type constraint that doesn't use the &quot;( EXPR )&quot; syntax, with one argument, the text of the type in the parameter list (e.g. 'ArrayRef[Int]'). The package the function declaration is in is available through &quot;caller&quot;. <p>The only requirement is that the returned value (here referred to as $tc, for &quot;type constraint&quot;) is an object that provides &quot;$tc-&gt;check($value)&quot; and &quot;$tc-&gt;get_message($value)&quot; methods. &quot;check&quot; is called to determine whether a particular value is valid; it should return a true or false value. &quot;get_message&quot; is called on values that fail the &quot;check&quot; test; it should return a string that describes the error.</p> <p>Type constraints can optionally support two additional features:</p> </dd>
</dl> <ul> <li>Coercion. If the &quot;$tc-&gt;has_coercion&quot; method exists and returns a true value, every incoming argument is automatically transformed by &quot;$value = $tc-&gt;coerce($value)&quot; before being type-checked.</li> <li>Inlining. If the &quot;$tc-&gt;can_be_inlined&quot; method exists and returns a true value, the call to &quot;$tc-&gt;check($value)&quot; is automatically replaced by the code returned (in string form) from &quot;$tc-&gt;inline_check('$value')&quot;. (For compatibility with Moose, if $tc has no &quot;inline_check&quot; method, &quot;$tc-&gt;_inline_check('$value')&quot; is used instead.)</li>
</ul> <p>Instead of a code reference you can also specify one of two strings.</p>
<p>'auto' stands for a built-in type reifier that treats identifiers as subroutine names, &quot;[&quot; &quot;]&quot; as an array reference, &quot;~&quot; as bitwise complement, &quot;/&quot; as division, &quot;&amp;&quot; as bitwise and, and &quot;|&quot; as bitwise or. In other words, it parses and executes type constraints (mostly) as if they had been Perl source code.</p>
<p>'moose' stands for a built-in type reifier that loads Moose::Util::TypeConstraints and just forwards to &quot;find_or_create_isa_type_constraint&quot;.</p>
<p>Default: 'auto'</p> <dl> 
<dt>&quot;runtime&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should be installed into the symbol table at runtime. If false, named functions are defined (or their &quot;install_sub&quot; is invoked if specified) immediately after their declaration is parsed (as with &quot;sub&quot;). If true, function declarations become normal statements that only take effect at runtime (similar to &quot;*foo = sub { ... };&quot; or &quot;$install_sub-&gt;('foo', sub { ... });&quot;, respectively). <p>Default: 0</p> </dd> 
<dt>&quot;shift&quot;</dt> 
<dd>(string or arrayref) In its simplest form, this is the name of a variable that acts as the default invocant (a required leading argument that is removed from @_) for all functions declared with this keyword (e.g. '$self' for methods). You can also set this to an array reference of strings, which lets you specify multiple default invocants, or even to an array reference of array references of the form &quot;[ $name, $type ]&quot; (where $name is the variable name and $type is a type constraint object), which lets you specify multiple default invocants with type constraints. <p>If you define any default invocants here and also allow individual declarations to override the default (with &quot;invocant =&gt; 1&quot;), the number of overridden invocants must match the default. For example, &quot;method&quot; has a default invocant of $self, so &quot;method foo($x, $y: $z)&quot; is invalid because it tries to define two invocants.</p> <p>Default: &quot;[]&quot; (meaning no invocants)</p> </dd> 
<dt>&quot;strict&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should do &quot;strict&quot; checks on their arguments. Currently setting this simply sets &quot;check_argument_count&quot; to the same value with no other effects. <p>Default: nothing</p> </dd> 
<dt>&quot;types&quot;</dt> 
<dd>(boolean) Whether functions declared with this keyword should allow type constraints in their parameter lists. If false, trying to use type constraints is a compile-time error. <p>Default: 1</p> </dd>
</dl>
<p>You can get the same effect as &quot;use Function::Parameters;&quot; by saying:</p>

<pre>    use Function::Parameters {
        fun =&gt; {
            # 'fun' uses default settings only
        },
        method =&gt; {
            attributes =&gt; ':method',
            shift      =&gt; '$self',
            invocant   =&gt; 1,
            # the rest is defaults
        },
    };
</pre>
<p><i>Configuration bundles</i></p>
<p>Because specifying all these configuration options from scratch each time is a lot of writing, &quot;Function::Parameters&quot; offers configuration bundles in the form of special strings. These strings can be used to replace a configuration hash completely or as the value of the &quot;defaults&quot; pseudo-option within a configuration hash. The latter lets you use the configuration bundle behind the string to provide defaults and tweak them with your own settings.</p>
<p>The following bundles are available:</p>
<dl> 
<dt>&quot;function_strict&quot;</dt> 
<dd>Equivalent to &quot;{}&quot;, i.e. all defaults.</dd> 
<dt>&quot;function_lax&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults =&gt; 'function_strict',
        strict   =&gt; 0,
    }
    </pre> <p>i.e. just like &quot;function_strict&quot; but with &quot;strict&quot; checks turned off.</p> </dd> 
<dt>&quot;function&quot;</dt> 
<dd>Equivalent to &quot;function_strict&quot;. This is what the default &quot;fun&quot; keyword actually uses. (In version 1 of this module, &quot;function&quot; was equivalent to &quot;function_lax&quot;.)</dd> 
<dt>&quot;method_strict&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults   =&gt; 'function_strict',
        attributes =&gt; ':method',
        shift      =&gt; '$self',
        invocant   =&gt; 1,
    }
    </pre> </dd> 
<dt>&quot;method_lax&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults =&gt; 'method_strict',
        strict   =&gt; 0,
    }
    </pre> <p>i.e. just like &quot;method_strict&quot; but with &quot;strict&quot; checks turned off.</p> </dd> 
<dt>&quot;method&quot;</dt> 
<dd>Equivalent to &quot;method_strict&quot;. This is what the default &quot;method&quot; keyword actually uses. (In version 1 of this module, &quot;method&quot; was equivalent to &quot;method_lax&quot;.)</dd> 
<dt>&quot;classmethod_strict&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults =&gt; 'method_strict',
        shift    =&gt; '$class',
    }
    </pre> <p>i.e. just like &quot;method_strict&quot; but the implicit first parameter is called $class, not $self.</p> </dd> 
<dt>&quot;classmethod_lax&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults =&gt; 'classmethod_strict',
        strict   =&gt; 0,
    }
    </pre> <p>i.e. just like &quot;classmethod_strict&quot; but with &quot;strict&quot; checks turned off.</p> </dd> 
<dt>&quot;classmethod&quot;</dt> 
<dd>Equivalent to &quot;classmethod_strict&quot;. This is currently not used anywhere within &quot;Function::Parameters&quot;.</dd> 
<dt>&quot;around&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults    =&gt; 'method',
        install_sub =&gt; 'around',
        shift       =&gt; ['$orig', '$self'],
        runtime     =&gt; 1,
        name        =&gt; 'required',
    }
    </pre> <p>i.e. just like &quot;method&quot; but with a custom installer ('around'), two implicit first parameters, only taking effect at runtime, and a method name is required.</p> </dd> 
<dt>&quot;before&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults    =&gt; 'method',
        install_sub =&gt; 'before',
        runtime     =&gt; 1,
        name        =&gt; 'required',
    }
    </pre> <p>i.e. just like &quot;method&quot; but with a custom installer ('before'), only taking effect at runtime, and a method name is required.</p> </dd> 
<dt>&quot;after&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults    =&gt; 'method',
        install_sub =&gt; 'after',
        runtime     =&gt; 1,
        name        =&gt; 'required',
    }
    </pre> <p>i.e. just like &quot;method&quot; but with a custom installer ('after'), only taking effect at runtime, and a method name is required.</p> </dd> 
<dt>&quot;augment&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults    =&gt; 'method',
        install_sub =&gt; 'augment',
        runtime     =&gt; 1,
        name        =&gt; 'required',
    }
    </pre> <p>i.e. just like &quot;method&quot; but with a custom installer ('augment'), only taking effect at runtime, and a method name is required.</p> </dd> 
<dt>&quot;override&quot;</dt> 
<dd>Equivalent to:  <pre>    {
        defaults    =&gt; 'method',
        install_sub =&gt; 'override',
        runtime     =&gt; 1,
        name        =&gt; 'required',
    }
    </pre> <p>i.e. just like &quot;method&quot; but with a custom installer ('override'), only taking effect at runtime, and a method name is required.</p> </dd>
</dl>
<p>You can get the same effect as &quot;use Function::Parameters;&quot; by saying:</p>

<pre>    use Function::Parameters {
        fun    =&gt; { defaults =&gt; 'function' },
        method =&gt; { defaults =&gt; 'method' },
    };
</pre>
<p>or:</p>

<pre>    use Function::Parameters {
        fun    =&gt; 'function',
        method =&gt; 'method',
    };
</pre>
<p><i>Import tags</i></p>
<p>In addition to hash references you can also use special strings in your import list. The following import tags are available:</p>
<dl> 
<dt>'fun'</dt> 
<dd>Equivalent to &quot;{ fun =&gt; 'function' }&quot;.</dd> 
<dt>'method'</dt> 
<dd>Equivalent to &quot;{ method =&gt; 'method' }&quot;.</dd> 
<dt>'classmethod'</dt> 
<dd>Equivalent to &quot;{ classmethod =&gt; 'classmethod' }&quot;.</dd> 
<dt>'before'</dt> 
<dd>Equivalent to &quot;{ before =&gt; 'before' }&quot;.</dd> 
<dt>'after'</dt> 
<dd>Equivalent to &quot;{ after =&gt; 'after' }&quot;.</dd> 
<dt>'around'</dt> 
<dd>Equivalent to &quot;{ around =&gt; 'around' }&quot;.</dd> 
<dt>'augment'</dt> 
<dd>Equivalent to &quot;{ augment =&gt; 'augment' }&quot;.</dd> 
<dt>'override'</dt> 
<dd>Equivalent to &quot;{ override =&gt; 'override' }&quot;.</dd> 
<dt>':strict'</dt> 
<dd>Equivalent to &quot;{ fun =&gt; 'function_strict', method =&gt; 'method_strict' }&quot; but that's just the default behavior anyway.</dd> 
<dt>':lax'</dt> 
<dd>Equivalent to &quot;{ fun =&gt; 'function_lax', method =&gt; 'method_lax' }&quot;, i.e. it provides &quot;fun&quot; and &quot;method&quot; keywords that define functions that don't check their arguments.</dd> 
<dt>':std'</dt> 
<dd>Equivalent to 'fun', 'method'. This is what's used by default:  <pre>    use Function::Parameters;
    </pre> <p>is the same as:</p>  <pre>    use Function::Parameters qw(:std);
    </pre> </dd> 
<dt>':modifiers'</dt> 
<dd>Equivalent to 'before', 'after', 'around', 'augment', 'override'.</dd>
</dl>
<p>For example, when you say</p>

<pre>    use Function::Parameters qw(:modifiers);
</pre>
<p>&quot;:modifiers&quot; is an import tag that expands to</p>

<pre>    use Function::Parameters qw(before after around augment override);
</pre>
<p>Each of those is another import tag. Stepping through the first one:</p>

<pre>    use Function::Parameters qw(before);
</pre>
<p>is equivalent to:</p>

<pre>    use Function::Parameters { before =&gt; 'before' };
</pre>
<p>This says to define the keyword &quot;before&quot; according to the configuration bundle &quot;before&quot;:</p>

<pre>    use Function::Parameters {
        before =&gt; {
            defaults    =&gt; 'method',
            install_sub =&gt; 'before',
            runtime     =&gt; 1,
            name        =&gt; 'required',
        },
    };
</pre>
<p>The &quot;defaults =&gt; 'method'&quot; part pulls in the contents of the 'method' configuration bundle (which is the same as 'method_strict'):</p>

<pre>    use Function::Parameters {
        before =&gt; {
            defaults    =&gt; 'function_strict',
            attributes  =&gt; ':method',
            shift       =&gt; '$self',
            invocant    =&gt; 1,
            install_sub =&gt; 'before',
            runtime     =&gt; 1,
            name        =&gt; 'required',
        },
    };
</pre>
<p>This in turn uses the 'function_strict' configuration bundle (which is empty because it consists of default values only):</p>

<pre>    use Function::Parameters {
        before =&gt; {
            attributes  =&gt; ':method',
            shift       =&gt; '$self',
            invocant    =&gt; 1,
            install_sub =&gt; 'before',
            runtime     =&gt; 1,
            name        =&gt; 'required',
        },
    };
</pre>
<p>But if we wanted to be completely explicit, we could write this as:</p>

<pre>    use Function::Parameters {
        before =&gt; {
            check_argument_count =&gt; 1,
            check_argument_types =&gt; 1,
            default_arguments    =&gt; 1,
            named_parameters     =&gt; 1,
            reify_type           =&gt; 'auto',
            types                =&gt; 1,
            attributes  =&gt; ':method',
            shift       =&gt; '$self',
            invocant    =&gt; 1,
            install_sub =&gt; 'before',
            runtime     =&gt; 1,
            name        =&gt; 'required',
        },
    };
</pre> <h3>Incompatibilites with version 1 of &quot;Function::Parameters&quot;</h3>
<ul> <li>Version 1 defaults to lax mode (no argument checks). To get the same behavior on both version 1 and version 2, explicitly write either &quot;use Function::Parameters qw(:strict);&quot; (the new default) or &quot;use Function::Parameters qw(:lax);&quot; (the old default). (Or write &quot;use Function::Parameters 2;&quot; to trigger an error if an older version of &quot;Function::Parameters&quot; is loaded.)</li> <li>Parameter lists used to be optional. The syntax &quot;fun foo { ... }&quot; would accept any number of arguments. This syntax has been removed; you now have to write &quot;fun foo(@) { ... }&quot; to accept (and ignore) all arguments. On the other hand, if you meant for the function to take no arguments, write &quot;fun foo() { ... }&quot;.</li> <li>There used to be a shorthand syntax for prototypes: Using :(...) (i.e. an attribute with an empty name) as the first attribute was equivalent to :prototype(...). This syntax has been removed.</li> <li>The default type reifier used to be hardcoded to use Moose (as in &quot;reify_type =&gt; 'moose'&quot;). This has been changed to use whatever type functions are in scope (&quot;reify_type =&gt; 'auto'&quot;).</li> <li>Type reifiers used to see the wrong package in &quot;caller&quot;. As a workaround the correct calling package used to be passed as a second argument. This problem has been fixed and the second argument has been removed. (Technically this is a core perl bug (GH #15597 &lt;https://github.com/Perl/perl5/issues/15597&gt;) that wasn't so much fixed as worked around in &quot;Function::Parameters&quot;.) <p>If you want your type reifier to be compatible with both versions, you can do this:</p>  <pre>    sub my_reifier {
        my ($type, $package) = @_;
        $package //= caller;
        ...
    }
    </pre> <p>Or using &quot;Function::Parameters&quot; itself:</p>  <pre>    fun my_reifier($type, $package = caller) {
        ...
    }
    </pre> </li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Function::Parameters: $^H{'Function::Parameters/config'} is not a reference; skipping: HASH(%s)</dt> 
<dd>Function::Parameters relies on being able to put references in &quot;%^H&quot; (the lexical compilation context) and pull them out again at compile time. You may see the warning above if what used to be a reference got turned into a plain string. In this case, Function::Parameters gives up and automatically disables itself, as if by &quot;no Function::Parameters;&quot;. <p>You can disable the warning in a given scope by saying &quot;no warnings 'Function::Parameters'&quot;; see warnings.</p> <p>Currently the only case I'm aware of where this happens with core perl is embedded code blocks in regexes that are compiled at runtime (in a scope where &quot;use re 'eval'&quot; is active):</p>  <pre>    use strict;
    use warnings;
    use Function::Parameters;
    use re 'eval';
    my $code = '(?{ print &quot;embedded code\n&quot;; })';
    my $regex = qr/$code/;
    </pre> <p>In my opinion, this is a bug in perl: GH #20950 &lt;https://github.com/Perl/perl5/issues/20950&gt;.</p> <p>This case used to be a hard error in versions 2.001005 and before of this module.</p> </dd>
</dl> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>After installing, you can find documentation for this module with the &quot;perldoc&quot; command.</p>

<pre>    perldoc Function::Parameters
</pre>
<p>You can also look for information at &lt;https://metacpan.org/pod/Function::Parameters&gt;.</p>
<p>To see a list of open bugs or report a new bug, visit &lt;https://codeberg.org/mauke/Function-Parameters/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Function::Parameters::Info, Moose, Moo, Type::Tiny</p> <h2>AUTHOR</h2>
<p>Lukas Mai, &quot;&lt;l.mai at web.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2010-2014, 2017, 2023 Lukas Mai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt; for more information.</p>
