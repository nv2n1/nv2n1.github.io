---
title: "Moose::Util::TypeConstraints(3)"
name: "moose-util-typeconstraints"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-util-typeconstraints/"
description: "Moose::Util::TypeConstraints – Type constraint system for Moose"
---

<p>Moose::Util::TypeConstraints – Type constraint system for Moose</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  use Moose::Util::TypeConstraints;
  subtype 'Natural',
      as 'Int',
      where { $_ &gt; 0 };
  subtype 'NaturalLessThanTen',
      as 'Natural',
      where { $_ &lt; 10 },
      message { "This number ($_) is not less than ten!" };
  coerce 'Num',
      from 'Str',
      via { 0+$_ };
  class_type 'DateTimeClass', { class =&gt; 'DateTime' };
  role_type 'Barks', { role =&gt; 'Some::Library::Role::Barks' };
  enum 'RGBColors', [qw(red green blue)];
  union 'StringOrArray', [qw( String ArrayRef )];
  no Moose::Util::TypeConstraints;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Moose with the ability to create custom type constraints to be used in attribute definition.</p> <h3>Important Caveat</h3>
<p>This is <b>NOT</b> a type system for Perl 5. These are type constraints, and they are not used by Moose unless you tell it to. No type inference is performed, expressions are not typed, etc. etc. etc.</p>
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
  subtype 'DateTime', as 'Object', where { $_-&gt;isa('DateTime') };
</pre> <h3>Default Type Constraints</h3>
<p>This module also provides a simple hierarchy for Perl 5 types, here is that hierarchy represented visually.</p>

<pre>  Any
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
                  ScalarRef[`a]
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
  ScalarRef[Int]   # a reference to an integer
  Maybe[Str]       # value may be a string, may be undefined
</pre>
<p>If Moose finds a name in brackets that it does not recognize as an existing type, it assumes that this is a class name, for example &quot;ArrayRef[DateTime]&quot;.</p>
<p><b>NOTE:</b> Unless you parameterize a type, then it is invalid to include the square brackets. I.e. &quot;ArrayRef[]&quot; will be treated as a new type name, <i>not</i> as a parameterization of &quot;ArrayRef&quot;.</p>
<p><b>NOTE:</b> The &quot;Undef&quot; type constraint for the most part works correctly now, but edge cases may still exist, please use it sparingly.</p>
<p><b>NOTE:</b> The &quot;ClassName&quot; type constraint does a complex package existence check. This means that your class <b>must</b> be loaded for this type constraint to pass.</p>
<p><b>NOTE:</b> The &quot;RoleName&quot; constraint checks a string is a <i>package</i> <i>name</i> which is a role, like 'MyApp::Role::Comparable'.</p> <h3>Type Constraint Naming</h3>
<p>Type names declared via this module can only contain alphanumeric characters, colons (:), and periods (.).</p>
<p>Since the types created by this module are global, it is suggested that you namespace your types just as you would namespace your modules. So instead of creating a <i>Color</i> type for your <b>My::Graphics</b> module, you would call the type <i>My::Graphics::Types::Color</i> instead.</p> <h3>Use with Other Constraint Modules</h3>
<p>This module can play nicely with other constraint modules with some slight tweaking. The &quot;where&quot; clause in types is expected to be a &quot;CODE&quot; reference which checks its first argument and returns a boolean. Since most constraint modules work in a similar way, it should be simple to adapt them to work with Moose.</p>
<p>For instance, this is how you could use it with Declare::Constraints::Simple to declare a completely new type.</p>

<pre>  type 'HashOfArrayOfObjects',
      where {
          IsHashRef(
              -keys   =&gt; HasLength,
              -values =&gt; IsArrayRef(IsObject)
          )-&gt;(@_);
      };
</pre>
<p>For more examples see the <i>t/examples/example_w_DCS.t</i> test file.</p>
<p>Here is an example of using Test::Deep and its non-test related &quot;eq_deeply&quot; function.</p>

<pre>  type 'ArrayOfHashOfBarsAndRandomNumbers',
      where {
          eq_deeply($_,
              array_each(subhashof({
                  bar           =&gt; isa('Bar'),
                  random_number =&gt; ignore()
              })))
        };
</pre>
<p>For a complete example see the <i>t/examples/example_w_TestDeep.t</i> test file.</p> <h3>Error messages</h3>
<p>Type constraints can also specify custom error messages, for when they fail to validate. This is provided as just another coderef, which receives the invalid value in $_, as in:</p>

<pre>  subtype 'PositiveInt',
       as 'Int',
       where { $_ &gt; 0 },
       message { &quot;$_ is not a positive integer!&quot; };
</pre>
<p>If no message is specified, a default message will be used, which indicates which type constraint was being used and what value failed. If Devel::PartialDump (version 0.14 or higher) is installed, it will be used to display the invalid value, otherwise it will just be printed as is.</p> <h2>FUNCTIONS</h2> <h3>Type Constraint Constructors</h3>
<p>The following functions are used to create type constraints. They will also register the type constraints your create in a global registry that is used to look types up by name.</p>
<p>See the &quot;SYNOPSIS&quot; for an example of how to use these.</p>
<p><i>subtype 'Name', as 'Parent', where { } ...</i></p>
<p>This creates a named subtype.</p>
<p>If you provide a parent that Moose does not recognize, it will automatically create a new class type constraint for this name.</p>
<p>When creating a named type, the &quot;subtype&quot; function should either be called with the sugar helpers (&quot;where&quot;, &quot;message&quot;, etc), or with a name and a hashref of parameters:</p>

<pre> subtype( 'Foo', { where =&gt; ..., message =&gt; ... } );
</pre>
<p>The valid hashref keys are &quot;as&quot; (the parent), &quot;where&quot;, &quot;message&quot;, and &quot;inline_as&quot;.</p>
<p><i>subtype as 'Parent', where { } ...</i></p>
<p>This creates an unnamed subtype and will return the type constraint meta-object, which will be an instance of Moose::Meta::TypeConstraint.</p>
<p>When creating an anonymous type, the &quot;subtype&quot; function should either be called with the sugar helpers (&quot;where&quot;, &quot;message&quot;, etc), or with just a hashref of parameters:</p>

<pre> subtype( { where =&gt; ..., message =&gt; ... } );
</pre>
<p><i>class_type ($class, ?$options)</i></p>
<p>Creates a new subtype of &quot;Object&quot; with the name $class and the metaclass Moose::Meta::TypeConstraint::Class.</p>

<pre>  # Create a type called 'Box' which tests for objects which -&gt;isa('Box')
  class_type 'Box';
</pre>
<p>By default, the name of the type and the name of the class are the same, but you can specify both separately.</p>

<pre>  # Create a type called 'Box' which tests for objects which -&gt;isa('ObjectLibrary::Box');
  class_type 'Box', { class =&gt; 'ObjectLibrary::Box' };
</pre>
<p><i>role_type ($role, ?$options)</i></p>
<p>Creates a &quot;Role&quot; type constraint with the name $role and the metaclass Moose::Meta::TypeConstraint::Role.</p>

<pre>  # Create a type called 'Walks' which tests for objects which -&gt;does('Walks')
  role_type 'Walks';
</pre>
<p>By default, the name of the type and the name of the role are the same, but you can specify both separately.</p>

<pre>  # Create a type called 'Walks' which tests for objects which -&gt;does('MooseX::Role::Walks');
  role_type 'Walks', { role =&gt; 'MooseX::Role::Walks' };
</pre>
<p><i>maybe_type ($type)</i></p>
<p>Creates a type constraint for either &quot;undef&quot; or something of the given type.</p>
<p><i>duck_type ($name, \@methods)</i></p>
<p>This will create a subtype of Object and test to make sure the value can() do the methods in &quot;\@methods&quot;.</p>
<p>This is intended as an easy way to accept non-Moose objects that provide a certain interface. If you're using Moose classes, we recommend that you use a &quot;requires&quot;-only Role instead.</p>
<p><i>duck_type (\@methods)</i></p>
<p>If passed an ARRAY reference as the only parameter instead of the $name, &quot;\@methods&quot; pair, this will create an unnamed duck type. This can be used in an attribute definition like so:</p>

<pre>  has 'cache' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; duck_type( [qw( get_set )] ),
  );
</pre>
<p><i>enum ($name, \@values)</i></p>
<p>This will create a basic subtype for a given set of strings. The resulting constraint will be a subtype of &quot;Str&quot; and will match any of the items in &quot;\@values&quot;. It is case sensitive. See the &quot;SYNOPSIS&quot; for a simple example.</p>
<p><b>NOTE:</b> This is not a true proper enum type, it is simply a convenient constraint builder.</p>
<p><i>enum (\@values)</i></p>
<p>If passed an ARRAY reference as the only parameter instead of the $name, &quot;\@values&quot; pair, this will create an unnamed enum. This can then be used in an attribute definition like so:</p>

<pre>  has 'sort_order' =&gt; (
      is  =&gt; 'ro',
      isa =&gt; enum([qw[ ascending descending ]]),
  );
</pre>
<p><i>union ($name, \@constraints)</i></p>
<p>This will create a basic subtype where any of the provided constraints may match in order to satisfy this constraint.</p>
<p><i>union (\@constraints)</i></p>
<p>If passed an ARRAY reference as the only parameter instead of the $name, &quot;\@constraints&quot; pair, this will create an unnamed union. This can then be used in an attribute definition like so:</p>

<pre>  has 'items' =&gt; (
      is =&gt; 'ro',
      isa =&gt; union([qw[ Str ArrayRef ]]),
  );
</pre>
<p>This is similar to the existing string union:</p>

<pre>  isa =&gt; 'Str|ArrayRef'
</pre>
<p>except that it supports anonymous elements as child constraints:</p>

<pre>  has 'color' =&gt; (
    isa =&gt; 'ro',
    isa =&gt; union([ 'Int',  enum([qw[ red green blue ]]) ]),
  );
</pre>
<p><i>as 'Parent'</i></p>
<p>This is just sugar for the type constraint construction syntax.</p>
<p>It takes a single argument, which is the name of a parent type.</p>
<p><i>where { ... }</i></p>
<p>This is just sugar for the type constraint construction syntax.</p>
<p>It takes a subroutine reference as an argument. When the type constraint is tested, the reference is run with the value to be tested in $_. This reference should return true or false to indicate whether or not the constraint check passed.</p>
<p><i>message { ... }</i></p>
<p>This is just sugar for the type constraint construction syntax.</p>
<p>It takes a subroutine reference as an argument. When the type constraint fails, then the code block is run with the value provided in $_. This reference should return a string, which will be used in the text of the exception thrown.</p>
<p><i>inline_as { ... }</i></p>
<p>This can be used to define a &quot;hand optimized&quot; inlinable version of your type constraint.</p>
<p>You provide a subroutine which will be called <i>as a method</i> on a Moose::Meta::TypeConstraint object. It will receive a single parameter, the name of the variable to check, typically something like &quot;$_&quot; or &quot;$_[0]&quot;.</p>
<p>The subroutine should return a code string suitable for inlining. You can assume that the check will be wrapped in parentheses when it is inlined.</p>
<p>The inlined code should include any checks that your type's parent types do. If your parent type constraint defines its own inlining, you can simply use that to avoid repeating code. For example, here is the inlining code for the &quot;Value&quot; type, which is a subtype of &quot;Defined&quot;:</p>

<pre>    sub {
        $_[0]-&gt;parent()-&gt;_inline_check($_[1])
        . ' &amp;&amp; !ref(' . $_[1] . ')'
    }
</pre>
<p><i>type 'Name', where { } ...</i></p>
<p>This creates a base type, which has no parent.</p>
<p>The &quot;type&quot; function should either be called with the sugar helpers (&quot;where&quot;, &quot;message&quot;, etc), or with a name and a hashref of parameters:</p>

<pre>  type( 'Foo', { where =&gt; ..., message =&gt; ... } );
</pre>
<p>The valid hashref keys are &quot;where&quot;, &quot;message&quot;, and &quot;inlined_as&quot;.</p> <h3>Type Constraint Utilities</h3>
<p><i>match_on_type </i><i>$value</i><i> =&gt; ( </i><i>$type</i><i> =&gt; \&amp;action, ... ?\&amp;default )</i></p>
<p>This is a utility function for doing simple type based dispatching similar to match/case in OCaml and case/of in Haskell. It is not as featureful as those languages, nor does not it support any kind of automatic destructuring bind. Here is a simple Perl pretty printer dispatching over the core Moose types.</p>

<pre>  sub ppprint {
      my $x = shift;
      match_on_type $x =&gt; (
          HashRef =&gt; sub {
              my $hash = shift;
              '{ '
                  . (
                  join &quot;, &quot; =&gt; map { $_ . ' =&gt; ' . ppprint( $hash-&gt;{$_} ) }
                      sort keys %$hash
                  ) . ' }';
          },
          ArrayRef =&gt; sub {
              my $array = shift;
              '[ ' . ( join &quot;, &quot; =&gt; map { ppprint($_) } @$array ) . ' ]';
          },
          CodeRef   =&gt; sub {'sub { ... }'},
          RegexpRef =&gt; sub { 'qr/' . $_ . '/' },
          GlobRef   =&gt; sub { '*' . B::svref_2object($_)-&gt;NAME },
          Object    =&gt; sub { $_-&gt;can('to_string') ? $_-&gt;to_string : $_ },
          ScalarRef =&gt; sub { '\\' . ppprint( ${$_} ) },
          Num       =&gt; sub {$_},
          Str       =&gt; sub { '&quot;' . $_ . '&quot;' },
          Undef     =&gt; sub {'undef'},
          =&gt; sub { die &quot;I don't know what $_ is&quot; }
      );
  }
</pre>
<p>Or a simple JSON serializer:</p>

<pre>  sub to_json {
      my $x = shift;
      match_on_type $x =&gt; (
          HashRef =&gt; sub {
              my $hash = shift;
              '{ '
                  . (
                  join &quot;, &quot; =&gt;
                      map { '&quot;' . $_ . '&quot; : ' . to_json( $hash-&gt;{$_} ) }
                      sort keys %$hash
                  ) . ' }';
          },
          ArrayRef =&gt; sub {
              my $array = shift;
              '[ ' . ( join &quot;, &quot; =&gt; map { to_json($_) } @$array ) . ' ]';
          },
          Num   =&gt; sub {$_},
          Str   =&gt; sub { '&quot;' . $_ . '&quot;' },
          Undef =&gt; sub {'null'},
          =&gt; sub { die &quot;$_ is not acceptable json type&quot; }
      );
  }
</pre>
<p>The matcher is done by mapping a $type to an &quot;\&amp;action&quot;. The $type can be either a string type or a Moose::Meta::TypeConstraint object, and &quot;\&amp;action&quot; is a subroutine reference. This function will dispatch on the first match for $value. It is possible to have a catch-all by providing an additional subroutine reference as the final argument to &quot;match_on_type&quot;.</p> <h3>Type Coercion Constructors</h3>
<p>You can define coercions for type constraints, which allow you to automatically transform values to something valid for the type constraint. If you ask your accessor to coerce by adding the option &quot;coerce =&gt; 1&quot;, then Moose will run the type-coercion code first, followed by the type constraint check. This feature should be used carefully as it is very powerful and could easily take off a limb if you are not careful.</p>
<p>See the &quot;SYNOPSIS&quot; for an example of how to use these.</p>
<p><i>coerce 'Name', from 'OtherName', via { ... }</i></p>
<p>This defines a coercion from one type to another. The &quot;Name&quot; argument is the type you are coercing <i>to</i>.</p>
<p>To define multiple coercions, supply more sets of from/via pairs:</p>

<pre>  coerce 'Name',
    from 'OtherName', via { ... },
    from 'ThirdName', via { ... };
</pre>
<p><i>from 'OtherName'</i></p>
<p>This is just sugar for the type coercion construction syntax.</p>
<p>It takes a single type name (or type object), which is the type being coerced <i>from</i>.</p>
<p><i>via { ... }</i></p>
<p>This is just sugar for the type coercion construction syntax.</p>
<p>It takes a subroutine reference. This reference will be called with the value to be coerced in $_. It is expected to return a new value of the proper type for the coercion.</p> <h3>Creating and Finding Type Constraints</h3>
<p>These are additional functions for creating and finding type constraints. Most of these functions are not available for importing. The ones that are importable as specified.</p>
<p><i>find_type_constraint($type_name)</i></p>
<p>This function can be used to locate the Moose::Meta::TypeConstraint object for a named type.</p>
<p>This function is importable.</p>
<p><i>register_type_constraint($type_object)</i></p>
<p>This function will register a Moose::Meta::TypeConstraint with the global type registry.</p>
<p>This function is importable.</p>
<p><i>normalize_type_constraint_name($type_constraint_name)</i></p>
<p>This method takes a type constraint name and returns the normalized form. This removes any whitespace in the string.</p>
<p><i>create_type_constraint_union($pipe_separated_types | </i><i>@type_constraint_names</i><i>)</i></p>
<p><i>create_named_type_constraint_union($name, </i><i>$pipe_separated_types</i><i> | </i><i>@type_constraint_names</i><i>)</i></p>
<p>This can take a union type specification like 'Int|ArrayRef[Int]', or a list of names. It returns a new Moose::Meta::TypeConstraint::Union object.</p>
<p><i>create_parameterized_type_constraint($type_name)</i></p>
<p>Given a $type_name in the form of 'BaseType[ContainerType]', this will create a new Moose::Meta::TypeConstraint::Parameterized object. The &quot;BaseType&quot; must already exist as a parameterizable type.</p>
<p><i>create_class_type_constraint($class, </i><i>$options</i><i>)</i></p>
<p>Given a class name this function will create a new Moose::Meta::TypeConstraint::Class object for that class name.</p>
<p>The $options is a hash reference that will be passed to the Moose::Meta::TypeConstraint::Class constructor (as a hash).</p>
<p><i>create_role_type_constraint($role, </i><i>$options</i><i>)</i></p>
<p>Given a role name this function will create a new Moose::Meta::TypeConstraint::Role object for that role name.</p>
<p>The $options is a hash reference that will be passed to the Moose::Meta::TypeConstraint::Role constructor (as a hash).</p>
<p><i>create_enum_type_constraint($name, </i><i>$values</i><i>)</i></p>
<p>Given a enum name this function will create a new Moose::Meta::TypeConstraint::Enum object for that enum name.</p>
<p><i>create_duck_type_constraint($name, </i><i>$methods</i><i>)</i></p>
<p>Given a duck type name this function will create a new Moose::Meta::TypeConstraint::DuckType object for that enum name.</p>
<p><i>find_or_parse_type_constraint($type_name)</i></p>
<p>Given a type name, this first attempts to find a matching constraint in the global registry.</p>
<p>If the type name is a union or parameterized type, it will create a new object of the appropriate, but if given a &quot;regular&quot; type that does not yet exist, it simply returns false.</p>
<p>When given a union or parameterized type, the member or base type must already exist.</p>
<p>If it creates a new union or parameterized type, it will add it to the global registry.</p>
<p><i>find_or_create_isa_type_constraint($type_name)</i></p>
<p><i>find_or_create_does_type_constraint($type_name)</i></p>
<p>These functions will first call &quot;find_or_parse_type_constraint&quot;. If that function does not return a type, a new type object will be created.</p>
<p>The &quot;isa&quot; variant will use &quot;create_class_type_constraint&quot; and the &quot;does&quot; variant will use &quot;create_role_type_constraint&quot;.</p>
<p><i>get_type_constraint_registry</i></p>
<p>Returns the Moose::Meta::TypeConstraint::Registry object which keeps track of all type constraints.</p>
<p><i>list_all_type_constraints</i></p>
<p>This will return a list of type constraint names in the global registry. You can then fetch the actual type object using find_type_constraint($type_name).</p>
<p><i>list_all_builtin_type_constraints</i></p>
<p>This will return a list of builtin type constraints, meaning those which are defined in this module. See the &quot;Default Type Constraints&quot; section for a complete list.</p>
<p><i>export_type_constraints_as_functions</i></p>
<p>This will export all the current type constraints as functions into the caller's namespace (Int(), Str(), etc). Right now, this is mostly used for testing, but it might prove useful to others.</p>
<p><i>get_all_parameterizable_types</i></p>
<p>This returns all the parameterizable types that have been registered, as a list of type objects.</p>
<p><i>add_parameterizable_type($type)</i></p>
<p>Adds $type to the list of parameterizable types</p> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
