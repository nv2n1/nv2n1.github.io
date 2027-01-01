---
title: "Data::Perl::Role::Collection::Hash(3)"
name: "data-perl-role-collection-hash"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-collection-hash/"
description: "Data::Perl::Role::Collection::Hash – Wrapping class for Perl's built in hash structure."
---

<p>Data::Perl::Role::Collection::Hash – Wrapping class for Perl's built in hash structure.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/hash/;
  my $hash = hash(a =&gt; 1, b =&gt; 2);
  $hash-&gt;values; # (1, 2)
  $hash-&gt;set('foo', 'bar'); # (a =&gt; 1, b =&gt; 2, foo =&gt; 'bar')</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with a hash. All methods that return a list do so via a Data::Perl::Collection::Array object.</p> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>new($key, </b><b>$value</b><b>, ...)</b></dt> 
<dd>Given an optional list of keys/values, constructs a new Data::Perl::Collection::Hash object initialized with keys/values and returns it.</dd> 
<dt><b>get($key, </b><b>$key2</b><b>, </b><b>$key3</b><b>...)</b></dt> 
<dd>Returns a list of values in the hash for the given keys. <p>This method requires at least one argument.</p> </dd> 
<dt><b>set($key =&gt; </b><b>$value</b><b>, </b><b>$key2</b><b> =&gt; </b><b>$value2</b><b>...)</b></dt> 
<dd>Sets the elements in the hash to the given values. It returns the new values set for each key, in the same order as the keys passed to the method. <p>This method requires at least two arguments, and expects an even number of arguments.</p> </dd> 
<dt><b>delete($key, </b><b>$key2</b><b>, </b><b>$key3</b><b>...)</b></dt> 
<dd>Removes the elements with the given keys. <p>Returns a list of values in the hash for the deleted keys.</p> </dd> 
<dt><b>keys</b></dt> 
<dd>Returns the list of keys in the hash. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>exists($key)</b></dt> 
<dd>Returns true if the given key is present in the hash. <p>This method requires a single argument.</p> </dd> 
<dt><b>defined($key)</b></dt> 
<dd>Returns true if the value of a given key is defined. <p>This method requires a single argument.</p> </dd> 
<dt><b>values</b></dt> 
<dd>Returns the list of values in the hash. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>kv</b></dt> 
<dd>Returns the key/value pairs in the hash as an array of array references.  <pre>  for my $pair ( $object-&gt;option_pairs ) {
      print &quot;$pair-&gt;[0] = $pair-&gt;[1]\n&quot;;
  }
    </pre> <p>This method does not accept any arguments.</p> </dd> 
<dt><b>elements/all</b></dt> 
<dd>Returns the key/value pairs in the hash as a flattened list.. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>clear</b></dt> 
<dd>Resets the hash to an empty value, like &quot;%hash = ()&quot;. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>count</b></dt> 
<dd>Returns the number of elements in the hash. Also useful for not empty: &quot;has_options =&gt; 'count'&quot;. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>is_empty</b></dt> 
<dd>If the hash is populated, returns false. Otherwise, returns true. <p>This method does not accept any arguments.</p> </dd> 
<dt><b>accessor($key)</b></dt> 
 
<dt><b>accessor($key, </b><b>$value</b><b>)</b></dt> 
<dd>If passed one argument, returns the value of the specified key. If passed two arguments, sets the value of the specified key. <p>When called as a setter, this method returns the value that was set.</p> </dd> 
<dt><b>shallow_clone</b></dt> 
<dd>This method returns a shallow clone of the hash reference. The return value is a reference to a new hash with the same keys and values. It is <i>shallow</i> because any values that were references in the original will be the <i>same</i> references in the clone.</dd> 
<dt><b>_array_class</b></dt> 
<dd>The name of the class which returned lists are instances of; i.e. &quot;Data::Perl::Collection::Array&quot;. <p>Subclasses of this class can override this method.</p> </dd>
</dl>
<p>Note that &quot;each&quot; is deliberately omitted, due to its stateful interaction with the hash iterator. &quot;keys&quot; or &quot;kv&quot; are much safer.</p> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
