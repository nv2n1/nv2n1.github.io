---
title: "Sub::HandlesVia::HandlerLibrary::Hash(3)"
name: "sub-handlesvia-handlerlibrary-hash"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-handlesvia-handlerlibrary-hash/"
description: "Sub::HandlesVia::HandlerLibrary::Hash – library of hash-related methods"
---

<p>Sub::HandlesVia::HandlerLibrary::Hash – library of hash-related methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::Class {
    use Moo;
    use Sub::HandlesVia;
    use Types::Standard 'HashRef';
    has attr =&gt; (
      is =&gt; 'rwp',
      isa =&gt; HashRef,
      handles_via =&gt; 'Hash',
      handles =&gt; {
        'my_accessor' =&gt; 'accessor',
        'my_all' =&gt; 'all',
        'my_clear' =&gt; 'clear',
        'my_count' =&gt; 'count',
        'my_defined' =&gt; 'defined',
        'my_delete' =&gt; 'delete',
        'my_delete_where' =&gt; 'delete_where',
        'my_elements' =&gt; 'elements',
        'my_exists' =&gt; 'exists',
        'my_for_each_key' =&gt; 'for_each_key',
        'my_for_each_pair' =&gt; 'for_each_pair',
        'my_for_each_value' =&gt; 'for_each_value',
        'my_get' =&gt; 'get',
        'my_is_empty' =&gt; 'is_empty',
        'my_keys' =&gt; 'keys',
        'my_kv' =&gt; 'kv',
        'my_reset' =&gt; 'reset',
        'my_set' =&gt; 'set',
        'my_shallow_clone' =&gt; 'shallow_clone',
        'my_sorted_keys' =&gt; 'sorted_keys',
        'my_values' =&gt; 'values',
      },
    );
  }</code></pre><h2>DESCRIPTION</h2>
<p>This is a library of methods for Sub::HandlesVia.</p> <h2>DELEGATABLE METHODS</h2> <h3>&quot;accessor( $key, $value? )&quot;</h3>
<p>Arguments: <b>Str</b>, <b>Optional[Any]</b>.</p>
<p>Acts like &quot;get&quot; if given just a key, or &quot;set&quot; if given a key and a value.</p> <h3>all()</h3>
<p>Returns the hash in list context.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  my %hash = $object-&gt;my_all;
</pre> <h3>clear()</h3>
<p>Empties the hash.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  $object-&gt;my_clear;
  say exists $object-&gt;attr-&gt;{foo}; ## ==&gt; false
  say exists $object-&gt;attr-&gt;{bar}; ## ==&gt; false
</pre> <h3>count()</h3>
<p>Returns the number of keys in the hash.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  say $object-&gt;my_count; ## ==&gt; 2
</pre> <h3>defined( $key )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Indicates whether a value exists and is defined in the hashref by its key.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  say $object-&gt;my_defined( 'foo' ); ## ==&gt; 1
</pre> <h3>delete( $key )</h3>
<p>Removes a value from the hashref by its key.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  $object-&gt;my_delete( 'foo' );
  say exists $object-&gt;attr-&gt;{foo}; ## ==&gt; false
</pre> <h3>delete_where( $match )</h3>
<p>Arguments: <b>CodeRef|RegexpRef</b>.</p>
<p>Removes values from the hashref by matching keys against a coderef or regexp.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1, baz =&gt; 2 } );
  $object-&gt;my_delete_where( sub { $_ eq 'foo' or $_ eq 'bar' } );
  say Dumper( $object-&gt;attr ); ## ==&gt; { baz =&gt; 2 }
  
  my $object2 = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1, baz =&gt; 2 } );
  $object2-&gt;my_delete_where( qr/^b/ );
  say Dumper( $object2-&gt;attr ); ## ==&gt; { foo =&gt; 0 }
</pre> <h3>elements()</h3>
<p>Returns the hash in list context.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  my %hash = $object-&gt;my_elements;
</pre> <h3>exists( $key )</h3>
<p>Arguments: <b>Str</b>.</p>
<p>Indicates whether a value exists in the hashref by its key.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  say $object-&gt;my_exists( 'foo' ); ## ==&gt; true
  say $object-&gt;my_exists( 'baz' ); ## ==&gt; false
</pre> <h3>for_each_key( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Chainable method which calls the coderef for each key in the hash, passing just the key to the coderef. The key will also be available as $_.</p> <h3>for_each_pair( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Chainable method which calls the coderef for each key in the hash, passing the key and value to the coderef.</p> <h3>for_each_value( $coderef )</h3>
<p>Arguments: <b>CodeRef</b>.</p>
<p>Chainable method which calls the coderef for each value in the hash, passing just the value to the coderef. The value will also be available as $_.</p> <h3>get( $key )</h3>
<p>Returns a value from the hashref by its key.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  say $object-&gt;my_get( 'bar' ); ## ==&gt; 1
</pre> <h3>is_empty()</h3>
<p>Returns true iff there are no keys in the hash.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  say $object-&gt;my_is_empty; ## ==&gt; false
  $object-&gt;_set_attr( {} );
  say $object-&gt;my_is_empty; ## ==&gt; true
</pre> <h3>keys()</h3>
<p>Returns the list of keys in the hash.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  # says 'foo' and 'bar' in an unpredictable order
  say for $object-&gt;my_keys;
</pre> <h3>kv()</h3>
<p>Returns a list of arrayrefs, where each arrayref is a key-value pair.</p> <h3>reset()</h3>
<p>Resets the attribute to its default value, or an empty hashref if it has no default.</p> <h3>&quot;set( $key, $value, ... )&quot;</h3>
<p>Given a key and value, adds the key to the hashref with the given value.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  $object-&gt;my_set( bar =&gt; 2, baz =&gt; 1 );
  say $object-&gt;attr-&gt;{foo}; ## ==&gt; 0
  say $object-&gt;attr-&gt;{baz}; ## ==&gt; 1
  say $object-&gt;attr-&gt;{bar}; ## ==&gt; 2
</pre> <h3>shallow_clone()</h3>
<p>Creates a new hashref with the same keys and values as the original.</p> <h3>sorted_keys()</h3>
<p>Returns an alphabetically sorted list of keys in the hash.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  # says 'bar' then 'foo'
  say for $object-&gt;my_sorted_keys;
</pre> <h3>values()</h3>
<p>Returns the list of values in the hash.</p>

<pre>  my $object = My::Class-&gt;new( attr =&gt; { foo =&gt; 0, bar =&gt; 1 } );
  # says '0' and '1' in an unpredictable order
  say for $object-&gt;my_values;
</pre> <h2>BUGS</h2>
<p>Please report any bugs to &lt;https://github.com/tobyink/p5-sub-handlesvia/issues&gt;.</p> <h2>SEE ALSO</h2>
<p>Sub::HandlesVia.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2020, 2022 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
