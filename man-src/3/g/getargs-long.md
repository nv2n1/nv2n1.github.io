---
title: "Getargs::Long(3)"
name: "getargs-long"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getargs-long/"
description: "Getargs::Long – Named subroutine arguments, with optional type checking"
---

<p>Getargs::Long – Named subroutine arguments, with optional type checking</p> <h2>SYNOPSIS</h2>
<pre><code> use Getargs::Long;                     # case sensitive
 use Getargs::Long qw(ignorecase);      # case insensitive
 # Simple, args mandatory
 my ($val, $other) = getargs(@_, qw(val other));
 # Simple, args optional (in [] means optional)
 my ($val, $other) = getargs(@_, [qw(val other)]);
 # Simple with typechecking, args mandatory
 my ($val, $other) = getargs(@_, qw(val=Class::X other=ARRAY));
 # Simple with typechecking, args optional
 my ($val, $other) = getargs(@_, [qw(val=Class::X other=ARRAY)]);
 # Faster version, building dedicated argument parsing routine
 my ($val, $other) = cgetargs(@_, qw(val other));
 # Other cases, use full specs:
 my ($x, $y, $z, $a, $b, $c) = xgetargs(@_,
    # Non-mandatory, defaults to undef unless specified otherwise
    'x'     =&gt; ['i'],                   # integer, no default
    'y'     =&gt; ['ARRAY', ['a', 'b']],   # Has a default
    'z'     =&gt; [],                      # No typecheck, can be anything
    # Mandatory arguments
    'a'     =&gt; 'i',                     # integer (scalar)
    'b'     =&gt; 'TYPE',                  # TYPE or any heir of TYPE
    'c'     =&gt; undef,                   # unspecified type but mandatory
 );
 # Extract remaining unparsed args in @extra
 my ($val, $other, @extra) = getargs(@_, { -strict =&gt; 0 }, qw(val other));
 # Alter behaviour of the getargs() routines via switches in hashref
 my ($val, $other) = getargs(@_,
    {
        -strict         =&gt; 1,       # unknown switches are fatal
        -ignorecase     =&gt; 1,       # override package's global
        -inplace        =&gt; 1,       # edit @_ inplace: remove parsed args
        -extra          =&gt; 0,       # suppress return of extra arguments
    },
    qw(val other)
 );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Getargs::Long&quot; module allows usage of named parameters in function calls, along with optional argument type-checking. It provides an easy way to get at the parameters within the routine, and yields concise descriptions for the common cases of all-mandatory and all-optional parameter lists.</p>
<p>The validation of arguments can be done by a structure-driven routine <b>getargs()</b> which is fine for infrequently called routines (but should be slower), or via a dedicated routine created and compiled on the fly the fist time it is needed, by using the <b>cgetargs()</b> family (expected to be faster).</p>
<p>The &quot;Log::Agent&quot; module is used to report errors, which leaves to the application the choice of the final logging method: to a file, to STDERR, or to syslog.</p> <h2>EXAMPLES</h2>
<p>Before going through the interface specification, a little example will help illustrate both caller and callee sides. Let's write a routine that can be called as either:</p>

<pre> f(-x =&gt; 1, -y =&gt; 2, -z =&gt; 3);  # -switch form
 f(x =&gt; 1, y =&gt; 2, z =&gt; 3);     # concise form (- are optional)
 f(y =&gt; 1, x =&gt; 2);             # order changed, z may be omitted
</pre>
<p>Since we have an optional parameter <i>z</i> but mandatory <i>x</i> and <i>y</i>, we can't use the short form of <b>getargs()</b> and must therefore use <b>xgetargs()</b>:</p>

<pre> sub f {
     my ($x, $y ,$z) = xgetargs(@_,
         -x =&gt; 'i',             # mandatory, integer
         -y =&gt; 'i',             # mandatory, integer
         -z =&gt; ['i', 0],        # optional integer, defaults to 0
     );
     # code use $x, $y, $z
 }
</pre>
<p>That's quite simple and direct if you think of [] as &quot;optional&quot;. Note that we pass <b>xgetargs()</b> a <i>reference</i> to @_.</p>
<p>If we had all arguments mandatory and wished to nonethless benefit from the named specification at call time to avoid having the caller remember the exact parameter ordering, we could write:</p>

<pre> sub f {
     my ($x, $y ,$z) = getargs(@_, qw(x=i y=i z=i));
     # code of f
 }
</pre>
<p>Without parameter type checking, that would be even more concise. Besides, if f() is frequently called, it might be more efficient to build a routine dynamically to parse the arguments rather than letting <b>getargs()</b> parse the same data structures again and again:</p>

<pre> sub f {
     my ($x, $y ,$z) = cgetargs(@_, qw(x y z));    # 'c' for cached/compiled
     # code of f
 }
</pre>
<p>If you call f() with an improper argument, <b>logcroak()</b> will be called to issue an exception from the persepective of the caller, i.e. pointing to the place f() is called instead of within f() at the <b>getargs()</b> call, which would be rather useless.</p>
<p>Here are some more examples:</p>
<p>Example 1 -- All mandatory:</p>

<pre>   sub f {
       my ($port, $server) = getargs(@_,
           qw(port=i server=HTTP::Server));
   }
   f(-server =&gt; $server, port =&gt; 80);  # or -port, since - is optional
   f(port =&gt; 80, server =&gt; $server);
   f(server =&gt; $server);               # WRONG: missing mandatory -port
   f(server =&gt; 80, port =&gt; 80);        # WRONG: -server not an HTTP::Server
   f(server =&gt; undef, port =&gt; 80);     # WRONG: -server cannot be undef
</pre>
<p>Example 2 -- All optional</p>

<pre>   sub cmd {
       my ($a, $o) = getargs(@_, [qw(a o=s)]);
   }
   cmd();                      # OK
   cmd(-a =&gt; undef);           # OK -a accepts anything, even undef
   cmd(-a =&gt; 1, -o =&gt; &quot;..&quot;);   # OK
   cmd(-a =&gt; 1, -o =&gt; undef);  # WRONG: -o does not accept undef
   cmd(-x =&gt; 1);               # WRONG: -x is not a known argument name
</pre>
<p>Example 3 -- Mixed optional / mandatory</p>

<pre>   sub f {
       my ($x, $z) = xgetargs(@_,
           -x  =&gt; 'i',                 # -x mandatory integer
           -z  =&gt; ['n', -20.4],        # -z optional, defaults to -20.4
       );
   }
   f(x =&gt; 1, z =&gt; {});     # WRONG: z is not a numerical value
   f(z =&gt; 1, x =&gt; -2);     # OK
   f(-z =&gt; 1);             # WRONG: mandatory x is missing
   f(-z =&gt; undef);         # WRONG: z cannot be undef
</pre>
<p>Example 4 -- Parsing options</p>

<pre>   sub f {
       my ($x, $z) = xgetargs(@_,
           { -strict =&gt; 0, -ignorecase =&gt; 1 },
           -x  =&gt; 'i',                 # -x mandatory integer
           -z  =&gt; ['n', -20.4],        # -z optional, defaults to -20.4
       );
   }
   f(x =&gt; 1, foo =&gt; {});   # OK, -foo ignored since not strict
   f(-X =&gt; 1);             # OK, -X actually specifies -x with ignorecase
</pre> <h2>INTERFACE</h2>
<p>All the routines take a mandatory first argument, called <i>arglist</i>, which is the array containing the named arguments for the routine (i.e. a succession of <i>name</i> =&gt; <i>value</i> tuples). This array is implicitely passed as reference, and will usually be given as @_.</p>
<p>All the routines take an optional <i>options</i> argument which comes in the second place. It is an hash reference containing named options that alter the behaviour of the routine. More details given in the Options section.</p>
<p>All the routines return a list of the arguments in the order they are specified, each <i>slot</i> in the list being either the argument value, if present, or &quot;undef&quot; if missing (and not mandatory).</p> <h3>Simple Cases</h3>
<p>Simple cases are handled by <b>getargs()</b>: named arguments should either be <i>all mandatory</i> or <i>all optional</i>, and there is no provision for specifying a default value for optional parameters.</p>
<p>The <b>getargs()</b> routine and its cousin <b>cgetargs()</b> have two different interfaces, depending on whether the arguments are all mandatory or all optional. We'll only specify for <b>getargs()</b>, but the signature of <b>cgetargs()</b> is identical.</p>
<dl> 
<dt>getargs <i>arglist</i>, <i>options</i>, <i>arg_spec1</i>, <i>arg_spec2</i>, ...</dt> 
<dd>We'll be ignoring the <i>options</i> argument from our discussion. See the Options section for details. <p>All the routine formal arguments specified by <i>arg_spec1</i>, <i>arg_spec2</i>, etc... are mandatory. If <i>arg_spec1</i> is only a name, then it specifies a mandatory formal argument of that name, which can be of any type, even undef. If the name is followed by &quot;=type&quot; then &quot;type&quot; specifies the argument type: usually a reference type, unless 'i', 'n' or 's' is used for integer, natural and string scalars.</p> <p>Currently, types 'i', 'n' and 's' all mean the same thing: that the argument must be a scalar. A future implementation will probably ensure 'i' and 'n' hold integers and natural numbers respectively, 's' being the placeholder for anything else that is defined.</p> <p>For instance:</p>  <pre>    foo               expects mandatory &quot;foo&quot; of &quot;-foo&quot; argument (undef ok)
    foo=s             idem, and argument cannot be undef or reference
    foo=i             value of argument -foo must be an integer
    foo=My::Package   foo is a blessed object, inheriting from My::Package
    foo=ARRAY         foo is an ARRAY reference
    </pre> <p>The rule for determing whether &quot;foo=X&quot; means &quot;foo&quot; is a reference &quot;X&quot; or &quot;foo&quot; is an object whose class is an heir of &quot;X&quot; depends on the argument value at runtime: if it is an unblessed ref, strict reference equality is expected. If it is a blessed ref, type conformance is based on inheritance, as you would expect.</p> <p>Example:</p>  <pre>    sub f {
        my ($port, $server) = getargs(@_,
            qw(port=i server=HTTP::Server));
    }
    </pre> <p>Some calls:</p>  <pre>    f(-server =&gt; $server, port =&gt; 80);  # or -port, since - is optional
    f(port =&gt; 80, server =&gt; $server);
    f(server =&gt; $server);               # WRONG: missing mandatory -port
    f(server =&gt; 80, port =&gt; 80);        # WRONG: -server not an HTTP::Server
    f(server =&gt; undef, port =&gt; 80);     # WRONG: -server cannot be undef
    </pre> <p>By default, named argument processing is case-sensitive but there is an option to ignore case.</p> </dd> 
<dt>getargs <i>arglist</i>, <i>options</i>, <i>array_ref</i></dt> 
<dd>This form specifies that all the formal arguments specified in the <i>array_ref</i> are optional. Think of the '[' and ']' (which you'll probably use to supply the reference as a manifest constant) as syntactic markers for optional things. In the traditional Unix command line description, something like:  <pre>    cmd [-a] [-o file]
    </pre> <p>typically denotes that options &quot;-a&quot; and &quot;-o&quot; are optional, and that &quot;-o&quot; takes one argument, a file name. To specify the same things for routine arguments using <b>getargs()</b>:</p>  <pre>    sub cmd {
        my ($a, $o) = getargs(@_, [qw(a o=s)]);
    }
    </pre> <p>Here however, the &quot;-a&quot; argument can be anything: we're not specifying switches, we're specifying <i>named</i> arguments. Big difference.</p> <p>Some calls:</p>  <pre>    cmd();                      # OK
    cmd(-a =&gt; undef);           # OK -a accepts anything, even undef
    cmd(-a =&gt; 1, -o =&gt; &quot;..&quot;);   # OK
    cmd(-a =&gt; 1, -o =&gt; undef);  # WRONG: -o does not accept undef
    cmd(-x =&gt; 1);               # WRONG: -x is not a known argument name
    </pre> <p>It is important to note that there can only be tuples when using named arguments, which means that the routine is called with an <i>even</i> number of arguments. If you forget a &quot;,&quot; separator between arguments, <b>getargs()</b> will complain about an <i>odd</i> number of arguments (provided the resulting code still parses as valid Perl, naturally, or you'll never get a chance to reach the execution of <b>getargs()</b> anyway).</p> </dd> 
<dt>cgetargs <i>same args as getargs</i></dt> 
<dd>The <b>cgetargs()</b> routine behaves exactly as the <b>getargs()</b> routine: it takes the same arguments, returns the same list. The only difference is that the first time it is called, it builds a routine to process the arguments, and then calls it. <p>On subsequent calls to <b>cgetargs()</b> for the same routine, the cached argument parsing routine is re-used to analyze the arguments. For frequently called routines, this might be a win, even though Perl still needs to construct the argument list to <b>cgetargs()</b> and call it.</p> </dd> 
<dt>cxgetargs <i>same args as getargs</i></dt> 
<dd>Like <b>cgetargs()</b>, but with extended specifications allowing to specify defaults for non-mandatory arguments. Be careful: those defaults are deep-cloned and &quot;frozen&quot;, so to speak.</dd>
</dl> <h3>Complex Cases</h3>
<p>The <b>xgetargs()</b> routine and its cousin <b>cxgetargs()</b> (for the caching version) allow for a more verbose description of named parameters which allows specifying arguments that are mandatory or optional, and also give default values to optional arguments.</p>
<dl> 
<dt>xgetargs <i>arglist</i>, <i>options</i>, <i>name</i> =&gt; <i>type</i>, ...</dt> 
<dd>We'll be ignoring the <i>options</i> argument from our discussion. See Options for details. <p>There can be as many <i>name</i> =&gt; <i>type</i> tuples as necessary to describe all the formal arguments of the routine. The <i>name</i> refers to the argument name, and <i>type</i> specifies both the mandatory nature and the expected type. You may use <i>name</i> or <i>-name</i> to specify an argument called <i>name</i>, and the caller will also be able to spell it as he wishes. The <i>type</i> is encoded as follows:</p>  <pre>    &quot;i&quot;      mandatory integer (scalar)
    &quot;s&quot;      mandatory string (scalar)
    &quot;TYPE&quot;   mandatory ref of type TYPE, or heir of type TYPE
    undef    unspecified type, but mandatory argument
    [&quot;i&quot;]    optional integer
    [&quot;s&quot;]    optional string
    [&quot;TYPE&quot;] optional ref of type TYPE, or heir of type TYPE
    </pre> <p>For optional parameter, an optional second value may be inserted in the list to specify a default value. For instance, the tupple:</p>  <pre>    'y' =&gt; ['HASH', { a =&gt; 1, b =&gt; 2 }]
    </pre> <p>specifies an optional named argument <i>y</i>, which is expected to be a HASH reference, and whose default value is the hash given.</p> <p>You may specify an expression as default value instead of giving a manifest constant, but <b>BEWARE</b>: the <b>cxgetargs()</b> routine will take a snapshot of your expression when building its analyzing routine. It's of no consequence when using a manifest constant, but when using an expression, it will be evaluated <b>once</b> and the result of that evaluation will be taken as the manifest constant to use subsequently (and this does <b>not</b> mean the <b>same</b> reference will be returned, only the same topological structure as the one we evaluated during caching).</p> <p>Example:</p>  <pre>    sub f {
        my ($x, $z) = cxgetargs(@_,
            -x  =&gt; 'i',                 # -x mandatory integer
            -z  =&gt; ['n', -20.4],        # -z optional, defaults to -20.4
        );
    }
    f(x =&gt; 1, z =&gt; {});     # WRONG: z is not a numerical value
    f(z =&gt; 1, x =&gt; -2);     # OK
    f(-z =&gt; 1);             # WRONG: mandatory x is missing
    f(-z =&gt; undef);         # WRONG: z cannot be undef
    </pre> <p>Remember that we are dealing with named parameters for a routine call, not with option parsing. Therefore, we are always expecting an <i>even</i> number of arguments, and those arguments are tuples <i>name</i> =&gt; <i>value</i>.</p> </dd>
</dl> <h3>Options</h3>
<p>All the <b>getargs()</b> and <b>xgetargs()</b> routines take an optional hash reference as second argument. Keys in this hash define options that apply locally to the call. In the case of caching routines, e.g. <b>cxgetargs()</b>, the options are only considered the first time, when the analyzing routine is built, and are ignored on subsequent calls. Therefore, it is wise to use manifest constants when specifying options, or use the non-caching function family instead if your options need to be dynamically computed (please, don't do that).</p>
<p>Options given there must be spelled out with the leading &quot;-&quot; and are case sensitive. To enable an option, give a true value. For instance:</p>

<pre>    sub f {
        my ($x, $z) = cxgetargs(@_,
            { -strict =&gt; 0, -ignorecase =&gt; 1 },
            -x  =&gt; 'i',                 # -x mandatory integer
            -z  =&gt; ['n', -20.4],        # -z optional, defaults to -20.4
        );
    }
</pre>
<p>supplies two options, turning &quot;-ignorecase&quot; on and &quot;-strict&quot; off.</p>
<p>The available options are, in alphabetical order:</p>
<dl> 
<dt>-extra</dt> 
<dd>Whether to report extra unknown arguments at the end of the argument list. Example:  <pre>    my ($x, $y, @extra) = getargs(@_,
        { -extra =&gt; 1, -strict =&gt; 0 }, qw(x y));
    </pre> <p>Your setting is forced to false when &quot;-strict&quot; is true. The default value is the negation of the boolean &quot;-strict&quot; setting, which means the above can be rewritten as:</p>  <pre>    my ($x, $y, @extra) = getargs(@_, { -strict =&gt; 0 }, qw(x y));
    </pre> <p>which will implicitely set -extra to be true. This is usually what you want when not strict, i.e. get at the other parameters. Assuming we were writing the above for a function f(), calling:</p>  <pre>    f(-x =&gt; 1, -y =&gt; 2, -other =&gt; 5);
    </pre> <p>would set:</p>  <pre>    @extra = (-other =&gt; 5);
    </pre> <p>An alternative when you are not strict is to make use of the &quot;-inplace&quot; option to edit @_ inplace.</p> </dd> 
<dt>-ignorecase</dt> 
<dd>Turn case-insensitive named parameters. False by default. Actually, if not explicitely specified, the default setting depends on the way &quot;Getargs::Long&quot; was imported within the package scope. If you said:  <pre>    use Getargs::Long;
    </pre> <p>then the default is indeed to be case-sensitive. However, if you said:</p>  <pre>    use Getargs::Long qw(ignorecase);
    </pre> <p>then the default for the package scope is to be case-insensitive. You may still specify the &quot;-ignorecase&quot; option to force case sensitivity on a per-routine basis, although I would never do such a thing and stick to a uniform case sensitivity on a package basis.</p> </dd> 
<dt>-inplace</dt> 
<dd>Whether to edit the routine's argument list inplace, removing processed arguments as they are found and leaving unprocessed ones. False by default. <p>Your setting is forced to false when &quot;-strict&quot; is true, naturally, since an unknown argument is an error.</p> </dd> 
<dt>-strict</dt> 
<dd>Whether unknown named parameters are fatal. True by default. When &quot;-strict&quot; is true, the &quot;-inplace&quot; and &quot;-extra&quot; options you may specify are ignored and forced to false.</dd>
</dl> <h2>BUGS</h2>
<p>Currently, types 'i', 'n' and 's' all mean the same thing, but that will change. Don't take the current implementation's deficiency as an excuse for lamely specifying your scalar types.</p>
<p>You must be careful in this implementation to list options and variables in the very same order. Some day, I will probably add another routine to take arguments the way &quot;Getopt::Long&quot; does to cope with this ordering problem (but it forces to spell out variables twice -- once for declaration, and once for specifying a pointer to it).</p> <h2>RELATED MODULE</h2>
<p>See Params::Validate for another take at parameter validation. It is a completely independant module, developped by Dave Rolsky, which may also interest you. Its interface and purpose are different though.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See the file LICENSE in the distribution for details.</p> <h2>AUTHOR</h2>
<p>The original code (written before September 15, 2004) was written by Raphael Manfredi &lt;Raphael_Manfredi@pobox.com&gt;.</p>
<p>Maintenance of this module is now being done by David Coppit &lt;david@coppit.org&gt;.</p> <h2>SEE ALSO</h2>
<p>Log::Agent, Params::Validate</p>
