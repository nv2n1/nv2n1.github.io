---
title: "Hash::Ordered(3)"
name: "hash-ordered"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-ordered/"
description: "Hash::Ordered – A fast, pure-Perl ordered hash class"
---

<p>Hash::Ordered – A fast, pure-Perl ordered hash class</p> <h2>VERSION</h2>
<p>version 0.014</p> <h2>SYNOPSIS</h2>
<pre><code>    use Hash::Ordered;
    my $oh = Hash::Ordered-&gt;new( a =&gt; 1 );
    $oh-&gt;get( 'a' );
    $oh-&gt;set( 'a' =&gt; 2 );
    $oh-&gt;exists( 'a' );
    $val = $oh-&gt;delete( 'a' );
    @keys  = $oh-&gt;keys;
    @vals  = $oh-&gt;values;
    @pairs = $oh-&gt;as_list
    $oh-&gt;push( c =&gt; 3, d =&gt; 4 );
    $oh-&gt;unshift( e =&gt; 5, f =&gt; 6 );
    ( $k, $v ) = $oh-&gt;pop;
    ( $k, $v ) = $oh-&gt;shift;
    $iter = $oh-&gt;iterator;
    while( ( $k, $v ) = $iter-&gt;() ) { ... }
    $copy     = $oh-&gt;clone;
    $subset   = $oh-&gt;clone( qw/c d/ );
    $reversed = $oh-&gt;clone( reverse $oh-&gt;keys );
    @value_slice = $oh-&gt;values(  qw/c f/ ); # qw/3 6/
    @pairs_slice = $oh-&gt;as_list( qw/f e/ ); # qw/f 6 e 5/
    $oh-&gt;postinc( 'a' );          # like $oh{a}++
    $oh-&gt;add( 'a', 5 );           # like $oh{a} += 5
    $oh-&gt;concat( 'a', 'hello' );  # like $oh{a} .= 'hello'
    $oh-&gt;or_equals( 'g', '23' );  # like $oh{g} ||= 23
    $oh-&gt;dor_equals( 'g', '23' ); # like $oh{g} //= 23</code></pre><h2>DESCRIPTION</h2>
<p>This module implements an ordered hash, meaning that it associates keys with values like a Perl hash, but keeps the keys in a consistent order. Because it is implemented as an object and manipulated with method calls, it is much slower than a Perl hash. This is the cost of keeping order.</p>
<p>However, compared to other <b>ordered</b> hash implementations, Hash::Ordered is optimized for getting and setting individual elements and is generally faster at most other tasks as well. For specific details, see Hash::Ordered::Benchmarks.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $oh = Hash::Ordered-&gt;new;
    $oh = Hash::Ordered-&gt;new( @pairs );
</pre>
<p>Constructs an object, with an optional list of key-value pairs.</p>
<p>The position of a key corresponds to the first occurrence in the list, but the value will be updated if the key is seen more than once.</p>
<p>Current API available since 0.009.</p> <h3>clone</h3>
<pre>    $oh2 = $oh-&gt;clone;
    $oh2 = $oh-&gt;clone( @keys );
</pre>
<p>Creates a shallow copy of an ordered hash object. If no arguments are given, it produces an exact copy. If a list of keys is given, the new object includes only those keys in the given order. Keys that aren't in the original will have the value &quot;undef&quot;.</p> <h3>keys</h3>
<pre>    @keys = $oh-&gt;keys;
    $size = $oh-&gt;keys;
</pre>
<p>In list context, returns the ordered list of keys. In scalar context, returns the number of elements.</p>
<p>Current API available since 0.005.</p> <h3>values</h3>
<pre>    @values = $oh-&gt;values;
    @values = $oh-&gt;values( @keys );
</pre>
<p>Returns an ordered list of values. If no arguments are given, returns the ordered values of the entire hash. If a list of keys is given, returns values in order corresponding to those keys. If a key does not exist, &quot;undef&quot; will be returned for that value.</p>
<p>In scalar context, returns the number of elements.</p>
<p>Current API available since 0.006.</p> <h3>get</h3>
<pre>    $value = $oh-&gt;get(&quot;some key&quot;);
</pre>
<p>Returns the value associated with the key, or &quot;undef&quot; if it does not exist in the hash.</p> <h3>set</h3>
<pre>    $oh-&gt;set(&quot;some key&quot; =&gt; &quot;some value&quot;);
</pre>
<p>Associates a value with a key and returns the value. If the key does not already exist in the hash, it will be added at the end.</p> <h3>exists</h3>
<pre>    if ( $oh-&gt;exists(&quot;some key&quot;) ) { ... }
</pre>
<p>Test if some key exists in the hash (without creating it).</p> <h3>delete</h3>
<pre>    $value = $oh-&gt;delete(&quot;some key&quot;);
</pre>
<p>Removes a key-value pair from the hash and returns the value.</p> <h3>clear</h3>
<pre>    $oh-&gt;clear;
</pre>
<p>Removes all key-value pairs from the hash. Returns undef in scalar context or an empty list in list context.</p>
<p>Current API available since 0.003.</p> <h3>push</h3>
<pre>    $oh-&gt;push( one =&gt; 1, two =&gt; 2);
</pre>
<p>Add a list of key-value pairs to the end of the ordered hash. If a key already exists in the hash, it will be deleted and re-inserted at the end with the new value.</p>
<p>Returns the number of keys after the push is complete.</p> <h3>pop</h3>
<pre>    ($key, $value) = $oh-&gt;pop;
    $value = $oh-&gt;pop;
</pre>
<p>Removes and returns the last key-value pair in the ordered hash. In scalar context, only the value is returned. If the hash is empty, the returned key and value will be &quot;undef&quot;.</p> <h3>unshift</h3>
<pre>    $oh-&gt;unshift( one =&gt; 1, two =&gt; 2 );
</pre>
<p>Adds a list of key-value pairs to the beginning of the ordered hash. If a key already exists, it will be deleted and re-inserted at the beginning with the new value.</p>
<p>Returns the number of keys after the unshift is complete.</p> <h3>shift</h3>
<pre>    ($key, $value) = $oh-&gt;shift;
    $value = $oh-&gt;shift;
</pre>
<p>Removes and returns the first key-value pair in the ordered hash. In scalar context, only the value is returned. If the hash is empty, the returned key and value will be &quot;undef&quot;.</p> <h3>merge</h3>
<pre>    $oh-&gt;merge( one =&gt; 1, two =&gt; 2 );
</pre>
<p>Merges a list of key-value pairs into the ordered hash. If a key already exists, its value is replaced. Otherwise, the key-value pair is added at the end of the hash.</p> <h3>as_list</h3>
<pre>    @pairs = $oh-&gt;as_list;
    @pairs = $oh-&gt;as_list( @keys );
</pre>
<p>Returns an ordered list of key-value pairs. If no arguments are given, all pairs in the hash are returned. If a list of keys is given, the returned list includes only those key-value pairs in the given order. Keys that aren't in the original will have the value &quot;undef&quot;.</p> <h3>iterator</h3>
<pre>    $iter = $oh-&gt;iterator;
    $iter = $oh-&gt;iterator( reverse $oh-&gt;keys ); # reverse
    while ( my ($key,$value) = $iter-&gt;() ) { ... }
</pre>
<p>Returns a code reference that returns a single key-value pair (in order) on each invocation, or the empty list if all keys are visited.</p>
<p>If no arguments are given, the iterator walks the entire hash in order. If a list of keys is provided, the iterator walks the hash in that order. Unknown keys will return &quot;undef&quot;.</p>
<p>The list of keys to return is set when the iterator is generator. Keys added later will not be returned. Subsequently deleted keys will return &quot;undef&quot; for the value.</p> <h3>preinc</h3>
<pre>    $oh-&gt;preinc($key);      # like ++$hash{$key}
</pre>
<p>This method is sugar for incrementing a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the new value.</p>
<p>Current API available since 0.005.</p> <h3>postinc</h3>
<pre>    $oh-&gt;postinc($key);     # like $hash{$key}++
</pre>
<p>This method is sugar for incrementing a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the old value.</p>
<p>Current API available since 0.005.</p> <h3>predec</h3>
<pre>    $oh-&gt;predec($key);      # like --$hash{$key}
</pre>
<p>This method is sugar for decrementing a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the new value.</p>
<p>Current API available since 0.005.</p> <h3>postdec</h3>
<pre>    $oh-&gt;postdec($key);      # like $hash{$key}--
</pre>
<p>This method is sugar for decrementing a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the old value.</p>
<p>Current API available since 0.005.</p> <h3>add</h3>
<pre>    $oh-&gt;add($key, $n);     # like $hash{$key} += $n
</pre>
<p>This method is sugar for adding a value to a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. With no value to add, it is treated as &quot;0&quot;. It returns the new value.</p>
<p>Current API available since 0.005.</p> <h3>subtract</h3>
<pre>    $oh-&gt;subtract($key, $n);  # like $hash{$key} -= $n
</pre>
<p>This method is sugar for subtracting a value from a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. With no value to subtract, it is treated as &quot;0&quot;. It returns the new value.</p>
<p>Current API available since 0.005.</p> <h3>concat</h3>
<pre>    $oh-&gt;concat($key, $str); # like $hash{$key} .= $str
</pre>
<p>This method is sugar for concatenating a string onto the value of a key without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the new value. If the value to append is not defined, no concatenation is done and no warning is given.</p>
<p>Current API available since 0.005.</p> <h3>or_equals</h3>
<pre>    $oh-&gt;or_equals($key, $str); # like $hash{$key} ||= $str
</pre>
<p>This method is sugar for assigning to a key if the existing value is false without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the new value.</p>
<p>Current API available since 0.005.</p> <h3>dor_equals</h3>
<pre>    $oh-&gt;dor_equals($key, $str); # like $hash{$key} //= $str
</pre>
<p>This method is sugar for assigning to a key if the existing value is not defined without having to call &quot;set&quot; and &quot;get&quot; explicitly. It returns the new value.</p>
<p>Current API available since 0.005.</p> <h2>OVERLOADING</h2> <h3>Boolean</h3>
<pre>    if ( $oh ) { ... }
</pre>
<p>When used in boolean context, a Hash::Ordered object is true if it has any entries and false otherwise.</p> <h3>String</h3>
<pre>    say &quot;$oh&quot;;
</pre>
<p>When used in string context, a Hash::Ordered object stringifies like typical Perl objects. E.g. &quot;Hash::Ordered=ARRAY(0x7f815302cac0)&quot;</p>
<p>Current API available since 0.005.</p> <h3>Numeric</h3>
<pre>    $count = 0 + $oh;
</pre>
<p>When used in numeric context, a Hash::Ordered object numifies as the decimal representation of its memory address, just like typical Perl objects. E.g. 140268162536552</p>
<p>For the number of keys, call the &quot;keys&quot; method in scalar context.</p>
<p>Current API available since 0.005.</p> <h3>Fallback</h3>
<p>Other overload methods are derived from these three, if possible.</p> <h2>TIED INTERFACE</h2>
<p>Using &quot;tie&quot; is slower than using method calls directly. But for compatibility with libraries that can only take hashes, it's available if you really need it:</p>

<pre>    tie my %hash, &quot;Hash::Ordered&quot;, @pairs;
</pre>
<p>If you want to access the underlying object for method calls, use &quot;tied&quot;:</p>

<pre>    tied( %hash )-&gt;unshift( @data );
</pre>
<p>Tied hash API available since 0.005.</p> <h2>CAVEATS</h2> <h3>Deletion and order modification with push, pop, etc.</h3>
<p>This can be expensive, as the ordered list of keys has to be updated. For small hashes with no more than 25 keys, keys are found and spliced out with linear search. As an optimization for larger hashes, the first change to the ordered list of keys will construct an index to the list of keys. Thereafter, removed keys will be marked with a &quot;tombstone&quot; record. Tombstones will be garbage collected whenever the number of tombstones exceeds the number of valid keys.</p>
<p>These internal implementation details largely shouldn't concern you. The important things to note are:</p>
<ul> <li>The costs of efficient deletion are deferred until you need it</li> <li>Deleting lots of keys will temporarily appear to leak memory until garbage collection occurs</li>
</ul> <h2>MOTIVATION</h2>
<p>For a long time, I used Tie::IxHash for ordered hashes, but I grew frustrated with things it lacked, like a cheap way to copy an IxHash object or a convenient iterator when not using the tied interface. As I looked at its implementation, it seemed more complex than I though it needed, with an extra level of indirection that slows data access.</p>
<p>Given that frustration, I started experimenting with the simplest thing I thought could work for an ordered hash: a hash of key-value pairs and an array with key order.</p>
<p>As I worked on this, I also started searching for other modules doing similar things. What I found fell broadly into two camps: modules based on tie (even if they offered an OO interface), and pure OO modules. They all either lacked features I deemed necessary or else seemed overly-complex in either implementation or API.</p>
<p>Hash::Ordered attempts to find the sweet spot with simple implementation, reasonably good efficiency for most common operations, and a rich, intuitive API.</p>
<p>After discussions with Mario Roy about the potential use of Hash::Ordered with MCE, I optimized deletion of larger hashes and provided a tied interface for compatibility. Mario's suggestions and feedback about optimization were quite valuable. Thank you, Mario!</p> <h2>SEE ALSO</h2>
<p>This section describes other ordered-hash modules I found on CPAN. For benchmarking results, see Hash::Ordered::Benchmarks.</p> <h3>Tie modules</h3>
<p>The following modules offer some sort of tie interface. I don't like ties, in general, because of the extra indirection involved over a direct method call. Still, you can make any tied interface into a faster OO one with &quot;tied&quot;:</p>

<pre>    tied( %tied_hash )-&gt;FETCH($key);
</pre>
<p>Tie::Hash::Indexed is implemented in XS and thus seems promising if pure-Perl isn't a criterion; it generally fails tests on Perl 5.18 and above due to the hash randomization change. Despite being XS, it is slower than Hash::Ordered at everything exception creation and deletion.</p>
<p>Tie::IxHash is probably the most well known and includes an OO API. Given the performance problems it has, &quot;well known&quot; is the only real reason to use it.</p>
<p>These other modules below have very specific designs/limitations and I didn't find any of them suitable for general purpose use:</p>
<ul> <li>Tie::Array::AsHash — array elements split with separator; tie API only</li> <li>Tie::Hash::Array — ordered alphabetically; tie API only</li> <li>Tie::InsertOrderHash — ordered by insertion; tie API only</li> <li>Tie::LLHash — linked-list implementation; quite slow</li> <li>Tie::StoredOrderHash — ordered by last update; tie API only</li>
</ul> <h3>Other ordered hash modules</h3>
<p>Other modules stick with an object-oriented API, with a wide variety of implementation approaches.</p>
<p>Array::AsHash is essentially an inverse implementation from Hash::Ordered. It keeps pairs in an array and uses a hash to index into the array. This indirection would already make hash-like operations slower, but the specific implementation makes it even worse, with abstractions and function calls that make getting or setting individual items up to 10x slower than Hash::Ordered.</p>
<p>However, &quot;Array::AsHash&quot; takes an arrayref to initialize, which is very fast and can return the list of pairs faster, too. If you mostly create and list out very large ordered hashes and very rarely touch individual entries, I think this could be something to very cautiously consider.</p>
<p>These other modules below have restrictions or particularly complicated implementations (often relying on &quot;tie&quot;) and thus I didn't think any of them really suitable for use:</p>
<ul> <li>Array::Assign — arrays with named access; restricted keys</li> <li>Array::OrdHash — overloads array/hash deref and uses internal tied data</li> <li>Data::Pairs — array of key-value hashrefs; allows duplicate keys</li> <li>Data::OMap — array of key-value hashrefs; no duplicate keys</li> <li>Data::XHash — blessed, tied hashref with doubly-linked-list</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/Hash-Ordered/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/Hash-Ordered&gt;</p>

<pre>  git clone https://github.com/dagolden/Hash-Ordered.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andy Lester &lt;andy@petdance.com&gt;</li> <li>Benct Philip Jonsson &lt;bpjonsson@gmail.com&gt;</li> <li>Mario Roy &lt;marioeroy@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
