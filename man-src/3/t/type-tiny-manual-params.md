---
title: "Type::Tiny::Manual::Params(3)"
name: "type-tiny-manual-params"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny-manual-params/"
description: "Type::Tiny::Manual::Params – advanced information on Type::Params"
---

<p>Type::Tiny::Manual::Params – advanced information on Type::Params</p> <h2>MANUAL</h2>
<p>To get started with Type::Params, please read Type::Tiny::Manual::UsingWithMoo which will cover a lot of the basics, even if you're not using Moo.</p> <h3>&quot;multiple&quot;</h3>
<p>The &quot;multiple&quot; option allows you to specify multiple ways of calling a sub.</p>

<pre>  signature_for repeat_string =&gt; (
    multiple =&gt; [
      { positional =&gt; [ Str, Int ] },
      { named =&gt; [ string =&gt; Str, count =&gt; Int ], named_to_list =&gt; true },
    ],
  );
  
  sub repeat_string ( $string, $count ) {
    return $string x $count;
  }
  
  repeat_string(            &quot;Hello&quot;,          42  );    # works
  repeat_string(  string =&gt; &quot;Hello&quot;, count =&gt; 42  );    # works
  repeat_string({ string =&gt; &quot;Hello&quot;, count =&gt; 42 });    # works
  repeat_string( qr/hiya/ );                            # dies
</pre>
<p>It combines multiple checks and tries each until one works.</p> <h3>&quot;list_to_named&quot;</h3>
<p>In many cases, the multiple call conventions offered by &quot;multiple&quot; can be implemented more easily using &quot;list_to_named&quot;.</p>

<pre>  signature_for repeat_string =&gt; (
    list_to_named =&gt; true,
    named         =&gt; [ string =&gt; Str, count =&gt; Int ],
    named_to_list =&gt; true,
  );
  
  sub repeat_string ( $string, $count ) {
    return $string x $count;
  }
  
  # Standard ways to call the function:
  repeat_string(  string =&gt; &quot;Hello&quot;, count =&gt; 42  );
  repeat_string({ string =&gt; &quot;Hello&quot;, count =&gt; 42 });
  
  # These should also work:
  repeat_string( &quot;Hello&quot;, count =&gt; 42 );
  repeat_string( &quot;Hello&quot;, { count =&gt; 42 } );
  repeat_string( 42, string =&gt; &quot;Hello&quot; );
  repeat_string( 42, { string =&gt; &quot;Hello&quot; } );
  repeat_string( &quot;Hello&quot;, 42 );
  
  # This currently won't work though, because &quot;42&quot; appears first so is taken
  # to be the string, but &quot;Hello&quot; isn't a valid integer!
  repeat_string( 42, &quot;Hello&quot; );
</pre>
<p>The &quot;list_to_named&quot; option works in three stages. When looking for the hash or hashref of named parameters, if there are other parameters first, these are kept to one side in a list of &quot;sneaky&quot; positional parameters.</p>
<p>Later when validating the named parameters, if any of them seem to be missing, the list of sneaky positional parameters is examined and if possible the parameter is taken from there.</p>
<p>Finally after all the named parameters have been processed, if there are still any positional parameters which weren't needed, an error is thrown.</p> <h3>&quot;signature&quot;</h3>
<p>&quot;signature&quot; allows the signature to be defined within the sub itself, potentially on-the-fly, which is occasionally useful.</p>
<p>Instead of this:</p>

<pre>  signature_for foobar =&gt; (
    positional =&gt; [ Int, Str ],
  );
  
  sub foobar ( $foo, $bar ) {
    ...;
  }
</pre>
<p>You do this:</p>

<pre>  sub foobar {
    my $check = signature( positional =&gt; [ Int, Str ] );
    my ( $foo, $bar ) = $check-&gt;( @_ );
    ...;
  }
</pre>
<p>Or use &quot;state $check&quot; if you know the check will be the same every time.</p> <h3>Functions versus Methods</h3>
<p>For subs which are intended to be called as functions:</p>

<pre>  signature_for my_sub =&gt; ( method =&gt; false, ... );
  
  signature_for my_sub =&gt; ( ... ); # this is the default anyway
</pre>
<p>For subs which are intended to be called as methods on a blessed object:</p>

<pre>  signature_for my_method =&gt; ( method =&gt; Object, ... );
</pre>
<p>And for subs which are intended to be called as methods on a class:</p>

<pre>  signature_for my_method =&gt; ( method =&gt; ClassName, ... );
  
  signature_for my_method =&gt; ( method =&gt; Str, ... );  # faster, less readable
</pre>
<p>The following are also allowed, which indicates that the sub is intended to be called as a method, but you don't want to do type checks on the invocant:</p>

<pre>  signature_for my_method =&gt; ( method =&gt; builtin::true, ... );
  
  signature_for my_method =&gt; ( method =&gt; 1, ... );
</pre>
<p>Shortcuts are available:</p>

<pre>  use Type::Params qw( signature_for_func signature_for_method );
  
  signature_for_func my_function =&gt; ( ... );
  
  signature_for_method my_method =&gt; ( ... );
</pre> <h3>Mixed Named and Positional Parameters</h3>
<p>The &quot;head&quot; and &quot;tail&quot; options allow required positional parameters at the start or end of a named parameter list:</p>

<pre>  signature_for my_func =&gt; (
    head  =&gt; [ Int ],
    named =&gt; [
      foo =&gt; Int,
      bar =&gt; Optional[Int],
      baz =&gt; Optional[Int],
    ],
  );
  
  my_func( 42, foo =&gt; 21 );                 # ok
  my_func( 42, foo =&gt; 21, bar  =&gt; 84 );     # ok
  my_func( 42, foo =&gt; 21, bar  =&gt; 10.5 );   # not ok
  my_func( 42, foo =&gt; 21, quux =&gt; 84 );     # not ok
</pre>
<p>Alternatively, &quot;list_to_named&quot; (see above) may be of use.</p> <h3>Proper Signatures</h3>
<p>Don't you wish your subs could look like this?</p>

<pre>  sub set_name ( Object $self, Str $name ) {
    $self-&gt;{name} = $name;
  }
</pre>
<p>Well; here are a few solutions for sub signatures that work with Type::Tiny...</p>
<p><i>Zydeco</i></p>
<p>Zydeco is a Perl OO syntax toolkit with Type::Tiny support baked in throughout.</p>

<pre>  package MyApp {
    use Zydeco;
    
    class Person {
      has name ( type =&gt; Str );
      
      method rename ( Str $new_name ) {
        printf( &quot;%s will now be called %s\n&quot;, $self-&gt;name, $new_name );
        $self-&gt;name( $new_name );
      }
      
      coerce from Str via {
        $class-&gt;new( name =&gt; $_ )
      }
    }
    
    class Company {
      has owner ( type =&gt; 'Person' );
    }
  }
  
  my $acme = MyApp-&gt;new_company( owner =&gt; &quot;Robert&quot; );
  $acme-&gt;owner-&gt;rename( &quot;Bob&quot; );
</pre>
<p><i>Kavorka</i></p>
<p>Kavorka is a sub signatures implementation written to natively use Type::Utils' &quot;dwim_type&quot; for type constraints, and take advantage of Type::Tiny's features such as inlining, and coercions.</p>

<pre>  method set_name ( Str $name ) {
    $self-&gt;{name} = $name;
  }
</pre>
<p>Kavorka's signatures provide a lot more flexibility, and slightly more speed than Type::Params. (The speed comes from inlining almost all type checks into the body of the sub being declared.)</p>
<p>Kavorka also includes support for type checking of the returned value.</p>
<p>Kavorka can also be used as part of Moops, a larger framework for object oriented programming in Perl.</p>
<p><i>Function::Parameters</i></p>
<p>Function::Parameters offers support for Type::Tiny and MooseX::Types.</p>

<pre>  use Types::Standard qw( Str );
  use Function::Parameters;
  
  method set_name ( Str $name ) {
      $self-&gt;{name} = $name;
  }
</pre>
<p><i>Attribute::Contract</i></p>
<p>Both Kavorka and Function::Parameters require a relatively recent version of Perl. Attribute::Contract supports older versions by using a lot less magic.</p>
<p>You want Attribute::Contract 0.03 or above.</p>

<pre>  use Attribute::Contract -types =&gt; [qw/Object Str/];
  
  sub set_name :ContractRequires(Object, Str) {
      my ($self, $name) = @_;
      $self-&gt;{name} = $name;
  }
</pre>
<p>Attribute::Contract also includes support for type checking of the returned value.</p> <h3>Type::Params versus X</h3>
<p><i>Params::Validate</i></p>
<p>Type::Params is not really a drop-in replacement for Params::Validate; the API differs far too much to claim that. Yet it performs a similar task, so it makes sense to compare them.</p>
<ul> <li>Type::Params will tend to be faster if you've got a sub which is called repeatedly, but may be a little slower than Params::Validate for subs that are only called a few times. This is because it does a bunch of work the first time your sub is called to make subsequent calls a lot faster.</li> <li>Params::Validate doesn't appear to have a particularly natural way of validating a mix of positional and named parameters.</li> <li>Type::Utils allows you to coerce parameters. For example, if you expect a Path::Tiny object, you could coerce it from a string.</li> <li>If you are primarily writing object-oriented code, using Moose or similar, and you are using Type::Tiny type constraints for your attributes, then using Type::Params allows you to use the same constraints for method calls.</li> <li>Type::Params comes bundled with Types::Standard, which provides a much richer vocabulary of types than the type validation constants that come with Params::Validate. For example, Types::Standard provides constraints like &quot;ArrayRef[Int]&quot; (an arrayref of integers), while the closest from Params::Validate is &quot;ARRAYREF&quot;, which you'd need to supplement with additional callbacks if you wanted to check that the arrayref contained integers. <p>Whatsmore, Type::Params doesn't just work with Types::Standard, but also any other Type::Tiny type constraints.</p> </li>
</ul>
<p><i>Params::ValidationCompiler</i></p>
<p>Params::ValidationCompiler does basically the same thing as Type::Params.</p>
<ul> <li>Params::ValidationCompiler and Type::Params are likely to perform fairly similarly. In most cases, recent versions of Type::Params seem to be <i>slightly</i> faster, but except in very trivial cases, you're unlikely to notice the speed difference. Speed probably shouldn't be a factor when choosing between them.</li> <li>Type::Params's syntax is more compact:  <pre>  state $check = signature(
    pos =&gt; [
      Object,
      Optional[Int],
      Slurpy[ArrayRef],
    ],
  );
    </pre> <p>Versus:</p>  <pre>  state $check = validation_for(
    params =&gt; [
      { type =&gt; Object },
      { type =&gt; Int,      optional =&gt; 1 },
      { type =&gt; ArrayRef, slurpy =&gt; 1 },
    ],
  );
    </pre> </li> <li>Params::ValidationCompiler probably has slightly better exceptions.</li>
</ul> <h2>NEXT STEPS</h2>
<p>Here's your next step:</p>
<dl> 
<dt>•</dt> 
<dd>Type::Tiny::Manual::NonOO <p>Type::Tiny in non-object-oriented code.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
