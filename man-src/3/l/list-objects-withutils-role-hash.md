---
title: "List::Objects::WithUtils::Role::Hash(3)"
name: "list-objects-withutils-role-hash"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-hash/"
description: "List::Objects::WithUtils::Role::Hash – Hash manipulation methods"
---

<p>List::Objects::WithUtils::Role::Hash – Hash manipulation methods</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Via List::Objects::WithUtils::Hash -&gt;
  use List::Objects::WithUtils 'hash';
  my $hash = hash(foo =&gt; 'bar');
  $hash-&gt;set(
    foo =&gt; 'baz',
    pie =&gt; 'tasty',
  );
  my @matches = $hash-&gt;keys-&gt;grep(sub { $_[0] =~ /foo/ })-&gt;all;
  my $pie = $hash-&gt;get('pie')
    if $hash-&gt;exists('pie');
  for my $pair ( $hash-&gt;kv-&gt;all ) {
    my ($key, $val) = @$pair;
    ...
  }
  my $obj = $hash-&gt;inflate;
  my $foo = $obj-&gt;foo;
  ## As a Role -&gt;
  use Role::Tiny::With;
  with 'List::Objects::WithUtils::Role::Hash';</code></pre><h2>DESCRIPTION</h2>
<p>A Role::Tiny role defining methods for creating and manipulating HASH-type objects.</p>
<p>In addition to the methods documented below, these objects provide a &quot;TO_JSON&quot; method exporting a plain HASH-type reference for convenience when feeding JSON::Tiny or similar, as well as a &quot;TO_ZPL&quot; method for compatibility with Text::ZPL.</p> <h3>Basic hash methods</h3>
<p><i>new</i></p>
<p>Constructs a new HASH-type object.</p>
<p><i>copy</i></p>
<p>Creates a shallow clone of the current object.</p>
<p><i>defined</i></p>

<pre>  if ( $hash-&gt;defined($key) ) { ... }
</pre>
<p>Returns boolean true if the key has a defined value.</p>
<p><i>exists</i></p>

<pre>  if ( $hash-&gt;exists($key) ) { ... }
</pre>
<p>Returns boolean true if the key exists.</p>
<p><i>export</i></p>

<pre>  my %hash = $hash-&gt;export;
</pre>
<p>Returns a raw key =&gt; value list.</p>
<p>For a plain HASH-type reference, see: &quot;unbless&quot;</p>
<p><i>array_type</i></p>
<p>The class name of array-type objects that will be used to contain the results of methods returning a list.</p>
<p>Defaults to List::Objects::WithUtils::Array.</p>
<p>Subclasses can override &quot;array_type&quot; to produce different types of array objects.</p>
<p><i>inflate</i></p>

<pre>  my $obj = hash(foo =&gt; 'bar', baz =&gt; 'quux')-&gt;inflate;
  my $baz = $obj-&gt;baz;
</pre>
<p>Inflates the hash-type object into a simple struct-like object with accessor methods matching the keys of the hash.</p>
<p>By default, accessors are read-only; specifying &quot;rw =&quot; 1&gt; allows setting new values:</p>

<pre>  my $obj = hash(foo =&gt; 'bar', baz =&gt; 'quux')-&gt;inflate(rw =&gt; 1);
  $obj-&gt;foo('frobulate');
</pre>
<p>Returns an &quot;inflated_type&quot; (or &quot;inflated_rw_type&quot;) object.</p>
<p>The default objects provide a &quot;DEFLATE&quot; method returning a plain hash; this makes it easy to turn inflated objects back into a hash() for modification:</p>

<pre>  my $first = hash( foo =&gt; 'bar', baz =&gt; 'quux' )-&gt;inflate;
  my $second = hash( $first-&gt;DEFLATE, frobulate =&gt; 1 )-&gt;inflate;
</pre>
<p><i>inflated_type</i></p>
<p>The class that objects are blessed into when calling &quot;inflate&quot;.</p>
<p>Defaults to List::Objects::WithUtils::Hash::Inflated.</p>
<p><i>inflated_rw_type</i></p>
<p>The class that objects are blessed into when calling &quot;inflate&quot; with &quot;rw =&quot; 1&gt; specified.</p>
<p>Defaults to List::Objects::WithUtils::Hash::Inflated::RW, a subclass of List::Objects::WithUtils::Hash::Inflated.</p>
<p><i>is_empty</i></p>
<p>Returns boolean true if the hash has no keys.</p>
<p><i>is_mutable</i></p>
<p>Returns boolean true if the hash is mutable; immutable subclasses can override to provide a negative value.</p>
<p><i>is_immutable</i></p>
<p>The opposite of &quot;is_mutable&quot;.</p>
<p><i>unbless</i></p>
<p>Returns a plain &quot;HASH&quot; reference (shallow clone).</p> <h3>Methods that manipulate the hash</h3>
<p><i>clear</i></p>
<p>Clears the current hash entirely.</p>
<p>Returns the (same, but now empty) hash object.</p>
<p><i>delete</i></p>

<pre>  $hash-&gt;delete(@keys);
</pre>
<p>Deletes the given key(s) from the hash.</p>
<p>Returns an &quot;array_type&quot; object containing the deleted values.</p>
<p><i>set</i></p>

<pre>  $hash-&gt;set(
    key1 =&gt; $val,
    key2 =&gt; $other,
  )
</pre>
<p>Sets keys in the hash.</p>
<p>Returns the current hash object.</p>
<p><i>maybe_set</i></p>

<pre>  my $hash = hash(foo =&gt; 1, bar =&gt; 2, baz =&gt; 3);
  $hash-&gt;maybe_set(foo =&gt; 2, bar =&gt; 3, quux =&gt; 4);
  # $hash = +{ foo =&gt; 1, bar =&gt; 2, baz =&gt; 3, quux =&gt; 4 }
</pre>
<p>Like &quot;set&quot;, but only sets values that do not already exist in the hash.</p>
<p>Returns the current hash object.</p> <h3>Methods that retrieve items</h3>
<p><i>get</i></p>

<pre>  my $val  = $hash-&gt;get($key);
  my @vals = $hash-&gt;get(@keys)-&gt;all;
</pre>
<p>Retrieves a key or list of keys from the hash.</p>
<p>If taking a slice (multiple keys were specified), values are returned as an &quot;array_type&quot; object. (See &quot;sliced&quot; if you'd rather generate a new hash.)</p>
<p><i>get_path</i></p>

<pre>  my $hash = hash(
    foo  =&gt; +{ bar =&gt; +{ baz =&gt; 'bork'  } },
    quux =&gt; [ +{ weeble =&gt; 'snork' } ],
  );
  my $item = $hash-&gt;get_path(qw/foo bar baz/);  # 'bork'
</pre>
<p>Attempt to retrieve a value from a 'deep' hash (without risking autovivification).</p>
<p>If an element of the given path is a (plain) array reference, as in this example:</p>

<pre>  my $item = $hash-&gt;get_path('quux', [1], 'weeble');  # &quot;snork&quot;
</pre>
<p>... then it is taken as the index of an array or array-type object in the path.</p>
<p>Returns undef if any of the path elements are nonexistant.</p>
<p>An exception is thrown if an invalid access is attempted, such as trying to use a hash-type object as if it were an array.</p>
<p>(Available from v2.15.1)</p>
<p><i>get_or_else</i></p>

<pre>  # Expect to find an array() obj at $key in $hash,
  # or create an empty one if $key doesn't exist:
  my @all = $hash-&gt;get_or_else($key =&gt; array)-&gt;all;
  # Or pass a coderef
  # First arg is the object being operated on
  # Second arg is the requested key
  my $item = $hash-&gt;get_or_else($key =&gt; sub { shift-&gt;get($defaultkey) });
</pre>
<p>Retrieves a key from the hash; optionally takes a second argument that is used as a default value if the given key does not exist in the hash.</p>
<p>If the second argument is a coderef, it is invoked on the object (with the requested key as an argument) and its return value is taken as the default value.</p>
<p><i>keys</i></p>

<pre>  my @keys = $hash-&gt;keys-&gt;all;
</pre>
<p>Returns the list of keys in the hash as an &quot;array_type&quot; object.</p>
<p><i>values</i></p>

<pre>  my @vals = $hash-&gt;values-&gt;all;
</pre>
<p>Returns the list of values in the hash as an &quot;array_type&quot; object.</p>
<p><i>inverted</i></p>

<pre>  my $hash = hash(
    a =&gt; 1,
    b =&gt; 2,
    c =&gt; 2,
    d =&gt; 3
  );
  my $newhash = $hash-&gt;inverted;
  # $newhash = +{
  #   1 =&gt; array('a'),
  #   2 =&gt; array('b', 'c'),
  #   3 =&gt; array('d'),
  # }
</pre>
<p>Inverts the hash; the values of the original hash become keys in the new object. Their corresponding values are &quot;array_type&quot; objects containing the key(s) that mapped to the original value.</p>
<p>This is a bit like reversing the hash, but lossless with regards to non-unique values.</p>
<p>(Available from v2.14.1)</p>
<p><i>iter</i></p>

<pre>  my $iter = $hash-&gt;iter;
  while (my ($key, $val) = $iter-&gt;()) {
    # ...
  }
</pre>
<p>Returns an iterator that, when called, returns ($key, $value) pairs. When the list is exhausted, an empty list is returned.</p>
<p>The iterator operates on a shallow clone of the hash, making it safe to operate on the original hash while using the iterator.</p>
<p>(Available from v2.9.1)</p>
<p><i>kv</i></p>

<pre>  for my $pair ($hash-&gt;kv-&gt;all) {
    my ($key, $val) = @$pair;
  }
</pre>
<p>Returns an &quot;array_type&quot; object containing the key/value pairs in the hash, each of which is a two-element (unblessed) ARRAY.</p>
<p><i>kv_grep</i></p>

<pre>  my $positive_vals = $hash-&gt;kv_grep(sub { $b &gt; 0 });
</pre>
<p>Like &quot;grep&quot;, but operates on pairs. See &quot;pairgrep&quot; in List::Util.</p>
<p>Returns a hash-type object consisting of the key/value pairs for which the given block returned true.</p>
<p>(Available from v2.21.1)</p>
<p><i>kv_map</i></p>

<pre>  # Add 1 to each value, get back an array-type object:
  my $kvs = hash(a =&gt; 2, b =&gt; 2, c =&gt; 3)
    -&gt;kv_map(sub { ($a, $b + 1) });
</pre>
<p>Like &quot;map&quot;, but operates on pairs. See &quot;pairmap&quot; in List::Util.</p>
<p>Returns an &quot;array_type&quot; object containing the results of the map.</p>
<p>(Available from v2.8.1; in versions prior to v2.20.1, $_[0] and $_[1] must be used in place of $a and $b, respectively.)</p>
<p><i>kv_sort</i></p>

<pre>  my $kvs = hash(a =&gt; 1, b =&gt; 2, c =&gt; 3)-&gt;kv_sort;
  # $kvs = array(
  #          [ a =&gt; 1 ], 
  #          [ b =&gt; 2 ], 
  #          [ c =&gt; 3 ]
  #        )
  my $reversed = hash(a =&gt; 1, b =&gt; 2, c =&gt; 3)
    -&gt;kv_sort(sub { $b cmp $a });
  # Reverse result as above
</pre>
<p>Like &quot;kv&quot;, but sorted by key. A sort routine can be provided.</p>
<p>In versions prior to v2.19.1, $_[0] and $_[1] must be used in place of $a and $b, respectively.</p>
<p><i>random_kv</i></p>
<p>Returns a random key/value pair from the hash as an &quot;ARRAY&quot;-type reference.</p>
<p>Returns undef if the hash is empty.</p>
<p>(Available from v2.28.1)</p>
<p><i>random_key</i></p>
<p>Returns a random key from the hash.</p>
<p>Returns undef if the hash is empty.</p>
<p>(Available from v2.28.1)</p>
<p><i>random_value</i></p>
<p>Returns a random value from the hash.</p>
<p>Returns undef if the hash is empty.</p>
<p>(Available from v2.28.1)</p>
<p><i>sliced</i></p>

<pre>  my $newhash = $hash-&gt;sliced(@keys);
</pre>
<p>Returns a new hash object built from the specified set of keys and their respective values.</p>
<p>If a given key is not found in the hash, it is omitted from the result (this is different than &quot;perl-5.20+&quot; hash slice syntax, which sets unknown keys to &quot;undef&quot; in the slice).</p>
<p>If you only need the values, see &quot;get&quot;.</p> <h3>Methods that compare hashes</h3>
<p><i>intersection</i></p>

<pre>  my $first  = hash(a =&gt; 1, b =&gt; 2, c =&gt; 3);
  my $second = hash(b =&gt; 2, c =&gt; 3, d =&gt; 4);
  my $intersection = $first-&gt;intersection($second);
  my @common = $intersection-&gt;sort-&gt;all;
</pre>
<p>Returns the list of keys common between all given hash-type objects (including the invocant) as an &quot;array_type&quot; object.</p>
<p><i>diff</i></p>
<p>The opposite of &quot;intersection&quot;; returns the list of keys that are not common to all given hash-type objects (including the invocant) as an &quot;array_type&quot; object.</p> <h2>NOTES FOR CONSUMERS</h2>
<p>If creating your own consumer of this role, some extra effort is required to make $a and $b work in sort statements without warnings; an example with a custom exported constructor might look something like:</p>

<pre>  package My::Custom::Hash;
  use strictures 2;
  require Role::Tiny;
  Role::Tiny-&gt;apply_roles_to_package( __PACKAGE__,
    qw/
      List::Objects::WithUtils::Role::Hash
      My::Custom::Hash::Role
    /
  );
  use Exporter ();
  our @EXPORT = 'myhash';
  sub import {
    my $pkg = caller;
    { no strict 'refs';
      ${&quot;${pkg}::a&quot;} = ${&quot;${pkg}::a&quot;};
      ${&quot;${pkg}::b&quot;} = ${&quot;${pkg}::b&quot;};
    }
    goto &amp;Exporter::import
  }
  sub myhash { __PACKAGE__-&gt;new(@_) }
</pre> <h2>SEE ALSO</h2>
<p>List::Objects::WithUtils</p>
<p>List::Objects::WithUtils::Hash</p>
<p>List::Objects::WithUtils::Hash::Immutable</p>
<p>List::Objects::WithUtils::Hash::Typed</p>
<p>Data::Perl</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
<p>Portions of this code are derived from Data::Perl by Matthew Phillips (CPAN: MATTP), haarg et al</p>
<p>Licensed under the same terms as Perl.</p>
