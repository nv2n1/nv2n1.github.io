---
title: "Hash::Util(3)"
name: "hash-util"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-util/"
description: "Hash::Util – A selection of general-utility hash subroutines"
---

<p>Hash::Util – A selection of general-utility hash subroutines</p> <h2>SYNOPSIS</h2>
<pre><code>  # Restricted hashes
  use Hash::Util qw(
                     fieldhash fieldhashes
                     all_keys
                     lock_keys unlock_keys
                     lock_value unlock_value
                     lock_hash unlock_hash
                     lock_keys_plus
                     hash_locked hash_unlocked
                     hashref_locked hashref_unlocked
                     hidden_keys legal_keys
                     lock_ref_keys unlock_ref_keys
                     lock_ref_value unlock_ref_value
                     lock_hashref unlock_hashref
                     lock_ref_keys_plus
                     hidden_ref_keys legal_ref_keys
                     hash_seed hash_value hv_store
                     bucket_stats bucket_info bucket_array
                     lock_hash_recurse unlock_hash_recurse
                     lock_hashref_recurse unlock_hashref_recurse
                     hash_traversal_mask
                   );
  my %hash = (foo =&gt; 42, bar =&gt; 23);
  # Ways to restrict a hash
  lock_keys(%hash);
  lock_keys(%hash, @keyset);
  lock_keys_plus(%hash, @additional_keys);
  # Ways to inspect the properties of a restricted hash
  my @legal = legal_keys(%hash);
  my @hidden = hidden_keys(%hash);
  my $ref = all_keys(%hash,@keys,@hidden);
  my $is_locked = hash_locked(%hash);
  # Remove restrictions on the hash
  unlock_keys(%hash);
  # Lock individual values in a hash
  lock_value  (%hash, 'foo');
  unlock_value(%hash, 'foo');
  # Ways to change the restrictions on both keys and values
  lock_hash  (%hash);
  unlock_hash(%hash);
  my $hashes_are_randomised = hash_seed() !~ /^\0+$/;
  my $int_hash_value = hash_value( 'string' );
  my $mask= hash_traversal_mask(%hash);
  hash_traversal_mask(%hash,1234);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Hash::Util&quot; and &quot;Hash::Util::FieldHash&quot; contain special functions for manipulating hashes that don't really warrant a keyword.</p>
<p>&quot;Hash::Util&quot; contains a set of functions that support restricted hashes. These are described in this document. &quot;Hash::Util::FieldHash&quot; contains an (unrelated) set of functions that support the use of hashes in <i>inside-out classes</i>, described in Hash::Util::FieldHash.</p>
<p>By default &quot;Hash::Util&quot; does not export anything.</p> <h3>Restricted hashes</h3>
<p>5.8.0 introduces the ability to restrict a hash to a certain set of keys. No keys outside of this set can be added. It also introduces the ability to lock an individual key so it cannot be deleted and the ability to ensure that an individual value cannot be changed.</p>
<p>This is intended to largely replace the deprecated pseudo-hashes.</p>
<dl> 
<dt><b>lock_keys</b></dt> 
 
<dt><b>unlock_keys</b></dt> 
<dd> <pre>  lock_keys(%hash);
  lock_keys(%hash, @keys);
    </pre> <p>Restricts the given %hash's set of keys to @keys. If @keys is not given it restricts it to its current keyset. No more keys can be added. <b>delete()</b> and <b>exists()</b> will still work, but will not alter the set of allowed keys. <b>Note</b>: the current implementation prevents the hash from being <b>bless()</b>ed while it is in a locked state. Any attempt to do so will raise an exception. Of course you can still <b>bless()</b> the hash before you call <b>lock_keys()</b> so this shouldn't be a problem.</p>  <pre>  unlock_keys(%hash);
    </pre> <p>Removes the restriction on the %hash's keyset.</p> <p><b>Note</b> that if any of the values of the hash have been locked they will not be unlocked after this sub executes.</p> <p>Both routines return a reference to the hash operated on.</p> </dd> 
<dt><b>lock_keys_plus</b></dt> 
<dd> <pre>  lock_keys_plus(%hash,@additional_keys)
    </pre> <p>Similar to lock_keys(), with the difference being that the optional key list specifies keys that may or may not be already in the hash. Essentially this is an easier way to say</p>  <pre>  lock_keys(%hash,@additional_keys,keys %hash);
    </pre> <p>Returns a reference to %hash</p> </dd> 
<dt><b>lock_value</b></dt> 
 
<dt><b>unlock_value</b></dt> 
<dd> <pre>  lock_value  (%hash, $key);
  unlock_value(%hash, $key);
    </pre> <p>Locks and unlocks the value for an individual key of a hash. The value of a locked key cannot be changed.</p> <p>Unless %hash has already been locked the key/value could be deleted regardless of this setting.</p> <p>Returns a reference to the %hash.</p> </dd> 
<dt><b>lock_hash</b></dt> 
 
<dt><b>unlock_hash</b></dt> 
<dd> <pre>    lock_hash(%hash);
    </pre> <p><b>lock_hash()</b> locks an entire hash, making all keys and values read-only. No value can be changed, no keys can be added or deleted.</p>  <pre>    unlock_hash(%hash);
    </pre> <p><b>unlock_hash()</b> does the opposite of <b>lock_hash()</b>. All keys and values are made writable. All values can be changed and keys can be added and deleted.</p> <p>Returns a reference to the %hash.</p> </dd> 
<dt><b>lock_hash_recurse</b></dt> 
 
<dt><b>unlock_hash_recurse</b></dt> 
<dd> <pre>    lock_hash_recurse(%hash);
    </pre> <p><b>lock_hash()</b> locks an entire hash and any hashes it references recursively, making all keys and values read-only. No value can be changed, no keys can be added or deleted.</p> <p>This method <b>only</b> recurses into hashes that are referenced by another hash. Thus a Hash of Hashes (HoH) will all be restricted, but a Hash of Arrays of Hashes (HoAoH) will only have the top hash restricted.</p>  <pre>    unlock_hash_recurse(%hash);
    </pre> <p><b>unlock_hash_recurse()</b> does the opposite of <b>lock_hash_recurse()</b>. All keys and values are made writable. All values can be changed and keys can be added and deleted. Identical recursion restrictions apply as to <b>lock_hash_recurse()</b>.</p> <p>Returns a reference to the %hash.</p> </dd> 
<dt><b>hashref_locked</b></dt> 
 
<dt><b>hash_locked</b></dt> 
<dd> <pre>  hashref_locked(\%hash) and print &quot;Hash is locked!\n&quot;;
  hash_locked(%hash) and print &quot;Hash is locked!\n&quot;;
    </pre> <p>Returns true if the hash and its keys are locked.</p> </dd> 
<dt><b>hashref_unlocked</b></dt> 
 
<dt><b>hash_unlocked</b></dt> 
<dd> <pre>  hashref_unlocked(\%hash) and print &quot;Hash is unlocked!\n&quot;;
  hash_unlocked(%hash) and print &quot;Hash is unlocked!\n&quot;;
    </pre> <p>Returns true if the hash and its keys are unlocked.</p> </dd> 
<dt><b>legal_keys</b></dt> 
<dd> <pre>  my @keys = legal_keys(%hash);
    </pre> <p>Returns the list of the keys that are legal in a restricted hash. In the case of an unrestricted hash this is identical to calling keys(%hash).</p> </dd> 
<dt><b>hidden_keys</b></dt> 
<dd> <pre>  my @keys = hidden_keys(%hash);
    </pre> <p>Returns the list of the keys that are legal in a restricted hash but do not have a value associated to them. Thus if 'foo' is a &quot;hidden&quot; key of the %hash it will return false for both &quot;defined&quot; and &quot;exists&quot; tests.</p> <p>In the case of an unrestricted hash this will return an empty list.</p> <p><b>NOTE</b> this is an experimental feature that is heavily dependent on the current implementation of restricted hashes. Should the implementation change, this routine may become meaningless, in which case it will return an empty list.</p> </dd> 
<dt><b>all_keys</b></dt> 
<dd> <pre>  all_keys(%hash,@keys,@hidden);
    </pre> <p>Populates the arrays @keys with the all the keys that would pass an &quot;exists&quot; tests, and populates @hidden with the remaining legal keys that have not been utilized.</p> <p>Returns a reference to the hash.</p> <p>In the case of an unrestricted hash this will be equivalent to</p>  <pre>  $ref = do {
      @keys = keys %hash;
      @hidden = ();
      \%hash
  };
    </pre> <p><b>NOTE</b> this is an experimental feature that is heavily dependent on the current implementation of restricted hashes. Should the implementation change this routine may become meaningless in which case it will behave identically to how it would behave on an unrestricted hash.</p> </dd> 
<dt><b>hash_seed</b></dt> 
<dd> <pre>    my $hash_seed = hash_seed();
    </pre> <p><b>hash_seed()</b> returns the seed bytes used to randomise hash ordering.</p> <p><b>Note that the hash seed is sensitive information</b>: by knowing it one can craft a denial-of-service attack against Perl code, even remotely, see &quot;Algorithmic Complexity Attacks&quot; in perlsec for more information. <b>Do not disclose the hash seed</b> to people who don't need to know it. See also &quot;PERL_HASH_SEED_DEBUG&quot; in perlrun.</p> <p>Prior to Perl 5.17.6 this function returned a UV, it now returns a string, which may be of nearly any size as determined by the hash function your Perl has been built with. Possible sizes may be but are not limited to 4 bytes (for most hash algorithms) and 16 bytes (for siphash).</p> </dd> 
<dt><b>hash_value</b></dt> 
<dd> <pre>    my $hash_value = hash_value($string);
    my $hash_value = hash_value($string, $seed);
    </pre> <p>hash_value($string) returns the current perl's internal hash value for a given string. &quot;hash_value($string, $seed)&quot; returns the hash value as if computed with a different seed. If the custom seed is too short, the function errors out. The minimum length of the seed is implementation-dependent.</p> <p>Returns a 32-bit integer representing the hash value of the string passed in. The 1-parameter value is only reliable for the lifetime of the process. It may be different depending on invocation, environment variables, perl version, architectures, and build options.</p> <p><b>Note that the hash value of a given string is sensitive information</b>: by knowing it one can deduce the hash seed which in turn can allow one to craft a denial-of-service attack against Perl code, even remotely, see &quot;Algorithmic Complexity Attacks&quot; in perlsec for more information. <b>Do not disclose the hash value of a string</b> to people who don't need to know it. See also &quot;PERL_HASH_SEED_DEBUG&quot; in perlrun.</p> </dd> 
<dt><b>bucket_info</b></dt> 
<dd>Return a set of basic information about a hash.  <pre>    my ($keys, $buckets, $used, @length_counts)= bucket_info($hash);
    </pre> <p>Fields are as follows:</p>  <pre>    0: Number of keys in the hash
    1: Number of buckets in the hash
    2: Number of used buckets in the hash
    rest : list of counts, Kth element is the number of buckets
           with K keys in it.
    </pre> <p>See also <b>bucket_stats()</b> and <b>bucket_array()</b>.</p> </dd> 
<dt><b>bucket_stats</b></dt> 
<dd>Returns a list of statistics about a hash.  <pre> my ($keys, $buckets, $used, $quality, $utilization_ratio,
        $collision_pct, $mean, $stddev, @length_counts)
    = bucket_stats($hashref);
    </pre> <p>Fields are as follows:</p>  <pre>    0: Number of keys in the hash
    1: Number of buckets in the hash
    2: Number of used buckets in the hash
    3: Hash Quality Score
    4: Percent of buckets used
    5: Percent of keys which are in collision
    6: Mean bucket length of occupied buckets
    7: Standard Deviation of bucket lengths of occupied buckets
    rest : list of counts, Kth element is the number of buckets
           with K keys in it.
    </pre> <p>See also <b>bucket_info()</b> and <b>bucket_array()</b>.</p> <p>Note that Hash Quality Score would be 1 for an ideal hash, numbers close to and below 1 indicate good hashing, and number significantly above indicate a poor score. In practice it should be around 0.95 to 1.05. It is defined as:</p>  <pre> $score= sum( $count[$length] * ($length * ($length + 1) / 2) )
            /
            ( ( $keys / 2 * $buckets ) *
              ( $keys + ( 2 * $buckets ) - 1 ) )
    </pre> <p>The formula is from the Red Dragon book (reformulated to use the data available) and is documented at &lt;http://www.strchr.com/hash_functions&gt;</p> </dd> 
<dt><b>bucket_array</b></dt> 
<dd> <pre>    my $array= bucket_array(\%hash);
    </pre> <p>Returns a packed representation of the bucket array associated with a hash. Each element of the array is either an integer K, in which case it represents K empty buckets, or a reference to another array which contains the keys that are in that bucket.</p> <p><b>Note that the information returned by bucket_array is sensitive information</b>: by knowing it one can directly attack perl's hash function which in turn may allow one to craft a denial-of-service attack against Perl code, even remotely, see &quot;Algorithmic Complexity Attacks&quot; in perlsec for more information. <b>Do not disclose the output of this function</b> to people who don't need to know it. See also &quot;PERL_HASH_SEED_DEBUG&quot; in perlrun. This function is provided strictly for debugging and diagnostics purposes only, it is hard to imagine a reason why it would be used in production code.</p> </dd> 
<dt><b>bucket_stats_formatted</b></dt> 
<dd> <pre>  print bucket_stats_formatted($hashref);
    </pre> <p>Return a formatted report of the information returned by <b>bucket_stats()</b>. An example report looks like this:</p>  <pre> Keys: 50 Buckets: 33/64 Quality-Score: 1.01 (Good)
 Utilized Buckets: 51.56% Optimal: 78.12% Keys In Collision: 34.00%
 Chain Length - mean: 1.52 stddev: 0.66
 Buckets 64          [0000000000000000000000000000000111111111111111111122222222222333]
 Len   0 Pct:  48.44 [###############################]
 Len   1 Pct:  29.69 [###################]
 Len   2 Pct:  17.19 [###########]
 Len   3 Pct:   4.69 [###]
 Keys    50          [11111111111111111111111111111111122222222222222333]
 Pos   1 Pct:  66.00 [#################################]
 Pos   2 Pct:  28.00 [##############]
 Pos   3 Pct:   6.00 [###]
    </pre> <p>The first set of stats gives some summary statistical information, including the quality score translated into &quot;Good&quot;, &quot;Poor&quot; and &quot;Bad&quot;, (score&lt;=1.05, score&lt;=1.2, score&gt;1.2). See the documentation in <b>bucket_stats()</b> for more details.</p> <p>The two sets of barcharts give stats and a visual indication of performance of the hash.</p> <p>The first gives data on bucket chain lengths and provides insight on how much work a fetch *miss* will take. In this case we have to inspect every item in a bucket before we can be sure the item is not in the list. The performance for an insert is equivalent to this case, as is a delete where the item is not in the hash.</p> <p>The second gives data on how many keys are at each depth in the chain, and gives an idea of how much work a fetch *hit* will take. The performance for an update or delete of an item in the hash is equivalent to this case.</p> <p>Note that these statistics are summary only. Actual performance will depend on real hit/miss ratios accessing the hash. If you are concerned by hit ratios you are recommended to &quot;oversize&quot; your hash by using something like:</p>  <pre>   keys(%hash)= keys(%hash) &lt;&lt; $k;
    </pre> <p>With $k chosen carefully, and likely to be a small number like 1 or 2. In theory the larger the bucket array the less chance of collision.</p> </dd> 
<dt><b>hv_store</b></dt> 
<dd> <pre>  my $sv = 0;
  hv_store(%hash,$key,$sv) or die &quot;Failed to alias!&quot;;
  $hash{$key} = 1;
  print $sv; # prints 1
    </pre> <p>Stores an alias to a variable in a hash instead of copying the value.</p> </dd> 
<dt><b>hash_traversal_mask</b></dt> 
<dd>As of Perl 5.18 every hash has its own hash traversal order, and this order changes every time a new element is inserted into the hash. This functionality is provided by maintaining an unsigned integer mask (U32) which is xor'ed with the actual bucket id during a traversal of the hash buckets using <b>keys()</b>, <b>values()</b> or <b>each()</b>. <p>You can use this subroutine to get and set the traversal mask for a specific hash. Setting the mask ensures that a given hash will produce the same key order. <b>Note</b> that this does <b>not</b> guarantee that <b>two</b> hashes will produce the same key order for the same hash seed and traversal mask, items that collide into one bucket may have different orders regardless of this setting.</p> </dd> 
<dt><b>bucket_ratio</b></dt> 
<dd>This function behaves the same way that scalar(%hash) behaved prior to Perl 5.25. Specifically if the hash is tied, then it calls the SCALAR tied hash method, if untied then if the hash is empty it return 0, otherwise it returns a string containing the number of used buckets in the hash, followed by a slash, followed by the total number of buckets in the hash.  <pre>    my %hash=(&quot;foo&quot;=&gt;1);
    print Hash::Util::bucket_ratio(%hash); # prints &quot;1/8&quot;
    </pre> </dd> 
<dt><b>used_buckets</b></dt> 
<dd>This function returns the count of used buckets in the hash. It is expensive to calculate and the value is NOT cached, so avoid use of this function in production code.</dd> 
<dt><b>num_buckets</b></dt> 
<dd>This function returns the total number of buckets the hash holds, or would hold if the array were created. (When a hash is freshly created the array may not be allocated even though this value will be non-zero.)</dd>
</dl> <h3>Operating on references to hashes</h3>
<p>Most subroutines documented in this module have equivalent versions that operate on references to hashes instead of native hashes. The following is a list of these subs. They are identical except in name and in that instead of taking a %hash they take a $hashref, and additionally are not prototyped.</p>
<dl> 
<dt>lock_ref_keys</dt> 
 
<dt>unlock_ref_keys</dt> 
 
<dt>lock_ref_keys_plus</dt> 
 
<dt>lock_ref_value</dt> 
 
<dt>unlock_ref_value</dt> 
 
<dt>lock_hashref</dt> 
 
<dt>unlock_hashref</dt> 
 
<dt>lock_hashref_recurse</dt> 
 
<dt>unlock_hashref_recurse</dt> 
 
<dt>hash_ref_unlocked</dt> 
 
<dt>legal_ref_keys</dt> 
 
<dt>hidden_ref_keys</dt> 

</dl> <h2>CAVEATS</h2>
<p>Note that the trapping of the restricted operations is not atomic: for example</p>

<pre>    eval { %hash = (illegal_key =&gt; 1) }
</pre>
<p>leaves the %hash empty rather than with its original contents.</p> <h2>BUGS</h2>
<p>The interface exposed by this module is very close to the current implementation of restricted hashes. Over time it is expected that this behavior will be extended and the interface abstracted further.</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt; on top of code by Nick Ing-Simmons and Jeffrey Friedl.</p>
<p><b>hv_store()</b> is from Array::RefElem, Copyright 2000 Gisle Aas.</p>
<p>Additional code by Yves Orton.</p>
<p>Description of &quot;hash_value($string, $seed)&quot; by Christopher Yeleighton &lt;ne01026@shark.2a.pl&gt;</p> <h2>SEE ALSO</h2>
<p>Scalar::Util, List::Util and &quot;Algorithmic Complexity Attacks&quot; in perlsec.</p>
<p>Hash::Util::FieldHash.</p>
