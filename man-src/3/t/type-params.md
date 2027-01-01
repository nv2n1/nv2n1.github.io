---
title: "Type::Params(3)"
name: "type-params"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-params/"
description: "Type::Params – sub signature validation using Type::Tiny type constraints and coercions"
---

<p>Type::Params – sub signature validation using Type::Tiny type constraints and coercions</p> <h2>SYNOPSIS</h2>
<pre><code> use v5.36;
 use builtin qw( true false );
 
 package Horse {
   use Moo;
   use Types::Standard qw( Object );
   use Type::Params -sigs;
   use namespace::autoclean;
   
   ...;   # define attributes, etc
   
   signature_for add_child =&gt; (
     method     =&gt; true,
     positional =&gt; [ Object ],
   );
   
   sub add_child ( $self, $child ) {
     push $self-&gt;children-&gt;@*, $child;
     return $self;
   }
 }
 
 package main;
 
 my $boldruler = Horse-&gt;new;
 
 $boldruler-&gt;add_child( Horse-&gt;new );
 
 $boldruler-&gt;add_child( 123 );   # dies (123 is not an Object!)</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This documents the details of the Type::Params package. Type::Tiny::Manual is a better starting place if you're new.</p>
<p>Type::Params uses Type::Tiny constraints to validate the parameters to a sub. It takes the slightly unorthodox approach of separating validation into two stages:</p>
<dl> 
<dt>1.</dt> 
<dd>Compiling the parameter specification into a coderef; then</dd> 
<dt>2.</dt> 
<dd>Using the coderef to validate parameters.</dd>
</dl>
<p>The first stage is slow (it might take a couple of milliseconds), but only needs to be done the first time the sub is called. The second stage is fast; according to my benchmarks faster even than the XS version of Params::Validate.</p>
<p>With the modern API, you rarely need to worry about the two stages being internally separate.</p>
<p>Note that most of the examples in this documentation use modern Perl features such as subroutine signatures, postfix dereferencing, and the &quot;true&quot; and &quot;false&quot; keywords from builtin. On Perl version 5.36+, you can enable all of these features using:</p>

<pre> use v5.36;
 use experimental 'builtin';
 use builtin 'true', 'false';
</pre>
<p>Type::Params does support older versions of Perl (as old as 5.8), but you may need to adjust the syntax for some examples.</p> <h2>MODERN API</h2>
<p>The modern API can be exported using:</p>

<pre> use Type::Params -sigs;
</pre>
<p>Or:</p>

<pre> use Type::Params -v2;
</pre>
<p>Or by requesting functions by name:</p>

<pre> use Type::Params qw( signature signature_for );
</pre>
<p>Two optional shortcuts can be exported:</p>

<pre> use Type::Params qw( signature_for_func signature_for_method );
</pre>
<p>Or:</p>

<pre> use Type::Params -sigplus;
</pre> <h3>&quot;signature_for $function_name =&gt; ( %spec )&quot;</h3>
<p>Wraps an existing function in additional code that implements all aspects of the subroutine's signature, including unpacking arguments from @_, applying default values, coercing, and validating values.</p>
<p>&quot;signature_for( \@functions, %opts )&quot; is a useful shortcut if you have multiple functions with the same signature.</p>

<pre> signature_for [ 'add_nums', 'subtract_nums' ] =&gt; (
   positional =&gt; [ Num, Num ],
 );
</pre>
<p>Although normally used in void context, &quot;signature_for&quot; does return a value.</p>

<pre> my $meta = signature_for add_nums =&gt; (
   positional =&gt; [ Num, Num ],
 );
 
 sub add_nums ( $x, $y ) {
   return $x + $y;
 }
</pre>
<p>Or when used with multiple functions:</p>

<pre> my @metas = signature_for [ 'add_nums', 'subtract_nums' ] =&gt; (...);
</pre>
<p>This is a blessed Type::Params::Signature object which provides some introspection possibilities. Inspecting &quot;$meta-&gt;coderef-&gt;code&quot; can be useful to see what the signature is doing internally.</p>
<p><i>Signature Specification Options</i></p>
<p>The signature specification is a hash which must contain either a &quot;positional&quot;, &quot;named&quot;, or &quot;multiple&quot; key indicating whether your function takes positional parameters, named parameters, or supports multiple calling conventions, but may also include other options.</p>
<p>&quot;positional&quot; <b>ArrayRef</b></p>
<p>This is conceptually a list of type constraints, one for each positional parameter. For example, a signature for a function which accepts two integers:</p>

<pre> signature_for myfunc =&gt; ( positional =&gt; [ Int, Int ] );
</pre>
<p>However, each type constraint is optionally followed by a hashref of options which affect that parameter. For example:</p>

<pre> signature_for myfunc =&gt; ( positional =&gt; [
   Int, { default =&gt; 40 },
   Int, { default =&gt;  2 },
 ] );
</pre>
<p>Type constraints can instead be given as strings, which will be looked up using &quot;dwim_type&quot; from Type::Utils.</p>

<pre> signature_for myfunc =&gt; ( positional =&gt; [
   'Int', { default =&gt; 40 },
   'Int', { default =&gt;  2 },
 ] );
</pre>
<p>See the section below for more information on parameter options.</p>
<p>Optional parameters must follow required parameters, and can be specified using either the <b>Optional</b> parameterizable type constraint, the &quot;optional&quot; parameter option, or by providing a default.</p>

<pre> # All three parameters are effectively optional.
 signature_for myfunc =&gt; ( positional =&gt; [
   Optional[Int],
   Int, { optional =&gt; true },
   Int, { default  =&gt; 42 },
 ] );
</pre>
<p>A single slurpy parameter may be provided at the end, using the <b>Slurpy</b> parameterizable type constraint, or the &quot;slurpy&quot; parameter option:</p>

<pre> signature_for myfunc =&gt; ( positional =&gt; [
   Int,
   Slurpy[ ArrayRef[Int] ],
 ] );
 signature_for myfunc =&gt; ( positional =&gt; [
   Int,
   ArrayRef[Int], { slurpy =&gt; true },
 ] );
</pre>
<p>The &quot;positional&quot; option can also be abbreviated to &quot;pos&quot;.</p>
<p>So &quot;signature_for myfunc =&gt; ( pos =&gt; [...] )&quot; can be used instead of the longer &quot;signature_for myfunc =&gt; ( positional =&gt; [...] )&quot;.</p>

<pre> signature_for add_numbers =&gt; ( pos =&gt; [ Num, Num ] );
 
 sub add_numbers ( $num1, $num2 ) {
   return $num1 + $num2;
 }
 
 say add_numbers( 2, 3 );   # says 5
</pre>
<p>&quot;named&quot; <b>ArrayRef</b></p>
<p>This is conceptually a list of pairs of names and type constraints, one name+type pair for each named parameter. For example, a signature for a function which accepts two integers:</p>

<pre> signature_for myfunc =&gt; ( named =&gt; [ foo =&gt; Int, bar =&gt; Int ] )
</pre>
<p>However, each type constraint is optionally followed by a hashref of options which affect that parameter. For example:</p>

<pre> signature_for myfunc =&gt; ( named =&gt; [
   foo =&gt; Int, { default =&gt; 40 },
   bar =&gt; Int, { default =&gt;  2 },
 ] );
</pre>
<p>Type constraints can instead be given as strings, which will be looked up using &quot;dwim_type&quot; from Type::Utils.</p>

<pre> signature_for myfunc =&gt; ( named =&gt; [
   foo =&gt; 'Int', { default =&gt; 40 },
   bar =&gt; 'Int', { default =&gt;  2 },
 ] );
</pre>
<p>Optional and slurpy parameters are allowed, but unlike positional parameters, they do not need to be at the end.</p>
<p>See the section below for more information on parameter options.</p>
<p>If a signature uses named parameters, the values are supplied to the function as a single parameter object:</p>

<pre> signature_for add_numbers =&gt; ( named =&gt; [ num1 =&gt; Num, num2 =&gt; Num ] );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;num1 + $arg-&gt;num2;
 }
 
 say add_numbers(   num1 =&gt; 2, num2 =&gt; 3   );   # says 5
 say add_numbers( { num1 =&gt; 2, num2 =&gt; 3 } );   # also says 5
</pre>
<p>Since Type::Params 2.009_000 the $arg object has methods called &quot;__TO_LIST__&quot;, &quot;__TO_ARRAYREF__&quot;, and &quot;__TO_HASHREF__&quot;.</p>

<pre> signature_for add_numbers =&gt; ( named =&gt; [ num1 =&gt; Num, num2 =&gt; Num ] );
 sub add_numbers ( $arg ) {
   my ( $num1, $num2 ) = $arg-&gt;__TO_LIST__;
   return $num1 + $num2;
 }
 signature_for add_numbers =&gt; ( named =&gt; [ num1 =&gt; Num, num2 =&gt; Num ] );
 sub add_numbers ( $arg ) {
   my $nums = $arg-&gt;__TO_ARRAYREF__;
   return $nums-&gt;[0] + $nums-&gt;[1];
 }
 signature_for add_numbers =&gt; ( named =&gt; [ num1 =&gt; Num, num2 =&gt; Num ] );
 sub add_numbers ( $arg ) {
   my $nums = $arg-&gt;__TO_HASHREF__;
   return $nums-&gt;{num1} + $nums-&gt;{num2};
 }
</pre>
<p>Each of these can be given an optional arrayref indicating which fields to return.</p>

<pre> signature_for add_numbers =&gt; ( named =&gt; [ num1 =&gt; Num, num2 =&gt; Num ] );
 sub add_numbers ( $arg ) {
   my ( $num2, $num1 ) = $arg-&gt;__TO_LIST__( [ qw/ num2 num1 / ] );
   return $num1 + $num2;
 }
</pre>
<p>The arrayref accepts aliases (see &quot;alias&quot;) but methods may throw an exception if the arrayref contains unknown field names. (See &quot;strictness&quot; to control whether an exception is thrown.)</p>
<p>These methods start and end with double underscores to reduce the chance that they'll conflict with the name of a named parameter, however they are considered part of the public, supported API.</p>
<p>The object overloads &quot;@{}&quot; to call &quot;__TO_ARRAYREF__&quot;.</p>
<p>&quot;named_to_list&quot; <b>ArrayRef|Bool</b></p>
<p>The &quot;named_to_list&quot; option is ignored for signatures using positional parameters, but for signatures using named parameters, allows them to be supplied to the function as a list of values instead of as a single object:</p>

<pre> signature_for add_numbers =&gt; (
   named         =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   named_to_list =&gt; true,
 );
 
 sub add_numbers ( $num1, $num2 ) {
   return $num1 + $num2;
 }
 
 say add_numbers(   num1 =&gt; 2, num2 =&gt; 3   );   # says 5
 say add_numbers( { num1 =&gt; 2, num2 =&gt; 3 } );   # also says 5
</pre>
<p>You can think of &quot;add_numbers&quot; above as a function which takes named parameters from the outside, but receives positional parameters on the inside.</p>
<p>You can use an arrayref to control the order in which the parameters will be supplied. (By default they are returned in the order in which they were defined.)</p>

<pre> signature_for add_numbers =&gt; (
   named         =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   named_to_list =&gt; [ qw( num2 num1 ) ],
 );
 
 sub add_numbers ( $num2, $num1 ) {
   return $num1 + $num2;
 }
 
 say add_numbers(   num1 =&gt; 2, num2 =&gt; 3   );   # says 5
 say add_numbers( { num1 =&gt; 2, num2 =&gt; 3 } );   # also says 5
</pre>
<p>&quot;list_to_named&quot; <b>Bool</b></p>
<p>For a function that accepts named parameters, allows them to alternatively be supplied as a list in a hopefully do-what-you-mean manner.</p>

<pre> signature_for add_numbers =&gt; (
   named         =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   list_to_named =&gt; true,
 );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;num1 + $arg-&gt;num2;
 }
 
 say add_numbers( num1 =&gt; 5, num2 =&gt; 10 );      # says 15
 say add_numbers( { num1 =&gt; 5, num2 =&gt; 10 } );  # also says 15
 say add_numbers( 5, num2 =&gt; 10 );              # says 15 yet again
 say add_numbers( 5, { num2 =&gt; 10 } );          # guess what? says 15
 say add_numbers( 10, num1 =&gt; 5 );              # 14. just kidding! 15
 say add_numbers( 10, { num1 =&gt; 5 } );          # another 15
 say add_numbers( 5, 10 );                      # surprise, it says 15
 
 # BAD: list_to_named argument cannot be at the end.
 say add_numbers( { num1 =&gt; 5 }, 10 );
 
 # BAD: list_to_named argument duplicated.
 say add_numbers( 5, 10, { num1 =&gt; 5 } );
</pre>
<p>Where a hash or hashref of named parameters are expected, any parameter which doesn't look like it fits that pattern will be treated as a &quot;sneaky&quot; positional parameter, and will be tried the first time a named parameter seems to be missing.</p>
<p>This feature is normally only applied to required parameters. It can be manually controlled on a per-parameter basis using the &quot;in_list&quot; option.</p>
<p>Type::Params attempts to be intelligent at figuring out what order the sneaky positional parameters were given in.</p>

<pre> signature_for add_to_ref =&gt; (
   named         =&gt; [ ref =&gt; ScalarRef[Num], add =&gt; Num ],
   list_to_named =&gt; true,
 );
 
 sub add_to_ref ( $arg ) {
   $arg-&gt;ref-&gt;$* += $arg-&gt;num;
 }
 
 my $sum = 0;
 add_to_ref( ref =&gt; \$sum, add =&gt; 1 );
 add_to_ref( \$sum, add =&gt; 2 );
 add_to_ref( \$sum, 3 );
 add_to_ref( 4, \$sum );
 add_to_ref( 5, sum =&gt; \$sum );
 add_to_ref( add =&gt; 5, sum =&gt; \$sum );
 say $sum; # 21
</pre>
<p>This approach is somewhat slower, but has the potential for very do-what-I-mean functions.</p>
<p>Note that &quot;list_to_named&quot; and &quot;named_to_list&quot; can both be used in the same signature as their meanings are not contradictory.</p>

<pre> signature_for add_to_ref =&gt; (
   named         =&gt; [ ref =&gt; ScalarRef[Num], add =&gt; Num ],
   list_to_named =&gt; true,
   named_to_list =&gt; true,
 );
 
 sub add_to_ref ( $ref, $num ) {
   $ref-&gt;$* += $num;
 }
</pre>
<p>&quot;head&quot; <b>Int|ArrayRef</b></p>
<p>&quot;head&quot; provides an additional list of non-optional, positional parameters at the start of @_. This is often used for method calls. For example, if you wish to define a signature for:</p>

<pre> $object-&gt;my_method( foo =&gt; 123, bar =&gt; 456 );
</pre>
<p>You could write it as this:</p>

<pre> signature_for my_method =&gt; (
   head    =&gt; [ Object ],
   named   =&gt; [ foo =&gt; Optional[Int], bar =&gt; Optional[Int] ],
 );
 
 sub my_method ( $self, $arg ) {
   ...;
 }
</pre>
<p>If &quot;head&quot; is set as a number instead of an arrayref, it is the number of additional arguments at the start:</p>

<pre> signature_for stash_foobar = (
   head    =&gt; 2,
   named   =&gt; [ foo =&gt; Optional[Int], bar =&gt; Optional[Int] ],
 );
 
 sub stash_foobar ( $self, $ctx, $arg ) {
   $ctx-&gt;stash-&gt;{foo} = $arg-&gt;foo if $arg-&gt;has_foo;
   $ctx-&gt;stash-&gt;{bar} = $arg-&gt;bar if $arg-&gt;has_bar;
   return $self;
 }
 
 ...;
 
 $app-&gt;stash_foobar( $context, foo =&gt; 123 );
</pre>
<p>In this case, no type checking is performed on those additional arguments; it is just checked that they exist.</p>
<p>&quot;tail&quot; <b>Int|ArrayRef</b></p>
<p>A &quot;tail&quot; is like a &quot;head&quot; except that it is for arguments at the <i>end</i> of @_.</p>

<pre> signature_for my_method =&gt; (
   head    =&gt; [ Object ],
   named   =&gt; [ foo =&gt; Optional[Int], bar =&gt; Optional[Int] ],
   tail    =&gt; [ CodeRef ],
 );
 
 sub my_method ( $self, $arg, $callback ) {
   ...;
 }
 
 $object-&gt;my_method( foo =&gt; 123, bar =&gt; 456, sub { ... } );
</pre>
<p>&quot;method&quot; <b>Bool|TypeTiny</b></p>
<p>While &quot;head&quot; can be used for method signatures, a more declarative way is to set &quot;method =&gt; true&quot;.</p>
<p>If you wish to be specific that this is an object method, intended to be called on blessed objects only, then you may use &quot;method =&gt; Object&quot;, using the <b>Object</b> type from Types::Standard. If you wish to specify that it's a class method, then use &quot;method =&gt; Str&quot;, using the <b>Str</b> type from Types::Standard. (&quot;method =&gt; ClassName&quot; is perhaps clearer, but it's a slower check.)</p>

<pre> signature_for my_method =&gt; (
   method  =&gt; true,
   named   =&gt; [ foo =&gt; Optional[Int], bar =&gt; Optional[Int] ],
 );
 
 sub my_method ( $self, $arg ) {
   ...;
 }
</pre>
<p>The &quot;method&quot; option has some other subtle differences from &quot;head&quot;. Any parameter defaults which are coderefs will be called as methods on the invocant instead of being called with no arguments. The &quot;package&quot; option will be interpreted slightly differently.</p>
<p>It is possible to use both &quot;method&quot; and &quot;head&quot; in the same signature. The invocant is interpreted as being <i>before</i> the &quot;head&quot;.</p>
<p>A shortcut is provided for &quot;method =&gt; true&quot;, though it also enables a couple of other options.</p>

<pre> use Type::Params qw( signature_for_method );
 
 signature_for_method my_method =&gt; (
   named =&gt; [ foo =&gt; Optional[Int], bar =&gt; Optional[Int] ],
 );
 
 sub my_method ( $self, $arg ) {
   ...;
 }
</pre>
<p>&quot;description&quot; <b>Str</b></p>
<p>This is the description of the coderef that will show up in stack traces. It defaults to &quot;parameter validation for X&quot; where X is the sub name. Usually the default will be fine.</p>
<p>&quot;package&quot; <b>Str</b></p>
<p>This allows you to add signatures to functions in other packages:</p>

<pre> signature_for foo =&gt; ( package =&gt; &quot;Some::Package&quot;, ... );
</pre>
<p>If &quot;method&quot; is true and Some::Package doesn't contain a sub called &quot;foo&quot;, then Type::Params will traverse the inheritance heirarchy, looking for &quot;foo&quot;.</p>
<p>If any type constraints are specified as strings, Type::Params will look for types imported by this package.</p>

<pre> # Expects the MyInt type to be known by Some::Package.
 signature_for foo =&gt; ( package =&gt; &quot;Some::Package&quot;, pos =&gt; [ 'MyInt' ] );
</pre>
<p>This is also supported:</p>

<pre> signature_for &quot;Some::Package::foo&quot; =&gt; ( ... );
</pre>
<p>&quot;fallback&quot; <b>CodeRef|Bool</b></p>
<p>If the sub being wrapped cannot be found, then &quot;signature_for&quot; will usually throw an error. If you want it to &quot;still work&quot; in this situation, use the &quot;fallback&quot; option. &quot;fallback =&gt; \&amp;alternative_coderef_to_wrap&quot; will instead wrap a different coderef if the original cannot be found. &quot;fallback =&gt; true&quot; is a shortcut for &quot;fallback =&gt; sub {}&quot;. An example where this might be useful is if you're adding signatures to methods which are inherited from a parent class, but you are not 100% confident will exist (perhaps dependent on the version of the parent class).</p>

<pre> signature_for add_nums =&gt; (
   positional =&gt; [ Num, Num ],
   fallback   =&gt; sub { $_[0] + $_[1] },
 );
</pre>
<p>&quot;on_die&quot; <b>Maybe[CodeRef]</b></p>
<p>Usually when the signature check hits an error, it will throw an exception, which is a blessed Error::TypeTiny object.</p>
<p>If you provide an &quot;on_die&quot; coderef, then instead the Error::TypeTiny object will be passed to it.</p>

<pre> signature_for add_numbers =&gt; (
   positional =&gt; [ Num, Num ],
   on_die     =&gt; sub {
     my $error = shift;
     print &quot;Existential crisis: $error\n&quot;;
     exit( 1 );
   },
 );
 
 sub add_numbers ( $num1, $num2 ) {
   return $num1 + $num2;
 }
 
 say add_numbers();   # has an existential crisis
</pre>
<p>If your &quot;on_die&quot; coderef doesn't exit or throw an exception, it can instead return a list which will be used as parameters for your function.</p>

<pre> signature_for add_numbers =&gt; (
   positional =&gt; [ Num, Num ],
   on_die     =&gt; sub { return ( 40, 2 ) },
 );
 
 sub add_numbers ( $num1, $num2 ) {
   return $num1 + $num2;
 }
 
 say add_numbers();   # 42
</pre>
<p>This is probably not very useful.</p>
<p>&quot;strictness&quot; <b>Bool|Str</b></p>
<p>If you set &quot;strictness&quot; to false, then certain signature checks will simply never be done. The initial check that there's the correct number of parameters, plus type checks on parameters which don't coerce can be skipped.</p>
<p>If you set it to true or do not set it at all, then these checks will always be done.</p>
<p>Alternatively, it may be set to the quoted fully-qualified name of a Perl global variable or a constant, and that will be compiled into the coderef as a condition to enable strict checks.</p>

<pre> signature_for my_func =&gt; (
   strictness =&gt; '$::CHECK_TYPES',
   positional =&gt; [ Int, ArrayRef ],
 );
 
 sub my_func ( $int, $aref ) {
   ...;
 }
 
 # Type checks are skipped
 {
   local $::CHECK_TYPES = false;
   my ( $number, $list ) = my_func( {}, {} );
 }
 
 # Type checks are performed
 {
   local $::CHECK_TYPES = true;
   my ( $number, $list ) = my_func( {}, {} );
 }
</pre>
<p>A recommended use of &quot;strictness&quot; is with Devel::StrictMode.</p>

<pre> use Devel::StrictMode qw( STRICT );
 
 state $signature = signature(
   strictness =&gt; STRICT,
   positional =&gt; [ Int, ArrayRef ],
 );
</pre>
<p>&quot;multiple&quot; <b>ArrayRef|HashRef</b></p>
<p>This option allows your signature to support multiple calling conventions. Each entry in the array is an alternative signature, as a hashref:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; [
     {
       positional    =&gt; [ ArrayRef, Int ],
     },
     {
       named         =&gt; [ array =&gt; ArrayRef, index =&gt; Int ],
       named_to_list =&gt; true,
     },
   ],
 );
 
 sub my_func ( $aref, $int ) {
   ...;
 }
</pre>
<p>That signature will allow your function to be called as:</p>

<pre> your_function( $arr, $ix );
 your_function( array =&gt; $arr, index =&gt; $ix );
 your_function( { array =&gt; $arr, index =&gt; $ix } );
</pre>
<p>Sometimes the alternatives will return the parameters in different orders:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; [
     { positional =&gt; [ ArrayRef, Int ] },
     { positional =&gt; [ Int, ArrayRef ] },
   ],
 );
</pre>
<p>So how does your sub know how it's been called? One option is to use the &quot;${^_TYPE_PARAMS_MULTISIG}&quot; global variable which will be set to the index of the signature which was used:</p>

<pre> sub my_func {
   my ( $arr, $ix ) = ${^_TYPE_PARAMS_MULTISIG} == 1 ? reverse( @_ ) : @_;
   ...;
 }
</pre>
<p>If you'd prefer to use identifying names instead of a numeric index, you can specify these using &quot;ID&quot;:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; [
     { ID =&gt; 'one', positional =&gt; [ ArrayRef, Int ] },
     { ID =&gt; 'two', positional =&gt; [ Int, ArrayRef ] },
   ],
 );
</pre>
<p>Or by using a hashref:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; {
     one =&gt; { positional =&gt; [ ArrayRef, Int ] },
     two =&gt; { positional =&gt; [ Int, ArrayRef ] },
   },
 );
</pre>
<p>A neater solution is to use a &quot;next&quot; coderef to re-order alternative signature results into your preferred order:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; [
     { positional =&gt; [ ArrayRef, Int ] },
     { positional =&gt; [ Int, ArrayRef ], next =&gt; sub { reverse @_ } },
   ],
 );
 
 sub my_func ( $arr, $ix ) {
   ...;
 }
</pre>
<p>While conceptally &quot;multiple&quot; is an arrayref of hashrefs, it is also possible to use arrayrefs in the arrayref.</p>

<pre> multiple =&gt; [
   [ ArrayRef, Int ],
   [ Int, ArrayRef ],
 ]
</pre>
<p>When an arrayref is used like that, it is a shortcut for a positional signature.</p>
<p>Coderefs may additionally be used:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; [
     [ ArrayRef, Int ],
     { positional =&gt; [ Int, ArrayRef ], next =&gt; sub { reverse @_ } },
     sub { ... },
     sub { ... },
   ],
 );
</pre>
<p>The coderefs should be subs which return a list of parameters if they succeed and throw an exception if they fail.</p>
<p>The following signatures are equivalent:</p>

<pre> signature_for my_func =&gt; (
   multiple =&gt; [
     { method =&gt; true, positional =&gt; [ ArrayRef, Int ] },
     { method =&gt; true, positional =&gt; [ Int, ArrayRef ] },
   ],
 );
 
 signature_for my_func =&gt; (
   method   =&gt; true,
   multiple =&gt; [
     { positional =&gt; [ ArrayRef, Int ] },
     { positional =&gt; [ Int, ArrayRef ] },
   ],
 );
</pre>
<p>The &quot;multiple&quot; option can also be abbreviated to &quot;multi&quot;. So &quot;signature( multi =&gt; [...] )&quot; can be used instead of the longer &quot;signature( multiple =&gt; [...] )&quot;. Three whole keystrokes saved!</p>
<p>(<b>Note:</b> in older releases of Type::Params, &quot;${^_TYPE_PARAMS_MULTISIG}&quot; was called &quot;${^TYPE_PARAMS_MULTISIG}&quot;. The latter name is no longer supported.)</p>
<p>&quot;message&quot; <b>Str</b></p>
<p>Only used by &quot;multiple&quot; signatures. The error message to throw when no signatures match.</p>
<p>&quot;bless&quot; <b>Bool|ClassName</b>, &quot;class&quot; <b>ClassName|ArrayRef</b>, and &quot;constructor&quot; <b>Str</b></p>
<p>Named parameters are usually returned as a blessed object:</p>

<pre> signature_for add_numbers =&gt; ( named =&gt; [ num1 =&gt; Num, num2 =&gt; Num ] );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;num1 + $arg-&gt;num2;
 }
</pre>
<p>The class they are blessed into is one built on-the-fly by Type::Params. However, these three signature options allow you more control over that process.</p>
<p>Firstly, if you set &quot;bless =&gt; false&quot; and do not set &quot;class&quot; or &quot;constructor&quot;, then $arg will just be an unblessed hashref.</p>

<pre> signature_for add_numbers =&gt; (
   named        =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   bless        =&gt; false,
 );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;{num1} + $arg-&gt;{num2};
 }
</pre>
<p>This is a good speed boost, but having proper methods for each named parameter is a helpful way to catch misspelled names.</p>
<p>If you wish to manually create a class instead of relying on Type::Params generating one on-the-fly, you can do this:</p>

<pre> package Params::For::AddNumbers {
   sub num1 ( $self ) {
     return $self-&gt;{num1};
   }
   sub num2 ( $self ) {
     return $self-&gt;{num2};
   }
   sub sum ( $self ) {
     return $self-&gt;num1 + $self-&gt;num2;
   }
 }
 
 signature_for add_numbers =&gt; (
   named        =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   bless        =&gt; 'Params::For::AddNumbers',
 );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;sum;
 }
</pre>
<p>Note that &quot;Params::For::AddNumbers&quot; here doesn't include a &quot;new&quot; method because Type::Params will directly do &quot;bless( $arg, $opts{bless} )&quot;.</p>
<p>If you want Type::Params to use a proper constructor, you should use the &quot;class&quot; option instead:</p>

<pre> package Params::For::AddNumbers {
   use Moo;
   has [ 'num1', 'num2' ] =&gt; ( is =&gt; 'ro' );
   sub sum {
     my $self = shift;
     return $self-&gt;num1 + $self-&gt;num2;
   }
 }
 
 signature_for add_numbers =&gt; (
   named        =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   class        =&gt; 'Params::For::AddNumbers',
 );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;sum;
 }
</pre>
<p>If you wish to use a constructor named something other than &quot;new&quot;, then use:</p>

<pre> signature_for add_numbers =&gt; (
   named        =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   class        =&gt; 'Params::For::AddNumbers',
   constructor  =&gt; 'new_from_hashref',
 );
</pre>
<p>Or as a shortcut:</p>

<pre> signature_for add_numbers =&gt; (
   named        =&gt; [ num1 =&gt; Num, num2 =&gt; Num ],
   class        =&gt; [ 'Params::For::AddNumbers' =&gt; 'new_from_hashref' ],
 );
</pre>
<p>It is doubtful you want to use any of these options, except &quot;bless =&gt; false&quot;.</p>
<p>&quot;returns&quot; <b>TypeTiny</b>, &quot;returns_scalar&quot; <b>TypeTiny</b>, and &quot;returns_list&quot; <b>TypeTiny</b></p>
<p>These can be used to specify the type returned by your function.</p>

<pre> signature_for round_number =&gt; (
   pos          =&gt; [ Num ],
   returns      =&gt; Int,
 );
 
 sub round_number ( $num ) {
   return int( $num );
 }
</pre>
<p>If your function returns different types in scalar and list context, you can use &quot;returns_scalar&quot; and &quot;returns_list&quot; to indicate separate return types in different contexts.</p>

<pre> signature_for my_func =&gt; (
   pos             =&gt; [ Int, Int ],
   returns_scalar  =&gt; Int,
   returns_list    =&gt; Tuple[ Int, Int, Int ],
 );
</pre>
<p>The &quot;returns_list&quot; constraint is defined using an <b>ArrayRef</b>-like or <b>HashRef</b>-like type constraint even though it's returning a list, not a single reference.</p>
<p>If your function is called in void context, then its return value is unimportant and should not be type checked.</p>
<p>&quot;allow_dash&quot; <b>Bool</b></p>
<p>For any &quot;word-like&quot; named parameters or aliases, automatically creates an alias with a leading hyphen.</p>

<pre> signature_for withdraw_funds =&gt; (
   named      =&gt; [ amount =&gt; Num, account =&gt; Str ],
   allow_dash =&gt; true,
 );
 
 sub withdraw_funds ( $arg ) {
   ...;
 }
 
 withdraw_funds(  amount =&gt; 11.99,  account =&gt; 'ABC123' );
 withdraw_funds( -amount =&gt; 11.99,  account =&gt; 'ABC123' );
 withdraw_funds(  amount =&gt; 11.99, -account =&gt; 'ABC123' );
 withdraw_funds( -amount =&gt; 11.99, -account =&gt; 'ABC123' );
</pre>
<p>Has no effect on names that are not word-like. Word-like names are those matching &quot;/\A[^\W0-9]\w*\z/&quot;; essentially anything Perl allows as a normal unqualified variable name.</p>
<p><i>Parameter Options</i></p>
<p>In the parameter lists for the &quot;positional&quot; and &quot;named&quot; signature options, each parameter may be followed by a hashref of options specific to that parameter:</p>

<pre> signature_for my_func =&gt; (
   positional =&gt; [
     Int, \%options_for_first_parameter,
     Int, \%options_for_other_parameter,
   ],
   %more_options_for_signature,
 );
 signature_for my_func =&gt; (
   named =&gt; [
     foo =&gt; Int, \%options_for_foo,
     bar =&gt; Int, \%options_for_bar,
   ],
   %more_options_for_signature,
 );
</pre>
<p>The following options are supported for parameters.</p>
<p>&quot;optional&quot; <b>Bool</b></p>
<p>An option <i>called</i> optional!</p>
<p>This makes a parameter optional:</p>

<pre> signature_for add_nums =&gt; (
   positional =&gt; [
     Int,
     Int,
     Bool, { optional =&gt; true },
   ],
 );
 
 sub add_nums ( $num1, $num2, $debug ) {
   my $sum = $num1 + $num2;
   warn &quot;$sum = $num1 + $num2&quot; if $debug;
   return $sum;
 }
 
 add_nums( 2, 3, 1 );   # prints warning
 add_nums( 2, 3, 0 );   # no warning
 add_nums( 2, 3    );   # no warning
</pre>
<p>Types::Standard also provides a <b>Optional</b> parameterizable type which may be a neater way to do this:</p>

<pre> signature_for add_nums =&gt; ( pos =&gt; [ Int, Int, Optional[Bool] ] );
</pre>
<p>In signatures with positional parameters, any optional parameters must be defined <i>after</i> non-optional parameters. The &quot;tail&quot; option provides a workaround for required parameters at the end of @_.</p>
<p>In signatures with named parameters, the order of optional and non-optional parameters is unimportant.</p>
<p>&quot;slurpy&quot; <b>Bool</b></p>
<p>A signature may contain a single slurpy parameter, which mops up any other arguments the caller provides your function.</p>
<p>In signatures with positional parameters, slurpy params must always have some kind of <b>ArrayRef</b> or <b>HashRef</b> type constraint, must always appear at the <i>end</i> of the list of positional parameters, and they work like this:</p>

<pre> signature_for add_nums =&gt; (
   positional =&gt; [
     Num,
     ArrayRef[Num], { slurpy =&gt; true },
   ],
 );
 
 sub add_nums ( $first_num, $other_nums ) {
   my $sum = $first_num;
   for my $other ( $other_nums-&gt;@* ) {
     $sum += $other;
   }
   return $sum;
 }
 
 say add_nums( 1 );            # says 1
 say add_nums( 1, 2 );         # says 3
 say add_nums( 1, 2, 3 );      # says 6
 say add_nums( 1, 2, 3, 4 );   # says 10
</pre>
<p>In signatures with named parameters, slurpy params must always have some kind of <b>HashRef</b> type constraint, and they work like this:</p>

<pre> use builtin qw( true false );
 
 signature_for process_data =&gt; (
   method =&gt; true,
   named  =&gt; [
     input   =&gt; FileHandle,
     output  =&gt; FileHandle,
     flags   =&gt; HashRef[Bool], { slurpy =&gt; true },
   ],
 );
 
 sub process_data ( $self, $arg ) {
   warn &quot;Beginning data processing&quot; if $arg-&gt;flags-&gt;{debug};
   ...;
 }
 
 $widget-&gt;process_data(
   input  =&gt; \*STDIN,
   output =&gt; \*STDOUT,
   debug  =&gt; true,
 );
</pre>
<p>The <b>Slurpy</b> type constraint from Types::Standard may be used as a shortcut to specify slurpy parameters:</p>

<pre> signature_for add_nums =&gt; (
   positional =&gt; [ Num, Slurpy[ ArrayRef[Num] ] ],
 )
</pre>
<p>The type <b>Slurpy[Any]</b> is handled specially and treated as a slurpy <b>ArrayRef</b> in signatures with positional parameters, and a slurpy <b>HashRef</b> in signatures with named parameters, but has some additional optimizations for speed.</p>
<p>&quot;default&quot; <b>CodeRef|ScalarRef|Ref|Str|Undef</b></p>
<p>A default may be provided for a parameter.</p>

<pre> signature_for my_func =&gt; (
   positional =&gt; [
     Int,
     Int, { default =&gt; &quot;666&quot; },
     Int, { default =&gt; &quot;999&quot; },
   ],
 );
</pre>
<p>Supported defaults are any strings (including numerical ones), &quot;undef&quot;, and empty hashrefs and arrayrefs. Non-empty hashrefs and arrayrefs are <i>not allowed as defaults</i>.</p>
<p>Alternatively, you may provide a coderef to generate a default value:</p>

<pre> signature_for my_func =&gt; (
   positional =&gt; [
     Int,
     Int, { default =&gt; sub { 6 * 111 } },
     Int, { default =&gt; sub { 9 * 111 } },
   ]
 );
</pre>
<p>That coderef may generate any value, including non-empty arrayrefs and non-empty hashrefs. For undef, simple strings, numbers, and empty structures, avoiding using a coderef will make your parameter processing faster.</p>
<p>Instead of a coderef, you can use a reference to a string of Perl source code:</p>

<pre> signature_for my_func =&gt; (
   positional =&gt; [
     Int,
     Int, { default =&gt; \ '6 * 111' },
     Int, { default =&gt; \ '9 * 111' },
   ],
 );
</pre>
<p>Defaults <i>will</i> be validated against the type constraint, and potentially coerced.</p>
<p>Any parameter with a default will automatically be optional, as it makes no sense to provide a default for required paramaters.</p>
<p>Note that having <i>any</i> defaults in a signature (even if they never end up getting used) can slow it down, as Type::Params will need to build a new array instead of just returning @_.</p>
<p>&quot;default_on_undef&quot; <b>Bool</b></p>
<p>Normally defaults are only applied when a parameter is <i>missing</i> (think &quot;exists&quot; for hashes or the array being too short). Setting &quot;default_on_undef&quot; to true will also trigger the default if a parameter is provided but undefined.</p>
<p>If the caller might legitimately want to supply undef as a value, it is not recommended you uswe this.</p>
<p>&quot;coerce&quot; <b>Bool</b></p>
<p>Speaking of coercion, the &quot;coerce&quot; option allows you to indicate that a value should be coerced into the correct type:</p>

<pre> signature_for my_func =&gt; (
   positional =&gt; [
     Int,
     Int,
     Bool, { coerce =&gt; true },
   ],
 );
</pre>
<p>Setting &quot;coerce&quot; to false will disable coercion.</p>
<p>If &quot;coerce&quot; is not specified, so is neither true nor false, then coercion will be enabled if the type constraint has a coercion, and disabled otherwise.</p>
<p>Note that having <i>any</i> coercions in a signature (even if they never end up getting used) can slow it down, as Type::Params will need to build a new array instead of just returning @_.</p>
<p>&quot;clone&quot; <b>Bool</b></p>
<p>If this is set to true, it will deep clone incoming values via &quot;dclone&quot; from Storable (a core module since Perl 5.7.3).</p>
<p>In the below example, $arr is a reference to a <i>clone of</i> @numbers, so pushing additional numbers to it leaves @numbers unaffected.</p>

<pre> signature_for foo =&gt; (
   positional =&gt; [ ArrayRef, { clone =&gt; true } ],
 );
 
 sub foo ( $arr ) {
   push @$arr, 4, 5, 6;
 }
 
 my @numbers = ( 1, 2, 3 );
 foo( \@numbers );
 print &quot;@numbers\n&quot;;  ## 1 2 3
</pre>
<p>Note that cloning will significantly slow down your signature.</p>
<p>&quot;name&quot; <b>Str</b></p>
<p>This overrides the name of a named parameter. I don't know why you would want to do that.</p>
<p>The following signature has two parameters: &quot;foo&quot; and &quot;bar&quot;. The name &quot;fool&quot; is completely ignored.</p>

<pre> signature_for my_func =&gt; (
   named =&gt; [
     fool   =&gt; Int, { name =&gt; 'foo' },
     bar    =&gt; Int,
   ],
 );
</pre>
<p>You can, however, also name positional parameters, which don't usually have names.</p>

<pre> signature_for my_func =&gt; (
   positional =&gt; [
     Int, { name =&gt; 'foo' },
     Int, { name =&gt; 'bar' },
   ],
 );
</pre>
<p>The names of positional parameters are not really <i>used</i> for anything at the moment, but may be incorporated into error messages or similar in the future.</p>
<p>&quot;getter&quot; <b>Str</b></p>
<p>For signatures with named parameters, specifies the method name used to retrieve this parameter's value from the $arg object.</p>

<pre> signature_for process_data =&gt; (
   method =&gt; true,
   named  =&gt; [
     input   =&gt; FileHandle,    { getter =&gt; 'in' },
     output  =&gt; FileHandle,    { getter =&gt; 'out' },
     flags   =&gt; HashRef[Bool], { slurpy =&gt; true },
   ],
 );
 
 sub process_data ( $self, $arg ) {
   warn &quot;Beginning data processing&quot; if $arg-&gt;flags-&gt;{debug};
   
   my ( $in, $out ) = ( $arg-&gt;in, $arg-&gt;out );
   ...;
 }
 
 $widget-&gt;process_data(
   input  =&gt; \*STDIN,
   output =&gt; \*STDOUT,
   debug  =&gt; true,
 );
</pre>
<p>Ignored by signatures with positional parameters.</p>
<p>&quot;predicate&quot; <b>Str</b></p>
<p>The $arg object provided by signatures with named parameters will also include &quot;has&quot; methods for any optional arguments. For example:</p>

<pre> signature_for process_data =&gt; (
   method =&gt; true,
   named  =&gt; [
     input   =&gt; Optional[ FileHandle ],
     output  =&gt; Optional[ FileHandle ],
     flags   =&gt; Slurpy[ HashRef[Bool] ],
   ],
 );
 
 sub process_data ( $self, $arg ) {
   
   if ( $self-&gt;has_input and $self-&gt;has_output ) {
     ...;
   }
   
   ...;
 }
</pre>
<p>Setting a &quot;predicate&quot; option allows you to choose a different name for this method instead of &quot;has_*&quot;.</p>
<p>It is also possible to set a &quot;predicate&quot; for non-optional parameters, which don't normally get a &quot;has&quot; method.</p>
<p>Ignored by signatures with positional parameters.</p>
<p>&quot;alias&quot; <b>Str|ArrayRef[Str]</b></p>
<p>A list of alternative names for the parameter, or a single alternative name.</p>

<pre> signature_for add_numbers =&gt; (
   named =&gt; [
     first_number   =&gt; Int, { alias =&gt; [ 'x' ] },
     second_number  =&gt; Int, { alias =&gt;   'y'   },
   ],
 );
 
 sub add_numbers ( $arg ) {
   return $arg-&gt;first_number + $arg-&gt;second_number;
 }
 
 say add_numbers( first_number =&gt; 40, second_number =&gt; 2 );  # 42
 say add_numbers( x            =&gt; 40, y             =&gt; 2 );  # 42
 say add_numbers( first_number =&gt; 40, y             =&gt; 2 );  # 42
 say add_numbers( first_number =&gt; 40, x =&gt; 1, y =&gt; 2 );      # dies!
</pre>
<p>Ignored by signatures with positional parameters.</p>
<p>&quot;in_list&quot; <b>Bool</b></p>
<p>In conjunction with &quot;list_to_named&quot;, determines if this parameter can be provided as part of the list of &quot;sneaky&quot; positional parameters. If &quot;list_to_named&quot; isn't being used, &quot;in_list&quot; is ignored.</p>
<p>Defaults to false if the parameter is optional or has a default. Defaults to true if the parameter is required.</p>
<p>&quot;strictness&quot; <b>Bool|Str</b></p>
<p>Overrides the signature option &quot;strictness&quot; on a per-parameter basis.</p> <h3>&quot;signature_for_func $function_name =&gt; ( %spec )&quot;</h3>
<p>Like &quot;signature_for&quot; and defaults to &quot;method =&gt; false&quot;.</p>
<p>If the signature has named parameters, it will additionally default &quot;list_to_named&quot; and &quot;allow_dash&quot; to true.</p>

<pre> signature_for_func add_to_ref =&gt; (
   named         =&gt; [ ref =&gt; ScalarRef[Num], add =&gt; Num ],
   named_to_list =&gt; true,
 );
 
 sub add_to_ref ( $ref, $add ) {
   $ref-&gt;$* += $add;
 }
 
 my $sum = 0;
 add_to_ref( ref =&gt; \$sum, add =&gt; 1 );
 add_to_ref( \$sum, 2 );
 add_to_ref( 3, \$sum );
 add_to_ref( 4, { -ref =&gt; \$sum } );
 say $sum; # 10
</pre>
<p>The exact behaviour of &quot;signature_for_func&quot; is unstable and may change in future versions of Type::Params.</p> <h3>&quot;signature_for_method $function_name =&gt; ( %spec )&quot;</h3>
<p>Like &quot;signature_for&quot; but will default &quot;method =&gt; true&quot;.</p>
<p>If the signature has named parameters, it will additionally default &quot;list_to_named&quot; and &quot;allow_dash&quot; to true.</p>

<pre> package Calculator {
   use Types::Standard qw( Num ScalarRef );
   use Type::Params qw( signature_for_method );
   
   ...;
   
   signature_for_method add_to_ref =&gt; (
     named         =&gt; [ ref =&gt; ScalarRef[Num], add =&gt; Num ],
     named_to_list =&gt; true,
   );
   
   sub add_to_ref ( $self, $ref, $add ) {
     $ref-&gt;$* += $add;
   }
 }
 
 my $calc = Calculator-&gt;new;
 my $sum = 0;
 $calc-&gt;add_to_ref( ref =&gt; \$sum, add =&gt; 1 );
 $calc-&gt;add_to_ref( \$sum, 2 );
 $calc-&gt;add_to_ref( 3, \$sum );
 $calc-&gt;add_to_ref( 4, { -ref =&gt; \$sum } );
 say $sum; # 10
</pre>
<p>The exact behaviour of &quot;signature_for_method&quot; is unstable and may change in future versions of Type::Params.</p> <h3>signature( %spec )</h3>
<p>The &quot;signature&quot; function allows more fine-grained control over signatures. Instead of automatically wrapping your function, it returns a coderef that you can pass @_ to.</p>
<p>The following are roughly equivalent:</p>

<pre> signature_for add_nums =&gt; ( pos =&gt; [ Num, Num ] );
 
 sub add_nums ( $x, $y ) {
   return $x + $y;
 }
</pre>
<p>And:</p>

<pre> sub add_nums {
   state $signature = signature( pos =&gt; [ Num, Num ] );
   my ( $x, $y ) = $signature-&gt;( @_ );
   
   return $x + $y;
 }
</pre>
<p>Perl allows a slightly archaic way of calling coderefs without using parentheses, which may be slightly faster at the cost of being more obscure:</p>

<pre> sub add_nums {
   state $signature = signature( pos =&gt; [ Num, Num ] );
   my ( $x, $y ) = &amp;$signature; # important: no parentheses!
   
   return $x + $y;
 }
</pre>
<p>If you need to support Perl 5.8, which didn't have the &quot;state&quot; keyword:</p>

<pre> my $__add_nums_sig;
 sub add_nums {
   $__add_nums_sig ||= signature( pos =&gt; [ Num, Num ] );
   my ( $x, $y ) = &amp;$__add_nums_sig;
   
   ...;
 }
</pre>
<p>This gives you more control over how and when the signature is built and used, and what is done with the values it unpacks.</p>
<p>In particular, note that if your function is never called, the signature never even gets built, meaning that for functions you rarely use, there's less cost to having the signature.</p>
<p>As of 2025, you probably want to be using &quot;signature_for&quot; instead of &quot;signature&quot; in most cases.</p>
<p><i>Additional Signature Specification Options</i></p>
<p>There are certain options which make no sense for &quot;signature_for&quot;, and are only useful for &quot;signature&quot;. Others may behave slightly differently. These are noted here.</p>
<p>&quot;returns&quot; <b>TypeTiny</b>, &quot;returns_scalar&quot; <b>TypeTiny</b>, and &quot;returns_list&quot; <b>TypeTiny</b></p>
<p>Because &quot;signature&quot; isn't capable of fully wrapping your function, the &quot;returns&quot;, &quot;returns_scalar&quot;, and &quot;returns_list&quot; options cannot do anything. You should consider them to be documentation only.</p>
<p>&quot;subname&quot; <b>Str</b></p>
<p>The name of the sub whose parameters we're supposed to be checking. This is useful in stack traces, etc. Defaults to the caller.</p>
<p>&quot;package&quot; <b>Str</b></p>
<p>Works the same as in &quot;signature_for&quot;, but it's worth mentioning it again as it ties in closely with &quot;subname&quot;.</p>
<p>&quot;caller_level&quot; <b>Int</b></p>
<p>If you're wrapping &quot;signature&quot; so that you can check signatures on behalf of another package, then setting &quot;caller_level&quot; to 1 (or more, depending on the level of wrapping!) may be an alternative to manually setting the &quot;package&quot; and &quot;subname&quot;.</p>
<p>&quot;next&quot; <b>Bool|CodeLike</b></p>
<p>This can be used for chaining coderefs. If you understand &quot;on_die&quot;, this acts like an &quot;on_live&quot;.</p>

<pre> sub add_numbers {
   state $sig = signature(
     positional =&gt; [ Num, Num ],
     next =&gt; sub {
       my ( $num1, $num2 ) = @_;
       
       return $num1 + $num2;
     },
   );
   
   my $sum = $sig-&gt;( @_ );
   return $sum;
 }
 
 say add_numbers( 2, 3 );   # says 5
</pre>
<p>If set to true instead of a coderef, has a slightly different behaviour:</p>

<pre> sub add_numbers {
   state $sig = signature(
     positional =&gt; [ Num, Num ],
     next       =&gt; true,
   );
   
   my $sum = $sig-&gt;(
     sub { return $_[0] + $_[1] },
     @_,
   );
   return $sum;
 }
 
 say add_numbers( 2, 3 );   # says 5
</pre>
<p>This looks strange. Why would this be useful? Well, it works nicely with Moose's &quot;around&quot; keyword.</p>

<pre> sub add_numbers {
   return $_[1] + $_[2];
 }
 
 around add_numbers =&gt; signature(
   method     =&gt; true,
   positional =&gt; [ Num, Num ],
   next       =&gt; true,
   package    =&gt; __PACKAGE__,
   subname    =&gt; 'add_numbers',
 );
 
 say __PACKAGE__-&gt;add_numbers( 2, 3 );   # says 5
</pre>
<p>Note the way &quot;around&quot; works in Moose is that it expects a wrapper coderef as its final argument. That wrapper coderef then expects to be given a reference to the original function as its first parameter.</p>
<p>This can allow, for example, a role to provide a signature wrapping a method defined in a class.</p>
<p>This is kind of complex, and you're unlikely to use it, but it's been proven useful for tools that integrate Type::Params with Moose-like method modifiers.</p>
<p>Note that &quot;next&quot; is the mechanism that &quot;signature_for&quot; internally uses to connect the signature with the wrapped sub, so using &quot;next&quot; with &quot;signature_for&quot; is a good recipe for headaches.</p>
<p>If using &quot;multiple&quot; signatures, &quot;next&quot; is useful for each &quot;inner&quot; signature to massage parameters into the correct order. This use of &quot;next&quot; <i>is</i> supported for &quot;signature_for&quot;.</p>
<p>The option &quot;goto_next&quot; is supported as a historical alias for &quot;next&quot;.</p>
<p>&quot;want_source&quot; <b>Bool</b></p>
<p>Instead of returning a coderef, return Perl source code string. Handy for debugging.</p>
<p>&quot;want_details&quot; <b>Bool</b></p>
<p>Instead of returning a coderef, return a hashref of stuff including the coderef. This is mostly for people extending Type::Params and I won't go into too many details about what else this hashref contains.</p>
<p>&quot;want_object&quot; <b>Bool</b></p>
<p>Instead of returning a coderef, return a Type::Params::Signature object. This is the more modern version of &quot;want_details&quot;.</p> <h2>LEGACY API</h2>
<p>The following functions were the API prior to Type::Params v2. They are still supported, but their use is now discouraged.</p>
<p>If you don't provide an import list at all, you will import &quot;compile&quot; and &quot;compile_named&quot;:</p>

<pre> use Type::Params;
</pre>
<p>This does the same:</p>

<pre>  use Type::Params -v1;
</pre>
<p>The following exports &quot;compile&quot;, &quot;compile_named&quot;, and &quot;compile_named_oo&quot;:</p>

<pre> use Type::Params -compile;
</pre>
<p>The following exports &quot;wrap_subs&quot; and &quot;wrap_methods&quot;:</p>

<pre> use Type::Params -wrap;
</pre> <h3>compile( @pos_params )</h3>
<p>Equivalent to &quot;signature( positional =&gt; \@pos_params )&quot;.</p>
<p>&quot;compile( \%spec, @pos_params )&quot; is equivalent to &quot;signature( %spec, positional =&gt; \@pos_params )&quot;.</p> <h3>compile_named( @named_params )</h3>
<p>Equivalent to &quot;signature( bless =&gt; 0, named =&gt; \@named_params )&quot;.</p>
<p>&quot;compile_named( \%spec, @named_params )&quot; is equivalent to &quot;signature( bless =&gt; false, %spec, named =&gt; \@named_params )&quot;.</p> <h3>compile_named_oo( @named_params )</h3>
<p>Equivalent to &quot;signature( bless =&gt; true, named =&gt; \@named_params )&quot;.</p>
<p>&quot;compile_named_oo( \%spec, @named_params )&quot; is equivalent to &quot;signature( bless =&gt; true, %spec, named =&gt; \@named_params )&quot;.</p> <h3>&quot;validate( \@args, @pos_params )&quot;</h3>
<p>Equivalent to &quot;signature( positional =&gt; \@pos_params )-&gt;( @args )&quot;.</p>
<p>The &quot;validate&quot; function has <i>never</i> been recommended, and is not exported unless requested by name.</p> <h3>&quot;validate_named( \@args, @named_params )&quot;</h3>
<p>Equivalent to &quot;signature( bless =&gt; false, named =&gt; \@named_params )-&gt;( @args )&quot;.</p>
<p>The &quot;validate_named&quot; function has <i>never</i> been recommended, and is not exported unless requested by name.</p> <h3>&quot;wrap_subs( func1 =&gt; \@params1, func2 =&gt; \@params2, ... )&quot;</h3>
<p>Equivalent to:</p>

<pre> signature_for func1 =&gt; ( positional =&gt; \@params1 );
 signature_for func2 =&gt; ( positional =&gt; \@params2 );
</pre>
<p>One slight difference is that instead of arrayrefs, you can provide the output of one of the &quot;compile&quot; functions:</p>

<pre> wrap_subs( func1 =&gt; compile_named( @params1 ) );
</pre>
<p>&quot;wrap_subs&quot; is not exported unless requested by name.</p> <h3>&quot;wrap_methods( func1 =&gt; \@params1, func2 =&gt; \@params2, ... )&quot;</h3>
<p>Equivalent to:</p>

<pre> signature_for func1 =&gt; ( method =&gt; 1, positional =&gt; \@params1 );
 signature_for func2 =&gt; ( method =&gt; 1, positional =&gt; \@params2 );
</pre>
<p>One slight difference is that instead of arrayrefs, you can provide the output of one of the &quot;compile&quot; functions:</p>

<pre> wrap_methods( func1 =&gt; compile_named( @params1 ) );
</pre>
<p>&quot;wrap_methods&quot; is not exported unless requested by name.</p> <h3>multisig( @alternatives )</h3>
<p>Equivalent to:</p>

<pre> signature( multiple =&gt; \@alternatives )
</pre>
<p>&quot;multisig( \%spec, @alternatives )&quot; is equivalent to &quot;signature( %spec, multiple =&gt; \@alternatives )&quot;.</p> <h2>TYPE CONSTRAINTS</h2>
<p>Although Type::Params is not a real type library, it exports two type constraints. Their use is no longer recommended.</p> <h3><b>Invocant</b></h3>
<p>Type::Params exports a type <b>Invocant</b> on request. This gives you a type constraint which accepts classnames <i>and</i> blessed objects.</p>

<pre> use Type::Params qw( compile Invocant );
 
 signature_for my_method =&gt; (
   method     =&gt; Invocant,
   positional =&gt; [ ArrayRef, Int ],
 );
 
 sub my_method ($self_or_class, $arr, $ix) {
   return $arr-&gt;[ $ix ];
 }
</pre>
<p>&quot;Invocant&quot; is not exported unless requested by name.</p>
<p>Recommendation: use <b>Defined</b> from Types::Standard instead.</p> <h3><b>ArgsObject</b></h3>
<p>Type::Params exports a parameterizable type constraint <b>ArgsObject</b>. It accepts the kinds of objects returned by signature checks for named parameters.</p>

<pre>  use v5.36;
  
  package Foo {
    use Moo;
    use Type::Params 'ArgsObject';
    
    has args =&gt; (
      is  =&gt; 'ro',
      isa =&gt; ArgsObject['Bar::bar'],
    );
  }
  
  package Bar {
    use Types::Standard -types;
    use Type::Params 'signature_for';
    
    signature_for bar =&gt; ( named =&gt; [ xxx =&gt; Int, yyy =&gt; ArrayRef ] );
    
    sub bar ( $got ) {
      return 'Foo'-&gt;new( args =&gt; $got );
    }
  }
  
  Bar::bar( xxx =&gt; 42, yyy =&gt; [] );
</pre>
<p>The parameter &quot;Bar::bar&quot; refers to the caller when the check is compiled, rather than when the parameters are checked.</p>
<p>&quot;ArgsObject&quot; is not exported unless requested by name.</p>
<p>Recommendation: use <b>Object</b> from Types::Standard instead.</p> <h2>CONSTANTS</h2>
<p>The constants &quot;SIGNATURE_SUBNAME_PREFIX&quot; and &quot;SIGNATURE_SUBNAME_SUFFIX&quot; exist. They normally return the empty string, but can be influenced by environment variables. (See below.) They are not exportable.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>&quot;PERL_TYPE_PARAMS_XS&quot;</dt> 
<dd>Affects the building of accessors for $arg objects. If set to true, will use Class::XSAccessor. If set to false, will use pure Perl. If this environment variable does not exist, will use Class::XSAccessor. <p>If Class::XSAccessor is not installed or is too old, pure Perl will always be used as a fallback.</p> </dd> 
<dt>&quot;PERL_TYPE_PARAMS_SUBNAME_PREFIX&quot; and &quot;PERL_TYPE_PARAMS_SUBNAME_SUFFIX&quot;</dt> 
<dd>Each Perl subroutines has an idea of its fully-qualified subname, which is distinct from how it is actually called. For example:  <pre>  package Foo;
  *bar = sub { return &quot;foobar&quot; };
    </pre> <p>The subroutine can be called as Foo::bar(), however the subroutine still &quot;thinks&quot; it is an anonymous coderef because that is how it was initially created. That is how it will show up in stack traces, profiling tools, etc. These names can be manipulated with Sub::Util.</p> <p>By default, if you use &quot;signature_for&quot; to define a signature for YourModule::yourfunc(), then the wrapper function it creates will also give itself the subname of YourModule::yourfunc(). This is normally helpful.</p> <p>However, if you are debugging or profiling and wish to give the wrapper subs a different subname in stack traces or profiling reports, these environment variables allow you to control that. They have will have a global effect on your application.</p> <p>&quot;PERL_TYPE_PARAMS_SUBNAME_PREFIX&quot; can be set to true to tell Type::Params to add &quot;SIGNATURE_FOR::&quot; to the start of the wrapper function's subname. Or it can be set to any string ending &quot;::&quot; to specify an alternative prefix.</p> <p>&quot;PERL_TYPE_PARAMS_SUBNAME_SUFFIX&quot; can be set to true to tell Type::Params to add &quot;_SIGNATURE&quot; to the end of the wrapper function's subname. Or it can be set to any string starting &quot;_&quot; to specify an alternative suffix.</p> <p>There's usually no reason to apply both a prefix <i>and</i> a suffix.</p> <p>Suffixes may play nicer with utilities like namespace::autoclean.</p> <p>Example usage:</p>  <pre>  export PERL_TYPE_PARAMS_SUBNAME_SUFFIX=1
  perl -d:NYTProf some_perl.pl
    </pre> </dd>
</dl> <h2>HOOKS</h2>
<p>You can install coderefs which will be called whenever &quot;signature_for&quot;, &quot;signature_for_func&quot;, or &quot;signature_for_method&quot; are used to wrap a function or method. They are ignored by &quot;signature&quot; and by the pre-v2 API.</p>

<pre>  push @{ $Type::Params::POST_INSTALL{'My::Package'} ||= [] }, sub {
    my $signature = shift;
    ...;
  };
  push @{ $Type::Params::PRE_INSTALL{'My::Package'} ||= [] }, sub {
    my $signature = shift;
    ...;
  };
</pre>
<p>The $signature will be a blessed Type::Params::Signature object.</p>
<p>The intention for this is to allow for future extensions to expose signature data as metadata.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>The Type::Tiny homepage &lt;https://typetiny.toby.ink/&gt;.</p>
<p>Type::Tiny, Type::Coercion, Types::Standard.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
