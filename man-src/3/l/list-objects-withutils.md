---
title: "List::Objects::WithUtils(3)"
name: "list-objects-withutils"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils/"
description: "List::Objects::WithUtils – List objects, kitchen sink included"
---

<p>List::Objects::WithUtils – List objects, kitchen sink included</p> <h2>SYNOPSIS</h2>
<pre><code>  ## A small sample; consult the description, below, for links to
  ## extended documentation
  # Import all object constructor functions:
  #   array immarray array_of immarray_of
  #   hash immhash hash_of immhash_of
  use List::Objects::WithUtils;
  # Import all of the above plus autoboxing:
  use List::Objects::WithUtils ':all';
  # Same as above, but shorter:
  use Lowu;
  # Most methods returning lists return new objects; chaining is easy:
  array(qw/ aa Ab bb Bc bc /)
    -&gt;grep(sub { /^b/i })
    -&gt;map(sub  { uc })
    -&gt;uniq
    -&gt;all;   # ( 'BB', 'BC' )
  # Useful utilities from other list modules are available:
  my $want_idx = array(
    +{ id =&gt; '400', user =&gt; 'bob' },
    +{ id =&gt; '600', user =&gt; 'suzy' },
    +{ id =&gt; '700', user =&gt; 'fred' },
  )-&gt;first_index(sub { $_-&gt;{id} &gt; 500 });
  my $itr = array( 1 .. 7 )-&gt;natatime(3);
  while ( my @nextset = $itr-&gt;() ) {
    ...
  }
  my $meshed = array(qw/ a b c d /)
    -&gt;mesh( array(1 .. 4) )
    -&gt;all;   # ( 'a', 1, 'b', 2, 'c', 3, 'd', 4 )
  
  my ($evens, $odds) = array( 1 .. 20 )
    -&gt;part(sub { $_[0] &amp; 1 })
    -&gt;all;
  my $sorted = array(
    +{ name =&gt; 'bob',  acct =&gt; 1 },
    +{ name =&gt; 'fred', acct =&gt; 2 },
    +{ name =&gt; 'suzy', acct =&gt; 3 },
  )-&gt;sort_by(sub { $_-&gt;{name} });
  # array() objects are mutable:
  my $mutable = array(qw/ foo bar baz /);
  $mutable-&gt;insert(1, 'quux');
  $mutable-&gt;delete(2);
  # ... or use immarray() immutable arrays:
  my $static = immarray( qw/ foo bar baz / );
  $static-&gt;set(0, 'quux');  # dies
  $static-&gt;[0] = 'quux';    # dies
  push @$static, 'quux';    # dies
  # Construct a hash:
  my $hash  = hash( foo =&gt; 'bar', snacks =&gt; 'cake' );
  
  # You can set multiple keys in one call:
  $hash-&gt;set( foobar =&gt; 'baz', pie =&gt; 'cherry' );
  # ... which is useful for merging in another (plain) hash:
  my %foo = ( pie =&gt; 'pumpkin', snacks =&gt; 'cheese' );
  $hash-&gt;set( %foo );
  # ... or another hash object:
  my $second = hash( pie =&gt; 'key lime' );
  $hash-&gt;set( $second-&gt;export );
  # Retrieve one value as a simple scalar:
  my $snacks = $hash-&gt;get('snacks');
  # ... or retrieve multiple values as an array-type object:
  my $vals = $hash-&gt;get('foo', 'foobar');
  # Take a hash slice of keys, return a new hash object
  # consisting of the retrieved key/value pairs:
  my $slice = $hash-&gt;sliced('foo', 'pie');
  # Arrays inflate to hash objects:
  my $items = array( qw/ foo bar baz/ )-&gt;map(sub { $_ =&gt; 1 })-&gt;inflate;
  if ($items-&gt;exists('foo')) {
    # ...
  }
  # Hashes inflate to simple objects with accessors:
  my $obj = $hash-&gt;inflate;
  $snacks = $obj-&gt;snacks;
  # Methods returning multiple values typically return new array-type objects:
  my @match_keys = $hash-&gt;keys-&gt;grep(sub { m/foo/ })-&gt;all;
  my @match_vals = $hash-&gt;values-&gt;grep(sub { m/bar/ })-&gt;all;
  
  my @sorted_pairs = hash( foo =&gt; 2, bar =&gt; 3, baz =&gt; 1)
    -&gt;kv
    -&gt;sort_by(sub { $_-&gt;[1] })
    -&gt;all;  # ( [ baz =&gt; 1 ], [ foo =&gt; 2 ], [ bar =&gt; 3 ] )
  # Perl6-inspired Junctions:
  if ( $hash-&gt;keys-&gt;any_items == qr/snacks/ ) {
    # ... hash has key(s) matching /snacks/ ...
  }
  if ( $hash-&gt;values-&gt;all_items &gt; 10 ) {
    # ... all hash values greater than 10 ...
  }
  # Type-checking arrays via Type::Tiny:
  use Types::Standard -all;
  my $int_arr = array_of Int() =&gt; 1 .. 10;
  # Type-checking hashes:
  use Types::Standard -all;
  my $int_hash = hash_of Int() =&gt; (foo =&gt; 1, bar =&gt; 2);
  # Native list types can be autoboxed:
  use List::Objects::WithUtils 'autobox';
  my $foo = [ qw/foo baz bar foo quux/ ]-&gt;uniq-&gt;sort;
  my $bar = +{ a =&gt; 1, b =&gt; 2, c =&gt; 3 }-&gt;values-&gt;sort;
  # Autoboxing is lexically scoped like normal:
  { no List::Objects::WithUtils::Autobox;
    [ 1 .. 10 ]-&gt;shuffle;  # dies
  }</code></pre><h2>DESCRIPTION</h2>
<p>A set of roles and classes defining an object-oriented interface to Perl hashes and arrays with useful utility methods, junctions, type-checking ability, and optional autoboxing. Originally derived from Data::Perl.</p> <h3>Uses</h3>
<p>The included objects are useful as-is but are largely intended for use as data container types for attributes. This lends a more natural object-oriented syntax; these are particularly convenient in combination with delegated methods, as in this example:</p>

<pre>  package Some::Thing;
  use List::Objects::WithUtils;
  use Moo;
  has items =&gt; (
    is      =&gt; 'ro',
    builder =&gt; sub { array },
    handles =&gt; +{
      add_items   =&gt; 'push',
      get_items   =&gt; 'all',
      items_where =&gt; 'grep',
    },
  );
  # ... later ...
  my $thing = Some::Thing-&gt;new;
  $thing-&gt;add_items(@more_items);
  # Operate on all positive items:
  for my $item ($thing-&gt;items_where(sub { $_ &gt; 0 })-&gt;all) {
    ...
  }
</pre>
<p>List::Objects::Types provides Type::Tiny-based types &amp; coercions matching the list objects provided by this distribution. These integrate nicely with typed or untyped list objects:</p>

<pre>  package Accounts;
  use List::Objects::Types -types;
  use Moo 2;
  has usergroups =&gt; (
    is        =&gt; 'ro',
    # +{ $group =&gt; [ [ $usr =&gt; $id ], ... ] }
    # Coerced to objects all the way down:
    isa       =&gt; TypedHash[ TypedArray[ArrayObj] ],
    coerce    =&gt; 1,
    builder   =&gt; sub { +{} },
  );
  # ... later ...
  my $users_in_grp = $accts-&gt;usergroups
    -&gt;get($some_group)
    -&gt;grep(sub { $_[0]-&gt;get(0) });
</pre> <h3>Objects</h3>
<p><i>Arrays</i></p>
<p><b>array</b> (List::Objects::WithUtils::Array) provides basic mutable ARRAY-type objects. Behavior is defined by List::Objects::WithUtils::Role::Array; look there for documentation on available methods.</p>
<p><b>immarray</b> is imported from List::Objects::WithUtils::Array::Immutable and operates much like an <b>array</b>, except methods that mutate the list are not available; using immutable arrays promotes safer programming patterns.</p>
<p><b>array_of</b> provides Type::Tiny-compatible type-checking array objects that can coerce and check their values as they are added; see List::Objects::WithUtils::Array::Typed.</p>
<p><b>immarray_of</b> provides immutable type-checking arrays; see List::Objects::WithUtils::Array::Immutable::Typed.</p>
<p><i>Hashes</i></p>
<p><b>hash</b> is the basic mutable HASH-type object imported from List::Objects::WithUtils::Hash; see List::Objects::WithUtils::Role::Hash for documentation.</p>
<p><b>immhash</b> provides immutable (restricted) hashes; see List::Objects::WithUtils::Hash::Immutable.</p>
<p><b>hash_of</b> provides Type::Tiny-compatible type-checking hash objects; see List::Objects::WithUtils::Hash::Typed.</p>
<p><b>immhash_of</b> provides immutable type-checking hashes; see List::Objects::WithUtils::Hash::Immutable::Typed.</p> <h3>Importing</h3>
<p>A bare import list (&quot;use List::Objects::WithUtils;&quot;) will import all of the object constructor functions described above; they can also be selectively imported, e.g.:</p>

<pre>  use List::Objects::WithUtils 'array_of', 'hash_of';
</pre>
<p>Importing <b>autobox</b> lexically enables List::Objects::WithUtils::Autobox, which provides List::Objects::WithUtils::Array or List::Objects::WithUtils::Hash methods for native ARRAY and HASH types.</p>
<p>Importing <b>all</b> or <b>:all</b> will import all of the object constructors and additionally turn <b>autobox</b> on; &quot;use Lowu;&quot; is a shortcut for importing <b>all</b>.</p> <h3>Debugging</h3>
<p>Most methods belonging to these objects are heavily micro-optimized -- at the cost of useful error handling.</p>
<p>Since there are few built-in argument checks, a mistake in your code can frequently lead to slightly cryptic errors from the perl side:</p>

<pre>  &gt; my $pos;  # whoops, I'm still undefined later:
  &gt; if ($arr-&gt;exists($pos)) { ... }
  Use of uninitialized value in numeric le (&lt;=) at $useless_lib_lineno
</pre>
<p>... in which case Devel::Confess is likely to improve your quality of life by providing a real backtrace:</p>

<pre>  $ perl -d:Confess my_app.pl
  Use of uninitialized value in numeric le (&lt;=) at ...
    [...]::Array::exists(ARRAY(0x8441068), undef) called at ...
</pre> <h3>Subclassing</h3>
<p>The importer for this package is somewhat flexible; a subclass can override import to pass import tags and a target package by feeding this package's import() a HASH:</p>

<pre>  # Subclass and import to target packages (see Lowu.pm f.ex):
  package My::Defaults;
  use parent 'List::Objects::WithUtils';
  sub import {
    my ($class, @params) = @_;
    $class-&gt;SUPER::import(
      +{
        import =&gt; [ 'autobox', 'array', 'hash' ], 
        to     =&gt; scalar(caller)
      } 
    )
  }
</pre>
<p>Functionality is mostly defined by Roles. For example, it's easy to create your own array class with new methods:</p>

<pre>  package My::Array::Object;
  use Role::Tiny::With;
  # Act like List::Objects::WithUtils::Array:
  with 'List::Objects::WithUtils::Role::Array',
       'List::Objects::WithUtils::Role::Array::WithJunctions';
  # One way to add your own functional interface:
  use Exporter 'import';  our @EXPORT = 'my_array';
  sub my_array { __PACKAGE__-&gt;new(@_) }
  # ... add/override methods ...
</pre>
<p>... in which case you may want to also define your own hash subclass that overrides &quot;array_type&quot; to produce your preferred arrays:</p>

<pre>  package My::Hash::Object;
  use Role::Tiny::With;
  with 'List::Objects::WithUtils::Role::Hash';
  use Exporter 'import';  our @EXPORT = 'my_hash';
  sub my_hash { __PACKAGE__-&gt;new(@_) }
  
  sub array_type { 'My::Array::Object' }
  # ... add/override methods ...
</pre> <h2>SEE ALSO</h2>
<p>List::Objects::WithUtils::Role::Array for documentation on the basic set of array() methods.</p>
<p>List::Objects::WithUtils::Role::Array::WithJunctions for documentation on array() junction-returning methods.</p>
<p>List::Objects::WithUtils::Array::Immutable for more on immarray() immutable arrays.</p>
<p>List::Objects::WithUtils::Array::Typed for more on array_of() type-checking arrays.</p>
<p>List::Objects::WithUtils::Array::Immutable::Typed for more on immarray_of() immutable type-checking arrays.</p>
<p>List::Objects::WithUtils::Role::Hash for documentation regarding hash() methods.</p>
<p>List::Objects::WithUtils::Hash::Immutable for more on immhash() immutable hashes.</p>
<p>List::Objects::WithUtils::Hash::Typed for more on hash_of() type-checking hashes.</p>
<p>List::Objects::WithUtils::Hash::Immutable::Typed for more on immhash_of() immutable type-checking hashes.</p>
<p>List::Objects::WithUtils::Autobox for details on autoboxing.</p>
<p>The Lowu module for a convenient importer shortcut.</p>
<p>List::Objects::Types for relevant Type::Tiny types.</p>
<p>MoopsX::ListObjects for integration with Moops class-building sugar.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
<p>Licensed under the same terms as Perl.</p>
<p>The original Array and Hash roles were derived from Data::Perl by Matthew Phillips (CPAN: MATTP), haarg, and others.</p>
<p>Immutable array objects were originally inspired by Const::Fast by Leon Timmermans (CPAN: LEONT), but now use &quot;tie&quot;.</p>
<p>Junctions are adapted from Perl6::Junction by Carl Franks (CPAN: CFRANKS)</p>
<p>Most of the type-checking code and other useful additions were contributed by Toby Inkster (CPAN: TOBYINK)</p>
<p>A significant portion of this code simply wraps other widely-used modules, especially:</p>
<p>List::Util</p>
<p>List::UtilsBy</p>
<p>Type::Tiny</p>
<p>Inspiration for a few pieces comes from the &quot;classic&quot; (version 0.33) List::MoreUtils.</p>
