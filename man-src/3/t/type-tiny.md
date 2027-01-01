---
title: "Type::Tiny(3)"
name: "type-tiny"
section: "3"
letter: "t"
url: "/docs/linux/man/3-type-tiny/"
description: "Type::Tiny – tiny, yet Moo(se)-compatible type constraint"
---

<p>Type::Tiny – tiny, yet Moo(se)-compatible type constraint</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.36;
  
  package Horse {
    use Moo;
    use Types::Standard qw( Str Int Enum ArrayRef Object );
    use Type::Params qw( signature_for );
    use namespace::autoclean;
    
    has name =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Str,
      required =&gt; 1,
    );
    
    has gender =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; Enum[qw( f m )],
    );
    
    has age =&gt; (
      is       =&gt; 'rw',
      isa      =&gt; Int-&gt;where( '$_ &gt;= 0' ),
    );
    
    has children =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; ArrayRef[Object],
      default  =&gt; sub { return [] },
    );
    
    # method signature
    signature_for add_child =&gt; (
      method     =&gt; Object,
      positional =&gt; [ Object ],
    );
    
    sub add_child ( $self, $child ) {
      push $self-&gt;children-&gt;@*, $child;
      return $self;
    }
  }
  
  package main;
  
  my $boldruler = Horse-&gt;new(
    name    =&gt; "Bold Ruler",
    gender  =&gt; 'm',
    age     =&gt; 16,
  );
  
  my $secretariat = Horse-&gt;new(
    name    =&gt; "Secretariat",
    gender  =&gt; 'm',
    age     =&gt; 0,
  );
  
  $boldruler-&gt;add_child( $secretariat );</code></pre><h2>STATUS</h2>
<p>This module is covered by the Type-Tiny stability policy.</p> <h2>DESCRIPTION</h2>
<p>This documents the internals of the Type::Tiny class. Type::Tiny::Manual is a better starting place if you're new.</p>
<p>Type::Tiny is a small class for creating Moose-like type constraint objects which are compatible with Moo, Moose and Mouse.</p>

<pre>   use Scalar::Util qw(looks_like_number);
   use Type::Tiny;
   
   my $NUM = &quot;Type::Tiny&quot;-&gt;new(
      name       =&gt; &quot;Number&quot;,
      constraint =&gt; sub { looks_like_number($_) },
      message    =&gt; sub { &quot;$_ ain't a number&quot; },
   );
   
   package Ermintrude {
      use Moo;
      has favourite_number =&gt; (is =&gt; &quot;ro&quot;, isa =&gt; $NUM);
   }
   
   package Bullwinkle {
      use Moose;
      has favourite_number =&gt; (is =&gt; &quot;ro&quot;, isa =&gt; $NUM);
   }
   
   package Maisy {
      use Mouse;
      has favourite_number =&gt; (is =&gt; &quot;ro&quot;, isa =&gt; $NUM);
   }
</pre>
<p>Type::Tiny conforms to Type::API::Constraint, Type::API::Constraint::Coercible, Type::API::Constraint::Constructor, and Type::API::Constraint::Inlinable.</p>
<p>Maybe now we won't need to have separate MooseX, MouseX and MooX versions of everything? We can but hope...</p> <h3>Constructor</h3>
<dl> 
<dt>new(%attributes)</dt> 
<dd>Moose-style constructor function.</dd>
</dl> <h3>Attributes</h3>
<p>Attributes are named values that may be passed to the constructor. For each attribute, there is a corresponding reader method. For example:</p>

<pre>   my $type = Type::Tiny-&gt;new( name =&gt; &quot;Foo&quot; );
   print $type-&gt;name, &quot;\n&quot;;   # says &quot;Foo&quot;
</pre>
<p><i>Important attributes</i></p>
<p>These are the attributes you are likely to be most interested in providing when creating your own type constraints, and most interested in reading when dealing with type constraint objects.</p>
<dl> 
<dt>&quot;constraint&quot;</dt> 
<dd>Coderef to validate a value ($_) against the type constraint. The coderef will not be called unless the value is known to pass any parent type constraint (see &quot;parent&quot; below). <p>Alternatively, a string of Perl code checking $_ can be passed as a parameter to the constructor, and will be converted to a coderef.</p> <p>Defaults to &quot;sub { 1 }&quot; - i.e. a coderef that passes all values.</p> </dd> 
<dt>&quot;parent&quot;</dt> 
<dd>Optional attribute; parent type constraint. For example, an &quot;Integer&quot; type constraint might have a parent &quot;Number&quot;. <p>If provided, must be a Type::Tiny object.</p> </dd> 
<dt>&quot;inlined&quot;</dt> 
<dd>A coderef which returns a string of Perl code suitable for inlining this type. Optional. <p>(The coderef will be called in list context and can actually return a list of strings which will be joined with &quot;&amp;&amp;&quot;. If the first item on the list is undef, it will be substituted with the type's parent's inline check.)</p> <p>If &quot;constraint&quot; (above) is a coderef generated via Sub::Quote, then Type::Tiny <i>may</i> be able to automatically generate &quot;inlined&quot; for you. If &quot;constraint&quot; (above) is a string, it will be able to.</p> </dd> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the type constraint. These need to conform to certain naming rules (they must begin with an uppercase letter and continue using only letters, digits 0-9 and underscores). <p>Optional; if not supplied will be an anonymous type constraint.</p> </dd> 
<dt>&quot;display_name&quot;</dt> 
<dd>A name to display for the type constraint when stringified. These don't have to conform to any naming rules. Optional; a default name will be calculated from the &quot;name&quot;.</dd> 
<dt>&quot;library&quot;</dt> 
<dd>The package name of the type library this type is associated with. Optional. Informational only: setting this attribute does not install the type into the package.</dd> 
<dt>&quot;deprecated&quot;</dt> 
<dd>Optional boolean indicating whether a type constraint is deprecated. Type::Library will issue a warning if you attempt to import a deprecated type constraint, but otherwise the type will continue to function as normal. There will not be deprecation warnings every time you validate a value, for instance. If omitted, defaults to the parent's deprecation status (or false if there's no parent).</dd> 
<dt>&quot;message&quot;</dt> 
<dd>Coderef that returns an error message when $_ does not validate against the type constraint. Optional (there's a vaguely sensible default.)</dd> 
<dt>&quot;coercion&quot;</dt> 
<dd>A Type::Coercion object associated with this type. <p>Generally speaking this attribute should not be passed to the constructor; you should rely on the default lazily-built coercion object.</p> <p>You may pass &quot;coercion =&gt; 1&quot; to the constructor to inherit coercions from the constraint's parent. (This requires the parent constraint to have a coercion.)</p> <p>If an arrayref is passed to the constructor (&quot;coercion =&gt; [ ... ]&quot;), then the coercion object will be lazily built and this array will be fed to its &quot;add_type_coercions&quot; method. If a coderef is passed to the constructor (&quot;coercion =&gt; sub { ... }&quot;), then the coercion object will be lazily built and this code will be used as a coercion from <b>Any</b>.</p> </dd> 
<dt>&quot;sorter&quot;</dt> 
<dd>A coderef which can be passed two values conforming to this type constraint and returns -1, 0, or 1 to put them in order. Alternatively an arrayref containing a pair of coderefs — a sorter and a pre-processor for the Schwarzian transform. Optional. <p>The idea is to allow for:</p>  <pre>  @sorted = Int-&gt;sort( 2, 1, 11 );    # =&gt; 1, 2, 11
  @sorted = Str-&gt;sort( 2, 1, 11 );    # =&gt; 1, 11, 2
    </pre> </dd> 
<dt>&quot;type_default&quot;</dt> 
<dd>A coderef which returns a sensible default value for this type. For example, for a <b>Counter</b> type, a sensible default might be &quot;0&quot;:  <pre>  my $Size = Type::Tiny-&gt;new(
    name          =&gt; 'Size',
    parent        =&gt; Types::Standard::Enum[ qw( XS S M L XL ) ],
    type_default  =&gt; sub { return 'M'; },
  );
  
  package Tshirt {
    use Moo;
    has size =&gt; (
      is       =&gt; 'ro',
      isa      =&gt; $Size,
      default  =&gt; $Size-&gt;type_default,
    );
  }
    </pre> <p>Child types will inherit a type default from their parent unless the child has a &quot;constraint&quot;. If a type neither has nor inherits a type default, then calling &quot;type_default&quot; will return undef.</p> <p>As a special case, this:</p>  <pre>  $type-&gt;type_default( @args )
    </pre> <p>Will return:</p>  <pre>  sub {
    local $_ = \@args;
    $type-&gt;type_default-&gt;( @_ );
  }
    </pre> <p>Many of the types defined in Types::Standard and other bundled type libraries have type defaults, but discovering them is left as an exercise for the reader.</p> </dd> 
<dt>&quot;my_methods&quot;</dt> 
<dd>Experimental hashref of additional methods that can be called on the type constraint object.</dd> 
<dt>&quot;exception_class&quot;</dt> 
<dd>The class used to throw an exception when a value fails its type check. Defaults to &quot;Error::TypeTiny::Assertion&quot;, which is usually good. This class is expected to provide a &quot;throw_cb&quot; method compatible with the method of that name in Error::TypeTiny. <p>If a parent type constraint has a custom &quot;exception_class&quot;, then this will be &quot;inherited&quot; by its children.</p> </dd>
</dl>
<p><i>Attributes related to parameterizable and parameterized types</i></p>
<p>The following additional attributes are used for parameterizable (e.g. &quot;ArrayRef&quot;) and parameterized (e.g. &quot;ArrayRef[Int]&quot;) type constraints. Unlike Moose, these aren't handled by separate subclasses.</p>
<dl> 
<dt>&quot;constraint_generator&quot;</dt> 
<dd>Coderef that is called when a type constraint is parameterized. When called, it is passed the list of parameters, though any parameter which looks like a foreign type constraint (Moose type constraints, Mouse type constraints, etc, <i>and coderefs(!!!)</i>) is first coerced to a native Type::Tiny object. <p>Note that for compatibility with the Moose API, the base type is <i>not</i> passed to the constraint generator, but can be found in the package variable $Type::Tiny::parameterize_type. The first parameter is also available as $_.</p> <p>Types <i>can</i> be parameterized with an empty parameter list. For example, in Types::Standard, &quot;Tuple&quot; is just an alias for &quot;ArrayRef&quot; but &quot;Tuple[]&quot; will only allow zero-length arrayrefs to pass the constraint. If you wish &quot;YourType&quot; and &quot;YourType[]&quot; to mean the same thing, then do:</p>  <pre> return $Type::Tiny::parameterize_type unless @_;
    </pre> <p>The constraint generator should generate and return a new constraint coderef based on the parameters. Alternatively, the constraint generator can return a fully-formed Type::Tiny object, in which case the &quot;name_generator&quot;, &quot;inline_generator&quot;, and &quot;coercion_generator&quot; attributes documented below are ignored.</p> <p>Optional; providing a generator makes this type into a parameterizable type constraint. If there is no generator, attempting to parameterize the type constraint will throw an exception.</p> </dd> 
<dt>&quot;name_generator&quot;</dt> 
<dd>A coderef which generates a new display_name based on parameters. Called with the same parameters and package variables as the &quot;constraint_generator&quot;. Expected to return a string. <p>Optional; the default is reasonable.</p> </dd> 
<dt>&quot;inline_generator&quot;</dt> 
<dd>A coderef which generates a new inlining coderef based on parameters. Called with the same parameters and package variables as the &quot;constraint_generator&quot;. Expected to return a coderef. <p>Optional.</p> </dd> 
<dt>&quot;coercion_generator&quot;</dt> 
<dd>A coderef which generates a new Type::Coercion object based on parameters. It is passed the parent type, child type, and list of parameters. It should have access to the same package variables as the &quot;constraint_generator&quot;. Expected to return a blessed object. <p>Optional.</p> </dd> 
<dt>&quot;deep_explanation&quot;</dt> 
<dd>This API is not finalized. Coderef used by Error::TypeTiny::Assertion to peek inside parameterized types and figure out why a value doesn't pass the constraint.</dd> 
<dt>&quot;parameters&quot;</dt> 
<dd>In parameterized types, returns an arrayref of the parameters.</dd>
</dl>
<p><i>Lazy generated attributes</i></p>
<p>The following attributes should not be usually passed to the constructor; unless you're doing something especially unusual, you should rely on the default lazily-built return values.</p>
<dl> 
<dt>&quot;compiled_check&quot;</dt> 
<dd>Coderef to validate a value ($_[0]) against the type constraint. This coderef is expected to also handle all validation for the parent type constraints.</dd> 
<dt>&quot;definition_context&quot;</dt> 
<dd>Hashref of information indicating where the type constraint was originally defined. Type::Tiny will generate this based on &quot;caller&quot; if you do not supply it. The hashref will ordinarily contain keys &quot;package&quot;, &quot;file&quot;, and &quot;line&quot;. <p>For parameterized types and compound types (e.g. unions and intersections), this may not be especially meaningful information.</p> </dd> 
<dt>&quot;complementary_type&quot;</dt> 
<dd>A complementary type for this type. For example, the complementary type for an integer type would be all things that are not integers, including floating point numbers, but also alphabetic strings, arrayrefs, filehandles, etc.</dd> 
<dt>&quot;moose_type&quot;, &quot;mouse_type&quot;</dt> 
<dd>Objects equivalent to this type constraint, but as a Moose::Meta::TypeConstraint or Mouse::Meta::TypeConstraint. <p>It should rarely be necessary to obtain a Moose::Meta::TypeConstraint object from Type::Tiny because the Type::Tiny object itself should be usable pretty much anywhere a Moose::Meta::TypeConstraint is expected.</p> </dd>
</dl> <h3>Methods</h3>
<p><i>Predicate methods</i></p>
<p>These methods return booleans indicating information about the type constraint. They are each tightly associated with a particular attribute. (See &quot;Attributes&quot;.)</p>
<dl> 
<dt>&quot;has_parent&quot;, &quot;has_library&quot;, &quot;has_inlined&quot;, &quot;has_constraint_generator&quot;, &quot;has_inline_generator&quot;, &quot;has_coercion_generator&quot;, &quot;has_parameters&quot;, &quot;has_message&quot;, &quot;has_deep_explanation&quot;, &quot;has_sorter&quot;</dt> 
<dd>Simple Moose-style predicate methods indicating the presence or absence of an attribute.</dd> 
<dt>&quot;has_coercion&quot;</dt> 
<dd>Predicate method with a little extra DWIM. Returns false if the coercion is a no-op.</dd> 
<dt>&quot;is_anon&quot;</dt> 
<dd>Returns true iff the type constraint does not have a &quot;name&quot;.</dd> 
<dt>&quot;is_parameterized&quot;, &quot;is_parameterizable&quot;</dt> 
<dd>Indicates whether a type has been parameterized (e.g. &quot;ArrayRef[Int]&quot;) or could potentially be (e.g. &quot;ArrayRef&quot;).</dd> 
<dt>&quot;has_parameterized_from&quot;</dt> 
<dd>Useless alias for &quot;is_parameterized&quot;.</dd>
</dl>
<p><i>Validation and coercion</i></p>
<p>The following methods are used for coercing and validating values against a type constraint:</p>
<dl> 
<dt>check($value)</dt> 
<dd>Returns true iff the value passes the type constraint.</dd> 
<dt>validate($value)</dt> 
<dd>Returns the error message for the value; returns an explicit undef if the value passes the type constraint.</dd> 
<dt>assert_valid($value)</dt> 
<dd>Like check($value) but dies if the value does not pass the type constraint. <p>Yes, that's three very similar methods. Blame Moose::Meta::TypeConstraint whose API I'm attempting to emulate. :-)</p> </dd> 
<dt>assert_return($value)</dt> 
<dd>Like assert_valid($value) but returns the value if it passes the type constraint. <p>This seems a more useful behaviour than assert_valid($value). I would have just changed assert_valid($value) to do this, except that there are edge cases where it could break Moose compatibility.</p> </dd> 
<dt>get_message($value)</dt> 
<dd>Returns the error message for the value; even if the value passes the type constraint.</dd> 
<dt>&quot;validate_explain($value, $varname)&quot;</dt> 
<dd>Like &quot;validate&quot; but instead of a string error message, returns an arrayref of strings explaining the reasoning why the value does not meet the type constraint, examining parent types, etc. <p>The $varname is an optional string like '$foo' indicating the name of the variable being checked.</p> </dd> 
<dt>coerce($value)</dt> 
<dd>Attempt to coerce $value to this type, returning the original value otherwise.</dd> 
<dt>check_coerce($value)</dt> 
<dd>Attempt to coerce $value to this type, returning undef otherwise.</dd> 
<dt>assert_coerce($value)</dt> 
<dd>Attempt to coerce $value to this type. Throws an exception if this is not possible.</dd>
</dl>
<p><i>Child type constraint creation and parameterization</i></p>
<p>These methods generate new type constraint objects that inherit from the constraint they are called upon:</p>
<dl> 
<dt>create_child_type(%attributes)</dt> 
<dd>Construct a new Type::Tiny object with this object as its parent.</dd> 
<dt>where($coderef)</dt> 
<dd>Shortcut for creating an anonymous child type constraint. Use it like &quot;HashRef-&gt;where(sub { exists($_-&gt;{name}) })&quot;. That said, you can get a similar result using overloaded &quot;&amp;&quot;:  <pre>   HashRef &amp; sub { exists($_-&gt;{name}) }
    </pre> <p>Like the &quot;constraint&quot; attribute, this will accept a string of Perl code:</p>  <pre>   HashRef-&gt;where('exists($_-&gt;{name})')
    </pre> </dd> 
<dt>&quot;child_type_class&quot;</dt> 
<dd>The class that create_child_type will construct by default.</dd> 
<dt>parameterize(@parameters)</dt> 
<dd>Creates a new parameterized type; throws an exception if called on a non-parameterizable type.</dd> 
<dt>of(@parameters)</dt> 
<dd>A cute alias for &quot;parameterize&quot;. Use it like &quot;ArrayRef-&gt;of(Int)&quot;.</dd> 
<dt>&quot;plus_coercions($type1, $code1, ...)&quot;</dt> 
<dd>Shorthand for creating a new child type constraint with the same coercions as this one, but then adding some extra coercions (at a higher priority than the existing ones).</dd> 
<dt>&quot;plus_fallback_coercions($type1, $code1, ...)&quot;</dt> 
<dd>Like &quot;plus_coercions&quot;, but added at a lower priority.</dd> 
<dt>&quot;minus_coercions($type1, ...)&quot;</dt> 
<dd>Shorthand for creating a new child type constraint with fewer type coercions.</dd> 
<dt>&quot;no_coercions&quot;</dt> 
<dd>Shorthand for creating a new child type constraint with no coercions at all.</dd>
</dl>
<p><i>Type relationship introspection methods</i></p>
<p>These methods allow you to determine a type constraint's relationship to other type constraints in an organised hierarchy:</p>
<dl> 
<dt>equals($other), is_subtype_of($other), is_supertype_of($other), is_a_type_of($other)</dt> 
<dd>Compare two types. See Moose::Meta::TypeConstraint for what these all mean. (OK, Moose doesn't define &quot;is_supertype_of&quot;, but you get the idea, right?) <p>Note that these have a slightly DWIM side to them. If you create two Type::Tiny::Class objects which test the same class, they're considered equal. And:</p>  <pre>   my $subtype_of_Num = Types::Standard::Num-&gt;create_child_type;
   my $subtype_of_Int = Types::Standard::Int-&gt;create_child_type;
   $subtype_of_Int-&gt;is_subtype_of( $subtype_of_Num );  # true
    </pre> </dd> 
<dt>strictly_equals($other), is_strictly_subtype_of($other), is_strictly_supertype_of($other), is_strictly_a_type_of($other)</dt> 
<dd>Stricter versions of the type comparison functions. These only care about explicit inheritance via &quot;parent&quot;.  <pre>   my $subtype_of_Num = Types::Standard::Num-&gt;create_child_type;
   my $subtype_of_Int = Types::Standard::Int-&gt;create_child_type;
   $subtype_of_Int-&gt;is_strictly_subtype_of( $subtype_of_Num );  # false
    </pre> </dd> 
<dt>&quot;parents&quot;</dt> 
<dd>Returns a list of all this type constraint's ancestor constraints. For example, if called on the &quot;Str&quot; type constraint would return the list &quot;(Value, Defined, Item, Any)&quot;. <p><i>Due to a historical misunderstanding, this differs from the Moose</i> <i>implementation of the </i><i>&quot;parents&quot;</i><i> method. In Moose, </i><i>&quot;parents&quot;</i><i> only returns the</i> <i>immediate parent type constraints, and because type constraints only have</i> <i>one immediate parent, this is effectively an alias for </i><i>&quot;parent&quot;</i><i>. The</i> <i>extension module MooseX::Meta::TypeConstraint::Intersection is the only</i> <i>place where multiple type constraints are returned; and they are returned</i> <i>as an arrayref in violation of the base class' documentation. I'm keeping</i> <i>my behaviour as it seems more useful.</i></p> </dd> 
<dt>find_parent($coderef)</dt> 
<dd>Loops through the parent type constraints <i>including the invocant</i> <i>itself</i> and returns the nearest ancestor type constraint where the coderef evaluates to true. Within the coderef the ancestor currently being checked is $_. Returns undef if there is no match. <p>In list context also returns the number of type constraints which had been looped through before the matching constraint was found.</p> </dd> 
<dt>&quot;find_constraining_type&quot;</dt> 
<dd>Finds the nearest ancestor type constraint (including the type itself) which has a &quot;constraint&quot; coderef. <p>Equivalent to:</p>  <pre>   $type-&gt;find_parent(sub { not $_-&gt;_is_null_constraint })
    </pre> </dd> 
<dt>&quot;coercibles&quot;</dt> 
<dd>Return a type constraint which is the union of type constraints that can be coerced to this one (including this one). If this type constraint has no coercions, returns itself.</dd> 
<dt>&quot;type_parameter&quot;</dt> 
<dd>In parameterized type constraints, returns the first item on the list of parameters; otherwise returns undef. For example:  <pre>   ( ArrayRef[Int] )-&gt;type_parameter;    # returns Int
   ( ArrayRef[Int] )-&gt;parent;            # returns ArrayRef
    </pre> <p>Note that parameterizable type constraints can perfectly legitimately take multiple parameters (several of the parameterizable type constraints in Types::Standard do). This method only returns the first such parameter. &quot;Attributes related to parameterizable and parameterized types&quot; documents the &quot;parameters&quot; attribute, which returns an arrayref of all the parameters.</p> </dd> 
<dt>&quot;parameterized_from&quot;</dt> 
<dd>Harder to spell alias for &quot;parent&quot; that only works for parameterized types.</dd>
</dl>
<p><i>Hint for people subclassing Type::Tiny:</i> Since version 1.006000, the methods for determining subtype, supertype, and type equality should <i>not</i> be overridden in subclasses of Type::Tiny. This is because of the problem of diamond inheritance. If X and Y are both subclasses of Type::Tiny, they <i>both</i> need to be consulted to figure out how type constraints are related; not just one of them should be overriding these methods. See the source code for Type::Tiny::Enum for an example of how subclasses can give hints about type relationships to Type::Tiny. Summary: push a coderef onto @Type::Tiny::CMP. This coderef will be passed two type constraints. It should then return one of the constants Type::Tiny::CMP_SUBTYPE (first type is a subtype of second type), Type::Tiny::CMP_SUPERTYPE (second type is a subtype of first type), Type::Tiny::CMP_EQUAL (the two types are exactly the same), Type::Tiny::CMP_EQUIVALENT (the two types are effectively the same), or Type::Tiny::CMP_UNKNOWN (your coderef couldn't establish any relationship).</p>
<p><i>Type relationship introspection function</i></p>
<dl> 
<dt>&quot;Type::Tiny::cmp($type1, $type2)&quot;</dt> 
<dd>The subtype/supertype relationship between types results in a partial ordering of type constraints. <p>This function will return one of the constants: Type::Tiny::CMP_SUBTYPE (first type is a subtype of second type), Type::Tiny::CMP_SUPERTYPE (second type is a subtype of first type), Type::Tiny::CMP_EQUAL (the two types are exactly the same), Type::Tiny::CMP_EQUIVALENT (the two types are effectively the same), or Type::Tiny::CMP_UNKNOWN (couldn't establish any relationship). In numeric contexts, these evaluate to -1, 1, 0, 0, and 0, making it potentially usable with &quot;sort&quot; (though you may need to silence warnings about treating the empty string as a numeric value).</p> </dd>
</dl>
<p><i>List processing methods</i></p>
<dl> 
<dt>grep(@list)</dt> 
<dd>Filters a list to return just the items that pass the type check.  <pre>  @integers = Int-&gt;grep(@list);
    </pre> </dd> 
<dt>first(@list)</dt> 
<dd>Filters the list to return the first item on the list that passes the type check, or undef if none do.  <pre>  $first_lady = Woman-&gt;first(@people);
    </pre> </dd> 
<dt>map(@list)</dt> 
<dd>Coerces a list of items. Only works on types which have a coercion.  <pre>  @truths = Bool-&gt;map(@list);
    </pre> </dd> 
<dt>sort(@list)</dt> 
<dd>Sorts a list of items according to the type's preferred sorting mechanism, or if the type doesn't have a sorter coderef, uses the parent type. If no ancestor type constraint has a sorter, throws an exception. The &quot;Str&quot;, &quot;StrictNum&quot;, &quot;LaxNum&quot;, and &quot;Enum&quot; type constraints include sorters.  <pre>  @sorted_numbers = Num-&gt;sort( Num-&gt;grep(@list) );
    </pre> </dd> 
<dt>rsort(@list)</dt> 
<dd>Like &quot;sort&quot; but backwards.</dd> 
<dt>any(@list)</dt> 
<dd>Returns true if any of the list match the type.  <pre>  if ( Int-&gt;any(@numbers) ) {
    say &quot;there was at least one integer&quot;;
  }
    </pre> </dd> 
<dt>all(@list)</dt> 
<dd>Returns true if all of the list match the type.  <pre>  if ( Int-&gt;all(@numbers) ) {
    say &quot;they were all integers&quot;;
  }
    </pre> </dd> 
<dt>assert_any(@list)</dt> 
<dd>Like &quot;any&quot; but instead of returning a boolean, returns the entire original list if any item on it matches the type, and dies if none does.</dd> 
<dt>assert_all(@list)</dt> 
<dd>Like &quot;all&quot; but instead of returning a boolean, returns the original list if all items on it match the type, but dies as soon as it finds one that does not.</dd>
</dl>
<p><i>Inlining methods</i></p>
<p>The following methods are used to generate strings of Perl code which may be pasted into stringy &quot;eval&quot;uated subs to perform type checks:</p>
<dl> 
<dt>&quot;can_be_inlined&quot;</dt> 
<dd>Returns boolean indicating if this type can be inlined.</dd> 
<dt>inline_check($varname)</dt> 
<dd>Creates a type constraint check for a particular variable as a string of Perl code. For example:  <pre>   print( Types::Standard::Num-&gt;inline_check('$foo') );
    </pre> <p>prints the following output:</p>  <pre>   (!ref($foo) &amp;&amp; Scalar::Util::looks_like_number($foo))
    </pre> <p>For Moose-compat, there is an alias &quot;_inline_check&quot; for this method.</p> </dd> 
<dt>inline_assert($varname)</dt> 
<dd>Much like &quot;inline_check&quot; but outputs a statement of the form:  <pre>   ... or die ...;
    </pre> <p>Can also be called line &quot;inline_assert($varname, $typevarname, %extras)&quot;. In this case, it will generate a string of code that may include $typevarname which is supposed to be the name of a variable holding the type itself. (This is kinda complicated, but it allows a useful string to still be produced if the type is not inlineable.) The %extras are additional options to be passed to Error::TypeTiny::Assertion's constructor and must be key-value pairs of strings only, no references or undefs.</p> </dd>
</dl>
<p><i>Other methods</i></p>
<dl> 
<dt>&quot;qualified_name&quot;</dt> 
<dd>For non-anonymous type constraints that have a library, returns a qualified &quot;MyLib::MyType&quot; sort of name. Otherwise, returns the same as &quot;name&quot;.</dd> 
<dt>isa($class), can($method), AUTOLOAD(@args)</dt> 
<dd>If Moose is loaded, then the combination of these methods is used to mock a Moose::Meta::TypeConstraint. <p>If Mouse is loaded, then &quot;isa&quot; mocks Mouse::Meta::TypeConstraint.</p> </dd> 
<dt>DOES($role)</dt> 
<dd>Overridden to advertise support for various roles. <p>See also Type::API::Constraint, etc.</p> </dd> 
<dt>&quot;TIESCALAR&quot;, &quot;TIEARRAY&quot;, &quot;TIEHASH&quot;</dt> 
<dd>These are provided as hooks that wrap Type::Tie. They allow the following to work:  <pre>   use Types::Standard qw(Int);
   tie my @list, Int;
   push @list, 123, 456;   # ok
   push @list, &quot;Hello&quot;;    # dies
    </pre> </dd> 
<dt>exportables( $base_name )</dt> 
<dd>Returns a list of the functions a type library should export if it contains this type constraint. <p>Example:</p>  <pre>  [
    { name =&gt; 'Int',        tags =&gt; [ 'types' ],  code =&gt; sub { ... } },
    { name =&gt; 'is_Int',     tags =&gt; [ 'is' ],     code =&gt; sub { ... } },
    { name =&gt; 'assert_Int', tags =&gt; [ 'assert' ], code =&gt; sub { ... } },
    { name =&gt; 'to_Int',     tags =&gt; [ 'to' ],     code =&gt; sub { ... } },
  ]
    </pre> <p>$base_name is optional, but allows you to get a list of exportables using a specific name. This is useful if the type constraint has a name which wouldn't be a legal Perl function name.</p> </dd> 
<dt>&quot;exportables_by_tag( $tag, $base_name )&quot;</dt> 
<dd>Filters &quot;exportables&quot; by a specific tag name. In list context, returns all matching exportables. In scalar context returns a single matching exportable and dies if multiple exportables match, or none do!</dd>
</dl>
<p>The following methods exist for Moose/Mouse compatibility, but do not do anything useful.</p>
<dl> 
<dt>&quot;compile_type_constraint&quot;</dt> 
 
<dt>&quot;hand_optimized_type_constraint&quot;</dt> 
 
<dt>&quot;has_hand_optimized_type_constraint&quot;</dt> 
 
<dt>&quot;inline_environment&quot;</dt> 
 
<dt>&quot;meta&quot;</dt> 

</dl> <h3>Other Functions</h3>
<dl> 
<dt>•</dt> 
<dd>&quot;check_parameter_count_for_parameterized_type( $lib, $typename, $args, $max, $min )&quot; <p>Utility function used by some types from Types::Standard, etc.</p> <p>Will throw a Error::TypeTiny::WrongNumberOfParameters exception referencing &quot;$lib::\$typename\[]&quot; if $args is greater than $max or less than $min, if they're defined. If $args is an arrayref, will use the length of the array.</p> </dd>
</dl> <h3>Overloading</h3>
<ul> <li>Stringification is overloaded to return the qualified name.</li> <li>Boolification is overloaded to always return true.</li> <li>Coderefification is overloaded to call &quot;assert_return&quot;.</li> <li>On Perl 5.10.1 and above, smart match is overloaded to call &quot;check&quot;.</li> <li>The &quot;==&quot; operator is overloaded to call &quot;equals&quot;.</li> <li>The &quot;&lt;&quot; and &quot;&gt;&quot; operators are overloaded to call &quot;is_subtype_of&quot; and &quot;is_supertype_of&quot;.</li> <li>The &quot;~&quot; operator is overloaded to call &quot;complementary_type&quot;.</li> <li>The &quot;|&quot; operator is overloaded to build a union of two type constraints. See Type::Tiny::Union.</li> <li>The &quot;&amp;&quot; operator is overloaded to build the intersection of two type constraints. See Type::Tiny::Intersection.</li> <li>The &quot;/&quot; operator provides magical Devel::StrictMode support. If $ENV{PERL_STRICT} (or a few other environment variables) is true, then it returns the left operand. Normally it returns the right operand.</li>
</ul>
<p>Previous versions of Type::Tiny would overload the &quot;+&quot; operator to call &quot;plus_coercions&quot; or &quot;plus_fallback_coercions&quot; as appropriate. Support for this was dropped after 0.040.</p> <h3>Constants</h3>
<dl> 
<dt>&quot;Type::Tiny::SUPPORT_SMARTMATCH&quot;</dt> 
<dd>Indicates whether the smart match overload is supported on your version of Perl.</dd>
</dl> <h3>Package Variables</h3>
<dl> 
<dt>$Type::Tiny::DD</dt> 
<dd>This undef by default but may be set to a coderef that Type::Tiny and related modules will use to dump data structures in things like error messages. <p>Otherwise Type::Tiny uses it's own routine to dump data structures. $DD may then be set to a number to limit the lengths of the dumps. (Default limit is 72.)</p> <p>This is a package variable (rather than get/set class methods) to allow for easy localization.</p> </dd> 
<dt>$Type::Tiny::AvoidCallbacks</dt> 
<dd>If this variable is set to true (you should usually do it in a &quot;local&quot; scope), it acts as a hint for type constraints, when generating inlined code, to avoid making any callbacks to variables and functions defined outside the inlined code itself. <p>This should have the effect that &quot;$type-&gt;inline_check('$foo')&quot; will return a string of code capable of checking the type on Perl installations that don't have Type::Tiny installed. This is intended to allow Type::Tiny to be used with things like Mite.</p> <p>The variable works on the honour system. Types need to explicitly check it and decide to generate different code based on its truth value. The bundled types in Types::Standard, Types::Common::Numeric, and Types::Common::String all do. (<b>StrMatch</b> is sometimes unable to, and will issue a warning if it needs to rely on callbacks when asked not to.)</p> <p>Most normal users can ignore this.</p> </dd> 
<dt>$Type::Tiny::SafePackage</dt> 
<dd>This is the string &quot;package Type::Tiny;&quot; which is sometimes inserted into strings of inlined code to avoid namespace clashes. In most cases, you do not need to change this. However, if you are inlining type constraint code, saving that code into Perl modules, and uploading them to CPAN, you may wish to change it to avoid problems with the CPAN indexer. Most normal users of Type::Tiny do not need to be aware of this.</dd>
</dl> <h3>Environment</h3>
<dl> 
<dt>&quot;PERL_TYPE_TINY_XS&quot;</dt> 
<dd>Currently this has more effect on Types::Standard than Type::Tiny. In future it may be used to trigger or suppress the loading XS implementations of parts of Type::Tiny.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-type-tiny/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>The Type::Tiny homepage &lt;https://typetiny.toby.ink/&gt;.</p>
<p>Type::Tiny::Manual, Type::API.</p>
<p>Type::Library, Type::Utils, Types::Standard, Type::Coercion.</p>
<p>Type::Tiny::Class, Type::Tiny::Role, Type::Tiny::Duck, Type::Tiny::Enum, Type::Tiny::Union, Type::Tiny::Intersection.</p>
<p>Moose::Meta::TypeConstraint, Mouse::Meta::TypeConstraint.</p>
<p>Type::Params.</p>
<p>Type::Tiny on GitHub &lt;https://github.com/tobyink/p5-type-tiny&gt;, Type::Tiny on Travis-CI &lt;https://travis-ci.com/tobyink/p5-type-tiny&gt;, Type::Tiny on AppVeyor &lt;https://ci.appveyor.com/project/tobyink/p5-type-tiny&gt;, Type::Tiny on Codecov &lt;https://codecov.io/gh/tobyink/p5-type-tiny&gt;, Type::Tiny on Coveralls &lt;https://coveralls.io/github/tobyink/p5-type-tiny&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>THANKS</h2>
<p>Thanks to Matt S Trout for advice on Moo integration.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2013-2014, 2017-2025 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
