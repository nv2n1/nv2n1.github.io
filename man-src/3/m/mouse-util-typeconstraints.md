---
title: "Mouse::Util::TypeConstraints(3)"
name: "mouse-util-typeconstraints"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mouse-util-typeconstraints/"
description: "Mouse::Util::TypeConstraints – Type constraint system for Mouse"
---

<p>Mouse::Util::TypeConstraints – Type constraint system for Mouse</p> <h2>VERSION</h2>
<p>This document describes Mouse version v2.6.2</p> <h3>SYNOPSIS</h3>
<pre>  use Mouse::Util::TypeConstraints;
  subtype 'Natural'
      =&gt; as 'Int'
      =&gt; where { $_ &gt; 0 };
  subtype 'NaturalLessThanTen'
      =&gt; as 'Natural'
      =&gt; where { $_ &lt; 10 }
      =&gt; message { &quot;This number ($_) is not less than ten!&quot; };
  coerce 'Num'
      =&gt; from 'Str'
        =&gt; via { 0+$_ };
  enum 'RGBColors' =&gt; qw(red green blue);
  no Mouse::Util::TypeConstraints;
</pre> <h2>DESCRIPTION</h2>
<p>This module provides Mouse with the ability to create custom type constraints to be used in attribute definition.</p> <h3>Important Caveat</h3>
<p>This is <b>NOT</b> a type system for Perl 5. These are type constraints, and they are not used by Mouse unless you tell it to. No type inference is performed, expressions are not typed, etc. etc. etc.</p>
<p>A type constraint is at heart a small &quot;check if a value is valid&quot; function. A constraint can be associated with an attribute. This simplifies parameter validation, and makes your code clearer to read, because you can refer to constraints by name.</p> <h3>Slightly Less Important Caveat</h3>
<p>It is <b>always</b> a good idea to quote your type names.</p>
<p>This prevents Perl from trying to execute the call as an indirect object call. This can be an issue when you have a subtype with the same name as a valid class.</p>
<p>For instance:</p>

<pre>  subtype DateTime =&gt; as Object =&gt; where { $_-&gt;isa('DateTime') };
</pre>
<p>will <i>just work</i>, while this:</p>

<pre>  use DateTime;
  subtype DateTime =&gt; as Object =&gt; where { $_-&gt;isa('DateTime') };
</pre>
<p>will fail silently and cause many headaches. The simple way to solve this, as well as future proof your subtypes from classes which have yet to have been created, is to quote the type name:</p>

<pre>  use DateTime;
  subtype 'DateTime' =&gt; as 'Object' =&gt; where { $_-&gt;isa('DateTime') };
</pre> <h3>Default Type Constraints</h3>
<p>This module also provides a simple hierarchy for Perl 5 types, here is that hierarchy represented visually.</p>

<pre> Any
  Item
      Bool
      Maybe[`a]
      Undef
      Defined
          Value
              Str
                  Num
                      Int
                  ClassName
                  RoleName
          Ref
              ScalarRef
              ArrayRef[`a]
              HashRef[`a]
              CodeRef
              RegexpRef
              GlobRef
                  FileHandle
              Object
</pre>
<p><b>NOTE:</b> Any type followed by a type parameter &quot;[`a]&quot; can be parameterized, this means you can say:</p>

<pre>  ArrayRef[Int]    # an array of integers
  HashRef[CodeRef] # a hash of str to CODE ref mappings
  Maybe[Str]       # value may be a string, may be undefined
</pre>
<p>If Mouse finds a name in brackets that it does not recognize as an existing type, it assumes that this is a class name, for example &quot;ArrayRef[DateTime]&quot;.</p>
<p><b>NOTE:</b> The &quot;Undef&quot; type constraint for the most part works correctly now, but edge cases may still exist, please use it sparingly.</p>
<p><b>NOTE:</b> The &quot;ClassName&quot; type constraint does a complex package existence check. This means that your class <b>must</b> be loaded for this type constraint to pass.</p>
<p><b>NOTE:</b> The &quot;RoleName&quot; constraint checks a string is a <i>package</i> <i>name</i> which is a role, like 'MyApp::Role::Comparable'. The &quot;Role&quot; constraint checks that an <i>object does</i> the named role.</p> <h3>Type Constraint Naming</h3>
<p>Type name declared via this module can only contain alphanumeric characters, colons (:), and periods (.).</p>
<p>Since the types created by this module are global, it is suggested that you namespace your types just as you would namespace your modules. So instead of creating a <i>Color</i> type for your <b>My::Graphics</b> module, you would call the type <i>My::Graphics::Types::Color</i> instead.</p> <h3>Use with Other Constraint Modules</h3>
<p>This module can play nicely with other constraint modules with some slight tweaking. The &quot;where&quot; clause in types is expected to be a &quot;CODE&quot; reference which checks it's first argument and returns a boolean. Since most constraint modules work in a similar way, it should be simple to adapt them to work with Mouse.</p>
<p>For instance, this is how you could use it with Declare::Constraints::Simple to declare a completely new type.</p>

<pre>  type 'HashOfArrayOfObjects',
      {
      where =&gt; IsHashRef(
          -keys   =&gt; HasLength,
          -values =&gt; IsArrayRef(IsObject)
      )
  };
</pre>
<p>Here is an example of using Test::Deep and it's non-test related &quot;eq_deeply&quot; function.</p>

<pre>  type 'ArrayOfHashOfBarsAndRandomNumbers'
      =&gt; where {
          eq_deeply($_,
              array_each(subhashof({
                  bar           =&gt; isa('Bar'),
                  random_number =&gt; ignore()
              })))
        };
</pre> <h2>METHODS</h2> <h3>&quot;list_all_builtin_type_constraints -&gt; (Names)&quot;</h3>
<p>Returns the names of builtin type constraints.</p> <h3>&quot;list_all_type_constraints -&gt; (Names)&quot;</h3>
<p>Returns the names of all the type constraints.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;type $name =&gt; where { } ... -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;subtype $name =&gt; as $parent =&gt; where { } ... -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;subtype as $parent =&gt; where { } ... -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;class_type ($class, ?$options) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;role_type ($role, ?$options) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;duck_type($name, @methods | \@methods) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;duck_type(\@methods) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;enum($name, @values | \@values) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;enum (\@values) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 
 
<dt>&quot;coerce $type =&gt; from $another_type, via { }, ...&quot;</dt> 
 
<dt>&quot;find_type_constraint(Type) -&gt; Mouse::Meta::TypeConstraint&quot;</dt> 

</dl> <h2>THANKS</h2>
<p>Much of this documentation was taken from &quot;Moose::Util::TypeConstraints&quot;</p> <h2>SEE ALSO</h2>
<p>Moose::Util::TypeConstraints</p>
