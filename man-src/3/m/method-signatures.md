---
title: "Method::Signatures(3)"
name: "method-signatures"
section: "3"
letter: "m"
url: "/docs/linux/man/3-method-signatures/"
description: "Method::Signatures – method and function declarations with signatures and no source filter"
---

<p>Method::Signatures – method and function declarations with signatures and no source filter</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Method::Signatures;
    method new (%args) {
        return bless {%args}, $self;
    }
    method get ($key) {
        return $self-&gt;{$key};
    }
    method set ($key, $val) {
        return $self-&gt;{$key} = $val;
    }
    # Can also get type checking if you like:
    method set (Str $key, Int $val) {
        return $self-&gt;{$key} = $val;        # now you know $val is always an integer
    }
    func hello($greeting, $place) {
        print "$greeting, $place!\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Provides two new keywords, &quot;func&quot; and &quot;method&quot;, so that you can write subroutines with signatures instead of having to spell out &quot;my $self = shift; my($thing) = @_&quot;</p>
<p>&quot;func&quot; is like &quot;sub&quot; but takes a signature where the prototype would normally go. This takes the place of &quot;my($foo, $bar) = @_&quot; and does a whole lot more.</p>
<p>&quot;method&quot; is like &quot;func&quot; but specifically for making methods. It will automatically provide the invocant as $self (by default). No more &quot;my $self = shift&quot;.</p>
<p>Also allows signatures, very similar to Perl 6 signatures.</p>
<p>Also does type checking, understanding all the types that Moose (or Mouse) would understand.</p>
<p>And it does all this with <b>no source filters</b>.</p> <h3>Signature syntax</h3>
<pre>    func echo($message) {
        print &quot;$message\n&quot;;
    }
</pre>
<p>is equivalent to:</p>

<pre>    sub echo {
        my($message) = @_;
        print &quot;$message\n&quot;;
    }
</pre>
<p>except the original line numbering is preserved and the arguments are checked to make sure they match the signature.</p>
<p>Similarly</p>

<pre>    method foo($bar, $baz) {
        $self-&gt;wibble($bar, $baz);
    }
</pre>
<p>is equivalent to:</p>

<pre>    sub foo {
        my $self = shift;
        my($bar, $baz) = @_;
        $self-&gt;wibble($bar, $baz);
    }
</pre>
<p>again with checks to make sure the arguments passed in match the signature.</p>
<p>The full signature syntax for each parameter is:</p>

<pre>          Int|Str  \:$param!  where $SM_EXPR  is ro  = $AS_EXPR  when $SM_EXPR
          \_____/  ^^\____/^  \____________/  \___/  \________/  \___________/
             |     ||   |  |        |           |        |           |
       Type_/      ||   |  |        |           |        |           |
       Aliased?___/ |   |  |        |           |        |           |
       Named?______/    |  |        |           |        |           |
       Parameter var___/   |        |           |        |           |
       Required?__________/         |           |        |           |
       Parameter constraint(s)_____/            |        |           |
       Parameter trait(s)______________________/         |           |
       Default value____________________________________/            |
       When default value should be applied_________________________/
</pre>
<p>Every component except the parameter name (with sigil) is optional.</p>
<p>$SM_EXPR is any expression that is valid as the RHS of a smartmatch, or else a raw block of code. See &quot;Value constraints&quot;.</p>
<p>$AS_EXPR is any expression that is valid as the RHS of an assignment operator. See &quot;Defaults&quot;.</p>
<p><i></i><i>@_</i><i></i></p>
<p>Other than removing $self, @_ is left intact. You are free to use @_ alongside the arguments provided by Method::Signatures.</p>
<p><i>Named parameters</i></p>
<p>Parameters can be passed in named, as a hash, using the &quot;:$arg&quot; syntax.</p>

<pre>    method foo(:$arg) {
        ...
    }
    $object-&gt;foo( arg =&gt; 42 );
</pre>
<p>Named parameters are optional by default.</p>
<p>Required positional parameters and named parameters can be mixed, but the named params must come last.</p>

<pre>    method foo( $a, $b, :$c )   # legal
</pre>
<p>Named parameters are passed in as a hash after all positional arguments.</p>

<pre>    method display( $text, :$justify = 'left', :$enchef = 0 ) {
        ...
    }
    # $text = &quot;Some stuff&quot;, $justify = &quot;right&quot;, $enchef = 0
    $obj-&gt;display( &quot;Some stuff&quot;, justify =&gt; &quot;right&quot; );
</pre>
<p>You cannot mix optional positional params with named params, as that leads to ambiguities.</p>

<pre>    method foo( $a, $b?, :$c )  # illegal
    # Is this $a = 'c', $b = 42 or $c = 42?
    $obj-&gt;foo( c =&gt; 42 );
</pre>
<p><i>Aliased references</i></p>
<p>A signature of &quot;\@arg&quot; will take an array reference but allow it to be used as @arg inside the method. @arg is an alias to the original reference. Any changes to @arg will affect the original reference.</p>

<pre>    package Stuff;
    method add_one(\@foo) {
        $_++ for @foo;
    }
    my @bar = (1,2,3);
    Stuff-&gt;add_one(\@bar);  # @bar is now (2,3,4)
</pre>
<p>This feature requires Data::Alias to be installed.</p>
<p><i>Invocant parameter</i></p>
<p>The method invocant (i.e. $self) can be changed as the first parameter on a per-method basis. Put a colon after it instead of a comma:</p>

<pre>    method foo($class:) {
        $class-&gt;bar;
    }
    method stuff($class: $arg, $another) {
        $class-&gt;things($arg, $another);
    }
</pre>
<p>&quot;method&quot; has an implied default invocant of $self:, though that is configurable by setting the invocant parameter on the &quot;use Method::Signatures&quot; line.</p>
<p>&quot;func&quot; has no invocant, as it is intended for creating subs that will not be invoked on an object.</p>
<p><i>Defaults</i></p>
<p>Each parameter can be given a default with the &quot;$arg = EXPR&quot; syntax. For example,</p>

<pre>    method add($this = 23, $that = 42) {
        return $this + $that;
    }
</pre>
<p>Almost any expression can be used as a default.</p>

<pre>    method silly(
        $num    = 42,
        $string = q[Hello, world!],
        $hash   = { this =&gt; 42, that =&gt; 23 },
        $code   = sub { $num + 4 },
        @nums   = (1,2,3),
    )
    {
        ...
    }
</pre>
<p>Normally, defaults will only be used if the argument is not passed in at all. Passing in &quot;undef&quot; will override the default. That means ...</p>

<pre>    Class-&gt;add();            # $this = 23, $that = 42
    Class-&gt;add(99);          # $this = 99, $that = 42
    Class-&gt;add(99, undef);   # $this = 99, $that = undef
</pre>
<p>However, you can specify additional conditions under which a default is also to be used, using a trailing &quot;when&quot;. For example:</p>

<pre>    # Use default if no argument passed
    method get_results($how_many = 1) {...}
    # Use default if no argument passed OR argument is undef
    method get_results($how_many = 1 when undef) {...}
    # Use default if no argument passed OR argument is empty string
    method get_results($how_many = 1 when &quot;&quot;) {...}
    # Use default if no argument passed OR argument is zero
    method get_results($how_many = 1 when 0) {...}
    # Use default if no argument passed OR argument is zero or less
    method get_results($how_many = 1 when sub{ $_[0] &lt;= 0 }) {...}
    # Use default if no argument passed OR argument is invalid
    method get_results($how_many = 1 when sub{ !valid($_[0]) }) {...}
</pre>
<p>In other words, if you include a &quot;when <i>value</i>&quot; after the default, the default is still used if the argument is missing, but is also used if the argument is provided but smart-matches the specified <i>value</i>.</p>
<p>Note that the final two examples above use anonymous subroutines to conform their complex tests to the requirements of the smartmatch operator. Because this is useful, but syntactically clumsy, there is also a short-cut for this behaviour. If the test after &quot;when&quot; consists of a block, the block is executed as the defaulting test, with the actual argument value aliased to $_ (just like in a &quot;grep&quot; block). So the final two examples above could also be written:</p>

<pre>    # Use default if no argument passed OR argument is zero or less
    method get_results($how_many = 1 when {$_ &lt;= 0}) {...}
    # Use default if no argument passed OR argument is invalid
    method get_results($how_many = 1 when {!valid($_)}) } {...}
</pre>
<p>The most commonly used form of &quot;when&quot; modifier is almost certainly &quot;when undef&quot;:</p>

<pre>    # Use default if no argument passed OR argument is undef
    method get_results($how_many = 1 when undef) {...}
</pre>
<p>which covers the common case where an uninitialized variable is passed as an argument, or where supplying an explicit undefined value is intended to indicate: &quot;use the default instead.&quot;</p>
<p>This usage is sufficiently common that a short-cut is provided: using the &quot;//=&quot; operator (instead of the regular assignment operator) to specify the default. Like so:</p>

<pre>    # Use default if no argument passed OR argument is undef
    method get_results($how_many //= 1) {...}
</pre>
<p>Earlier parameters may be used in later defaults.</p>

<pre>    method copy_cat($this, $that = $this) {
        return $that;
    }
</pre>
<p>Any variable that has a default is considered optional.</p>
<p><i>Type Constraints</i></p>
<p>Parameters can also be given type constraints. If they are, the value passed in will be validated against the type constraint provided. Types are provided by Any::Moose which will load Mouse if Moose is not already loaded.</p>
<p>Type constraints can be a type, a role or a class. Each will be checked in turn until one of them passes.</p>

<pre>    * First, is the $value of that type declared in Moose (or Mouse)?
    * Then, does the $value have that role?
        $value-&gt;DOES($type);
    * Finally, is the $value an object of that class?
        $value-&gt;isa($type);
</pre>
<p>The set of default types that are understood can be found in Mouse::Util::TypeConstraints (or Moose::Util::TypeConstraints; they are generally the same, but there may be small differences).</p>

<pre>    # avoid &quot;argument isn't numeric&quot; warnings
    method add(Int $this = 23, Int $that = 42) {
        return $this + $that;
    }
</pre>
<p>Mouse and Moose also understand some parameterized types; see their documentation for more details.</p>

<pre>    method add(Int $this = 23, Maybe[Int] $that) {
        # $this will definitely be defined
        # but $that might be undef
        return defined $that ? $this + $that : $this;
    }
</pre>
<p>You may also use disjunctions, which means that you are willing to accept a value of either type.</p>

<pre>    method add(Int $this = 23, Int|ArrayRef[Int] $that) {
        # $that could be a single number,
        # or a reference to an array of numbers
        use List::Util qw&lt;sum&gt;;
        my @ints = ($this);
        push @ints, ref $that ? @$that : $that;
        return sum(@ints);
    }
</pre>
<p>If the value does not validate against the type, a run-time exception is thrown.</p>

<pre>    # Error will be:
    # In call to Class::add : the 'this' parameter (&quot;cow&quot;) is not of type Int
    Class-&gt;add('cow', 'boy'); # make a cowboy!
</pre>
<p>You cannot declare the type of the invocant.</p>

<pre>    # this generates a compile-time error
    method new(ClassName $class:) {
        ...
    }
</pre>
<p><i>Value Constraints</i></p>
<p>In addition to a type, each parameter can also be specified with one or more additional constraints, using the &quot;$arg where CONSTRAINT&quot; syntax.</p>

<pre>    method set_name($name where qr{\S+ \s+ \S+}x) {
        ...
    }
    method set_rank($rank where \%STD_RANKS) {
        ...
    }
    method set_age(Int $age where [17..75] ) {
        ...
    }
    method set_rating($rating where { $_ &gt;= 0 } where { $_ &lt;= 100 } ) {
        ...
    }
    method set_serial_num(Int $snum where {valid_checksum($snum)} ) {
        ...
    }
</pre>
<p>The &quot;where&quot; keyword must appear immediately after the parameter name and before any trait or default.</p>
<p>Each &quot;where&quot; constraint is smartmatched against the value of the corresponding parameter, and an exception is thrown if the value does not satisfy the constraint.</p>
<p>Any of the normal smartmatch arguments (numbers, strings, regexes, undefs, hashrefs, arrayrefs, coderefs) can be used as a constraint.</p>
<p>In addition, the constraint can be specified as a raw block. This block can then refer to the parameter variable directly by name (as in the definition of &quot;set_serial_num()&quot; above), or else as $_ (as in the definition of &quot;set_rating()&quot;.</p>
<p>Unlike type constraints, value constraints are tested <i>after</i> any default values have been resolved, and in the same order as they were specified within the signature.</p>
<p><i>Placeholder parameters</i></p>
<p>A positional argument can be ignored by using a bare &quot;$&quot; sigil as its name.</p>

<pre>    method foo( $a, $, $c ) {
        ...
    }
</pre>
<p>The argument's value doesn't get stored in a variable, but the caller must still supply it. Value and type constraints can be applied to placeholders.</p>

<pre>    method bar( Int $ where { $_ &lt; 10 } ) {
        ...
    }
</pre>
<p><i>Parameter traits</i></p>
<p>Each parameter can be assigned a trait with the &quot;$arg is TRAIT&quot; syntax.</p>

<pre>    method stuff($this is ro) {
        ...
    }
</pre>
<p>Any unknown trait is ignored.</p>
<p>Most parameters have a default traits of &quot;is rw is copy&quot;.</p>
<dl> 
<dt><b>ro</b></dt> 
<dd>Read-only. Assigning or modifying the parameter is an error. This trait requires Const::Fast to be installed.</dd> 
<dt><b>rw</b></dt> 
<dd>Read-write. It's ok to read or write the parameter. <p>This is a default trait.</p> </dd> 
<dt><b>copy</b></dt> 
<dd>The parameter will be a copy of the argument (just like &quot;my $arg = shift&quot;). <p>This is a default trait except for the &quot;\@foo&quot; parameter (see &quot;Aliased references&quot;).</p> </dd> 
<dt><b>alias</b></dt> 
<dd>The parameter will be an alias of the argument. Any changes to the parameter will be reflected in the caller. This trait requires Data::Alias to be installed. <p>This is a default trait for the &quot;\@foo&quot; parameter (see &quot;Aliased references&quot;).</p> </dd>
</dl>
<p><i>Mixing value constraints, traits, and defaults</i></p>
<p>As explained in &quot;Signature syntax&quot;, there is a defined order when including multiple trailing aspects of a parameter:</p>
<ul> <li>Any value constraint must immediately follow the parameter name.</li> <li>Any trait must follow that.</li> <li>Any default must come last.</li>
</ul>
<p>For instance, to have a parameter which has all three aspects:</p>

<pre>    method echo($message where { length &lt;= 80 } is ro = &quot;what?&quot;) {
        return $message
    }
</pre>
<p>Think of &quot;$message where { length &lt;= 80 }&quot; as being the left-hand side of the trait, and &quot;$message where { length &lt;= 80 } is ro&quot; as being the left-hand side of the default assignment.</p>
<p><i>Slurpy parameters</i></p>
<p>A &quot;slurpy&quot; parameter is a list or hash parameter that &quot;slurps up&quot; all remaining arguments. Since any following parameters can't receive values, there can be only one slurpy parameter.</p>
<p>Slurpy parameters must come at the end of the signature and they must be positional.</p>
<p>Slurpy parameters are optional by default.</p>
<p><i>The &quot;yada yada&quot; marker</i></p>
<p>The restriction that slurpy parameters must be positional, and must appear at the end of the signature, means that they cannot be used in conjunction with named parameters.</p>
<p>This is frustrating, because there are many situations (in particular: during object initialization, or when creating a callback) where it is extremely handy to be able to ignore extra named arguments that don't correspond to any named parameter.</p>
<p>While it would be theoretically possible to allow a slurpy parameter to come after named parameters, the current implementation does not support this (see &quot;Slurpy parameter restrictions&quot;).</p>
<p>Instead, there is a special syntax (colloquially known as the &quot;yada yada&quot;) that tells a method or function to simply ignore any extra arguments that are passed to it:</p>

<pre>    # Expect name, age, gender, and simply ignore anything else
    method BUILD (:$name, :$age, :$gender, ...) {
        $self-&gt;{name}   = uc $name;
        $self-&gt;{age}    = min($age, 18);
        $self-&gt;{gender} = $gender // 'unspecified';
    }
    # Traverse tree with node-printing callback
    # (Callback only interested in nodes, ignores any other args passed to it)
    $tree-&gt;traverse( func($node, ...) { $node-&gt;print } );
</pre>
<p>The &quot;...&quot; may appear as a separate &quot;pseudo-parameter&quot; anywhere in the signature, but is normally placed at the very end. It has no other effect except to disable the usual &quot;die if extra arguments&quot; test that the module sets up within each method or function.</p>
<p>This means that a &quot;yada yada&quot; can also be used to ignore positional arguments (as the second example above indicates). So, instead of:</p>

<pre>    method verify ($min, $max, @etc) {
        return $min &lt;= $self-&gt;{val} &amp;&amp; $self-&gt;{val} &lt;= $max;
    }
</pre>
<p>you can just write:</p>

<pre>    method verify ($min, $max, ...) {
        return $min &lt;= $self-&gt;{val} &amp;&amp; $self-&gt;{val} &lt;= $max;
    }
</pre>
<p>This is also marginally more efficient, as it does not have to allocate, initialize, or deallocate the unused slurpy parameter @etc.</p>
<p>The bare &quot;@&quot; sigil is a synonym for &quot;...&quot;. A bare &quot;%&quot; sigil is also a synonym for &quot;...&quot;, but requires that there must be an even number of extra arguments, such as would be assigned to a hash.</p>
<p><i>Required and optional parameters</i></p>
<p>Parameters declared using &quot;$arg!&quot; are explicitly <i>required</i>. Parameters declared using &quot;$arg?&quot; are explicitly <i>optional</i>. These declarations override all other considerations.</p>
<p>A parameter is implicitly <i>optional</i> if it is a named parameter, has a default, or is slurpy. All other parameters are implicitly <i>required</i>.</p>

<pre>    # $greeting is optional because it is named
    method hello(:$greeting) { ... }
    # $greeting is required because it is positional
    method hello($greeting) { ... }
    # $greeting is optional because it has a default
    method hello($greeting = &quot;Gruezi&quot;) { ... }
    # $greeting is required because it is explicitly declared using !
    method hello(:$greeting!) { ... }
    # $greeting is required, even with the default, because it is
    # explicitly declared using !
    method hello(:$greeting! = &quot;Gruezi&quot;) { ... }
</pre>
<p><i>The </i><i>@_</i><i> signature</i></p>
<p>The @_ signature is a special case which only shifts $self. It leaves the rest of @_ alone. This way you can get $self but do the rest of the argument handling manually.</p>
<p>Note that a signature of &quot;(@_)&quot; is exactly equivalent to a signature of &quot;(...)&quot;. See &quot;The yada yada marker&quot;.</p>
<p><i>The empty signature</i></p>
<p>If a method is given the signature of &quot;()&quot; or no signature at all, it takes no arguments.</p> <h3>Anonymous Methods</h3>
<p>An anonymous method can be declared just like an anonymous sub.</p>

<pre>    my $method = method ($arg) {
        return $self-&gt;foo($arg);
    };
    $obj-&gt;$method(42);
</pre> <h3>Options</h3>
<p>Method::Signatures takes some options at `use` time of the form</p>

<pre>    use Method::Signatures { option =&gt; &quot;value&quot;, ... };
</pre>
<p><i>invocant</i></p>
<p>In some cases it is desirable for the invocant to be named something other than $self, and specifying it in the signature of every method is tedious and prone to human-error. When this option is set, methods that do not specify the invocant variable in their signatures will use the given variable name.</p>

<pre>    use Method::Signatures { invocant =&gt; '$app' };
    method main { $app-&gt;config; $app-&gt;run; $app-&gt;cleanup; }
</pre>
<p>Note that the leading sigil <i>must</i> be provided, and the value must be a single token that would be valid as a perl variable. Currently only scalar invocant variables are supported (eg, the sigil must be a &quot;$&quot;).</p>
<p>This option only affects the packages in which it is used. All others will continue to use $self as the default invocant variable.</p>
<p><i>compile_at_BEGIN</i></p>
<p>By default, named methods and funcs are evaluated at compile time, as if they were in a BEGIN block, just like normal Perl named subs. That means this will work:</p>

<pre>    echo(&quot;something&quot;);
    # This function is compiled first
    func echo($msg) { print $msg }
</pre>
<p>You can turn this off lexically by setting compile_at_BEGIN to a false value.</p>

<pre>    use Method::Signatures { compile_at_BEGIN =&gt; 0 };
</pre>
<p>compile_at_BEGIN currently causes some issues when used with Perl 5.8. See &quot;Earlier Perl versions&quot;.</p>
<p><i>debug</i></p>
<p>When true, turns on debugging messages about compiling methods and funcs. See DEBUGGING. The flag is currently global, but this may change.</p> <h3>Differences from Perl 6</h3>
<p>Method::Signatures is mostly a straight subset of Perl 6 signatures. The important differences...</p>
<p><i>Restrictions on named parameters</i></p>
<p>As noted above, there are more restrictions on named parameters than in Perl 6.</p>
<p><i>Named parameters are just hashes</i></p>
<p>Perl 5 lacks all the fancy named parameter syntax for the caller.</p>
<p><i>Parameters are copies.</i></p>
<p>In Perl 6, parameters are aliases. This makes sense in Perl 6 because Perl 6 is an &quot;everything is an object&quot; language. Perl 5 is not, so parameters are much more naturally passed as copies.</p>
<p>You can alias using the &quot;alias&quot; trait.</p>
<p><i>Can't use positional params as named params</i></p>
<p>Perl 6 allows you to use any parameter as a named parameter. Perl 5 lacks the named parameter disambiguating syntax so it is not allowed.</p>
<p><i>Addition of the </i><i>&quot;\@foo&quot;</i><i> reference alias prototype</i></p>
<p>In Perl 6, arrays and hashes don't get flattened, and their referencing syntax is much improved. Perl 5 has no such luxury, so Method::Signatures added a way to alias references to normal variables to make them easier to work with.</p>
<p><i>Addition of the </i><i>@_</i><i> prototype</i></p>
<p>Method::Signatures lets you punt and use @_ like in regular Perl 5.</p> <h2>PERFORMANCE</h2>
<p>There is no run-time performance penalty for using this module above what it normally costs to do argument handling.</p>
<p>There is also no run-time penalty for type-checking if you do not declare types. The run-time penalty if you do declare types should be very similar to using Mouse::Util::TypeConstraints (or Moose::Util::TypeConstraints) directly, and should be faster than using a module such as MooseX::Params::Validate. The magic of Any::Moose is used to give you the lightweight Mouse if you have not yet loaded Moose, or the full-bodied Moose if you have.</p>
<p>Type-checking modules are not loaded until run-time, so this is fine:</p>

<pre>    use Method::Signatures;
    use Moose;
    # you will still get Moose type checking
    # (assuming you declare one or more methods with types)
</pre> <h2>DEBUGGING</h2>
<p>One of the best ways to figure out what Method::Signatures is doing is to run your code through B::Deparse (run the code with -MO=Deparse).</p>
<p>Setting the &quot;METHOD_SIGNATURES_DEBUG&quot; environment variable will cause Method::Signatures to display debugging information when it is compiling signatures.</p> <h2>EXAMPLE</h2>
<p>Here's an example of a method which displays some text and takes some extra options.</p>

<pre>  use Method::Signatures;
  method display($text is ro, :$justify = &quot;left&quot;, :$fh = \*STDOUT) {
      ...
  }
  # $text = $stuff, $justify = &quot;left&quot; and $fh = \*STDOUT
  $obj-&gt;display($stuff);
  # $text = $stuff, $justify = &quot;left&quot; and $fh = \*STDERR
  $obj-&gt;display($stuff, fh =&gt; \*STDERR);
  # error, missing required $text argument
  $obj-&gt;display();
</pre>
<p>The <b>display()</b> method is equivalent to all this code.</p>

<pre>  sub display {
      my $self = shift;
      croak('display() missing required argument $text') unless @_ &gt; 0;
      const my $text = $_[0];
      my(%args) = @_[1 .. $#_];
      my $justify = exists $args{justify} ? $args{justify} : 'left';
      my $fh      = exists $args{fh}      ? $args{'fh'}    : \*STDOUT;
      ...
  }
</pre> <h2>EXPERIMENTING</h2>
<p>If you want to experiment with the prototype syntax, start with &quot;Method::Signatures::parse_func&quot;. It takes a method prototype and returns a string of Perl 5 code which will be placed at the beginning of that method.</p>
<p>If you would like to try to provide your own type checking, subclass Method::Signatures and either override &quot;type_check&quot; or &quot;inject_for_type_check&quot;. See &quot;EXTENDING&quot;, below.</p>
<p>This interface is experimental, unstable and will change between versions.</p> <h2>EXTENDING</h2>
<p>If you wish to subclass Method::Signatures, the following methods are good places to start.</p> <h3>too_many_args_error, named_param_error, required_arg, type_error, where_error</h3>
<p>These are class methods which report the various run-time errors (extra parameters, unknown named parameter, required parameter missing, parameter fails type check, and parameter fails where constraint respectively). Note that each one calls &quot;signature_error&quot;, which your versions should do as well.</p> <h3>signature_error</h3>
<p>This is a class method which calls &quot;signature_error_handler&quot; (see below) and reports the error as being from the caller's perspective. Most likely you will not need to override this. If you'd like to have Method::Signatures errors give full stack traces (similar to $Carp::Verbose), have a look at Carp::Always.</p> <h3>signature_error_handler</h3>
<p>By default, &quot;signature_error&quot; generates an error message and &quot;die&quot;s with that message. If you need to do something fancier with the generated error message, your subclass can define its own &quot;signature_error_handler&quot;. For example:</p>

<pre>    package My::Method::Signatures;
    use Moose;
    extends 'Method::Signatures';
    sub signature_error_handler {
        my ($class, $msg) = @_;
        die bless { message =&gt; $msg }, 'My::ExceptionClass';
    };
</pre> <h3>type_check</h3>
<p>This is a class method which is called to verify that parameters have the proper type. If you want to change the way that Method::Signatures does its type checking, this is most likely what you want to override. It calls &quot;type_error&quot; (see above).</p> <h3>inject_for_type_check</h3>
<p>This is the object method that actually inserts the call to &quot;type_check&quot; into your Perl code. Most likely you will not need to override this, but if you wanted different parameters passed into &quot;type_check&quot;, this would be the place to do it.</p> <h2>BUGS, CAVEATS and NOTES</h2>
<p>Please report bugs and leave feedback at &lt;bug-Method-Signatures&gt; at &lt;rt.cpan.org&gt;. Or use the web interface at &lt;http://rt.cpan.org&gt;. Report early, report often.</p> <h3>One liners</h3>
<p>If you want to write &quot;use Method::Signatures&quot; in a one-liner, do a &quot;-MMethod::Signatures&quot; first. This is due to a bug/limitation in Devel::Declare.</p> <h3>Close parends in quotes or comments</h3>
<p>Because of the way Devel::Declare parses things, an unbalanced close parend inside a quote or comment could throw off the signature parsing. For instance:</p>

<pre>    func foo (
        $foo,       # $foo might contain )
        $bar
    )
</pre>
<p>is going to produce a syntax error, because the parend inside the comment is perceived as the end of the signature. On the other hand, this:</p>

<pre>    func foo (
        $foo,       # (this is the $foo parend)
        $bar
    )
</pre>
<p>is fine, because the parends in the comments are balanced.</p>
<p>If you absolutely can't avoid an unbalanced close parend, such as in the following signature:</p>

<pre>    func foo ( $foo, $bar = &quot;)&quot; )       # this won't parse correctly
</pre>
<p>you can always use a backslash to tell the parser that that close parend doesn't indicate the end of the signature:</p>

<pre>    func foo ( $foo, $bar = &quot;\)&quot; )      # this is fine
</pre>
<p>This even works in single quotes:</p>

<pre>    func foo ( $foo, $bar = '\)' )      # default is ')', *not* '\)'!
</pre>
<p>although we don't recomment that form, as it may be surprising to readers of your code.</p> <h3>No source filter</h3>
<p>While this module does rely on the black magic of Devel::Declare to access Perl's own parser, it does not depend on a source filter. As such, it doesn't try to parse and rewrite your source code and there should be no weird side effects.</p>
<p>Devel::Declare only affects compilation. After that, it's a normal subroutine. As such, for all that hairy magic, this module is surprisingly stable.</p> <h3>Earlier Perl versions</h3>
<p>The most noticeable is if an error occurs at compile time, such as a strict error, perl might not notice until it tries to compile something else via an &quot;eval&quot; or &quot;require&quot; at which point perl will appear to fail where there is no reason to fail.</p>
<p>We recommend you use the &quot;compile_at_BEGIN&quot; flag to turn off compile-time parsing.</p>
<p>You can't use any feature that requires a smartmatch expression (i.e. conditional &quot;Defaults&quot; and &quot;Value Constraints&quot;) in Perl 5.8.</p>
<p>Method::Signatures cannot be used with Perl versions prior to 5.8 because Devel::Declare does not work with those earlier versions.</p> <h3>What about class methods?</h3>
<p>Right now there's nothing special about class methods. Just use $class as your invocant like the normal Perl 5 convention.</p>
<p>There may be special syntax to separate class from object methods in the future.</p> <h3>What about the return value?</h3>
<p>Currently there is no support for declaring the type of the return value.</p> <h3>How does this relate to Perl's built-in prototypes?</h3>
<p>It doesn't. Perl prototypes are a rather different beastie from subroutine signatures. They don't work on methods anyway.</p>
<p>A syntax for function prototypes is being considered.</p>

<pre>    func($foo, $bar?) is proto($;$)
</pre> <h3>Error checking</h3>
<p>Here's some additional checks I would like to add, mostly to avoid ambiguous or non-sense situations.</p>
<p>* If one positional param is optional, everything to the right must be optional</p>

<pre>    method foo($a, $b?, $c?)  # legal
    method bar($a, $b?, $c)   # illegal, ambiguous
</pre>
<p>Does &quot;-&gt;bar(1,2)&quot; mean $a = 1 and $b = 2 or $a = 1, $c = 3?</p>
<p>* Positionals are resolved before named params. They have precedence.</p> <h3>Slurpy parameter restrictions</h3>
<p>Slurpy parameters are currently more restricted than they need to be. It is possible to work out a slurpy parameter in the middle, or a named slurpy parameter. However, there's lots of edge cases and possible nonsense configurations. Until that's worked out, we've left it restricted.</p> <h3>What about...</h3>
<p>Method traits are in the pondering stage.</p>
<p>An API to query a method's signature is in the pondering stage.</p>
<p>Now that we have method signatures, multi-methods are a distinct possibility.</p>
<p>Applying traits to all parameters as a short-hand?</p>

<pre>    # Equivalent?
    method foo($a is ro, $b is ro, $c is ro)
    method foo($a, $b, $c) is ro
</pre>
<p>Role::Basic roles are currently not recognized by the type system.</p>
<p>A &quot;go really fast&quot; switch. Turn off all runtime checks that might bite into performance.</p>
<p>Method traits.</p>

<pre>    method add($left, $right) is predictable   # declarative
    method add($left, $right) is cached        # procedural
                                               # (and Perl 6 compatible)
</pre> <h2>THANKS</h2>
<p>Most of this module is based on or copied from hard work done by many other people.</p>
<p>All the really scary parts are copied from or rely on Matt Trout's, Florian Ragwitz's and Rhesa Rozendaal's Devel::Declare work.</p>
<p>The prototype syntax is a slight adaptation of all the excellent work the Perl 6 folks have already done.</p>
<p>The type checking and method modifier work was supplied by Buddy Burden (barefootcoder). Thanks to this, you can now use Method::Signatures (or, more properly, Method::Signatures::Modifiers) instead of MooseX::Method::Signatures, which fixes many of the problems commonly attributed to MooseX::Declare.</p>
<p>Value constraints and default conditions (i.e. &quot;where&quot; and &quot;when&quot;) were added by Damian Conway, who also rewrote some of the signature parsing to make it more robust and more extensible.</p>
<p>Also thanks to Matthijs van Duin for his awesome Data::Alias which makes the &quot;\@foo&quot; signature work perfectly and Sub::Name which makes the subroutine names come out right in <b>caller()</b>.</p>
<p>And thanks to Florian Ragwitz for his parallel MooseX::Method::Signatures module from which I borrow ideas and code.</p> <h2>LICENSE</h2>
<p>The original code was taken from Matt S. Trout's tests for Devel::Declare.</p>
<p>Copyright 2007-2012 by Michael G Schwern &lt;schwern@pobox.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://www.perl.com/perl/misc/Artistic.html</i></p> <h2>SEE ALSO</h2>
<p>MooseX::Method::Signatures for an alternative implementation.</p>
<p>Perl6::Signature for a more complete implementation of Perl 6 signatures.</p>
<p>Method::Signatures::Simple for a more basic version of what Method::Signatures provides.</p>
<p>Function::Parameters for a subset of Method::Signature's features without using Devel::Declare.</p>
<p>signatures for &quot;sub&quot; with signatures.</p>
<p>Perl 6 subroutine parameters and arguments - &lt;http://perlcabal.org/syn/S06.html#Parameters_and_arguments&gt;</p>
<p>Moose::Util::TypeConstraints or Mouse::Util::TypeConstraints for further details on how the type-checking works.</p>
