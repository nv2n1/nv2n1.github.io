---
title: "Tie::Hash::MultiValueOrdered(3)"
name: "tie-hash-multivalueordered"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-hash-multivalueordered/"
description: "Tie::Hash::MultiValueOrdered – hash with multiple values per key, and ordered keys"
---

<p>Tie::Hash::MultiValueOrdered – hash with multiple values per key, and ordered keys</p> <h2>SYNOPSIS</h2>
<pre><code>   use Test::More;
   use Tie::Hash::MultiValueOrdered;
   
   my $tied = tie my %hash, "Tie::Hash::MultiValueOrdered";
   
   $hash{a} = 1;
   $hash{b} = 2;
   $hash{a} = 3;
   $hash{b} = 4;
   
   # Order of keys is predictable
   is_deeply(
      [ keys %hash ],
      [ qw( a b ) ],
   );
   
   # Order of values is predictable
   # Note that the last values of 'a' and 'b' are returned.
   is_deeply(
      [ values %hash ],
      [ qw( 3 4 ) ],
   );
   
   # Can retrieve list of all key-value pairs
   is_deeply(
      [ $tied-&gt;pairs ],
      [ qw( a 1 b 2 a 3 b 4 ) ],
   );
   
   # Switch the retrieval mode for the hash.
   $tied-&gt;fetch_first;
   
   # Now the first values of 'a' and 'b' are returned.
   is_deeply(
      [ values %hash ],
      [ qw( 1 2 ) ],
   );
   
   # Switch the retrieval mode for the hash.
   $tied-&gt;fetch_list;
   
   # Now arrayrefs are returned.
   is_deeply(
      [ values %hash ],
      [ [1,3], [2,4] ],
   );
   
   # Restore the default retrieval mode for the hash.
   $tied-&gt;fetch_last;
   
   done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>A hash tied to this class acts more or less like a standard hash, except that when you assign a new value to an existing key, the old value is retained underneath. An explicit &quot;delete&quot; deletes all values associated with a key.</p>
<p>By default, the old values are inaccessible through the hash interface, but can be retrieved via the tied object:</p>

<pre>   my @values = tied(%hash)-&gt;get($key);
</pre>
<p>However, the &quot;fetch_*&quot; methods provide a means to alter the behaviour of the hash.</p> <h3>Tied Object Methods</h3>
<dl> 
<dt>&quot;pairs&quot;</dt> 
<dd>Returns all the hash's key-value pairs (including duplicates) as a flattened list.</dd> 
<dt>&quot;pair_refs&quot;</dt> 
<dd>Returns all the hash's key-value pairs (including duplicates) as a list of two item arrayrefs.</dd> 
<dt>&quot;get($key)&quot;</dt> 
<dd>Returns the list of all values associated with a key.</dd> 
<dt>&quot;keys&quot;</dt> 
<dd>The list of all hash keys in their original order. Where a key is duplicated, only the first occurrence is returned.</dd> 
<dt>&quot;rr_keys&quot;</dt> 
<dd>The list of all hash keys in their original order. Where a key is duplicated, only the last occurrence is returned.</dd> 
<dt>&quot;all_keys&quot;</dt> 
<dd>The list of all hash keys in their original order, including duplicates.</dd> 
<dt>&quot;values&quot;</dt> 
<dd>The values corresponding to &quot;keys&quot;.</dd> 
<dt>&quot;rr_values&quot;</dt> 
<dd>The values corresponding to &quot;rr_keys&quot;.</dd> 
<dt>&quot;all_values&quot;</dt> 
<dd>The values corresponding to &quot;all_keys&quot;.</dd>
</dl> <h3>Fetch Styles</h3>
<dl> 
<dt>&quot;fetch_last&quot;</dt> 
<dd>This is the default style of fetching.  <pre>   tie my %hash, &quot;Tie::Hash::MultiValueOrdered&quot;;
   
   $hash{a} = 1;
   $hash{b} = 2;
   $hash{b} = 3;
   
   tied(%hash)-&gt;fetch_last;
   
   is($hash{a}, 1);
   is($hash{b}, 3);
    </pre> </dd> 
<dt>&quot;fetch_first&quot;</dt> 
<dd> <pre>   tie my %hash, &quot;Tie::Hash::MultiValueOrdered&quot;;
   
   $hash{a} = 1;
   $hash{b} = 2;
   $hash{b} = 3;
   
   tied(%hash)-&gt;fetch_first;
   
   is($hash{a}, 1);
   is($hash{b}, 2);
    </pre> </dd> 
<dt>&quot;fetch_list&quot;</dt> 
<dd> <pre>   tie my %hash, &quot;Tie::Hash::MultiValueOrdered&quot;;
   
   $hash{a} = 1;
   $hash{b} = 2;
   $hash{b} = 3;
   
   tied(%hash)-&gt;fetch_first;
   
   is_deeply($hash{a}, [1]);
   is_deeply($hash{b}, [2, 3]);
    </pre> </dd> 
<dt>&quot;fetch_iterator&quot;</dt> 
<dd>This fetch style is experimental and subject to change.  <pre>   tie my %hash, &quot;Tie::Hash::MultiValueOrdered&quot;;
   
   $hash{a} = 1;
   $hash{b} = 2;
   $hash{b} = 3;
   
   tied(%hash)-&gt;fetch_iterator;
   
   my $A = $hash{a};
   my $B = $hash{b};
   
   is($A-&gt;(), 1);
   is($B-&gt;(), 2);
   is($B-&gt;(), 3);
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=JSON-MultiValueOrdered&gt;.</p> <h2>SEE ALSO</h2>
<p>JSON::Tiny::Subclassable, JSON::Tiny, Mojo::JSON.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012-2013 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
