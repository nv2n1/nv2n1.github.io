---
title: "APR::Brigade(3)"
name: "apr-brigade"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-brigade/"
description: "APR::Brigade – Perl API for manipulating APR Bucket Brigades"
---

<p>APR::Brigade – Perl API for manipulating APR Bucket Brigades</p> <h2>Synopsis</h2>
<pre><code>  use APR::Brigade ();
  
  $bb = APR::Brigade-&gt;new($r-&gt;pool, $c-&gt;bucket_alloc);
  $ba = $bb-&gt;bucket_alloc();
  $pool = $bb-&gt;pool;
  
  $bb-&gt;insert_head($b);
  $bb-&gt;insert_tail($b);
  
  $b_first = $bb-&gt;first;
  $b_last  = $bb-&gt;last;
  
  $b_prev = $bb-&gt;prev($b_last);
  $b_next = $bb-&gt;next($b);
  
  $bb2 = APR::Brigade-&gt;new($r-&gt;pool, $c-&gt;bucket_alloc);
  $bb1-&gt;concat($bb2);
  
  $len = $bb-&gt;flatten($data);
  $len = $bb2-&gt;flatten($data, $wanted);
  
  $len = $bb-&gt;length;
  $bb3 = $bb-&gt;split($b_last);
  
  last if $bb-&gt;is_empty();
  $bb-&gt;cleanup();
  $bb-&gt;destroy();</code></pre><h2>Description</h2>
<p>&quot;APR::Brigade&quot; allows you to create, manipulate and delete APR bucket brigades.</p> <h2>API</h2>
<p>&quot;APR::Brigade&quot; provides the following functions and/or methods:</p> <h3>&quot;cleanup&quot;</h3>
<p>Empty out an entire bucket brigade:</p>

<pre>  $bb-&gt;cleanup;
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The brigade to cleanup</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method destroys all of the buckets within the bucket brigade's bucket list. This is similar to destroy(), except that it does not deregister the brigade's pool() cleanup function.</p>
<p>Generally, you should use destroy(). This function can be useful in situations where you have a single brigade that you wish to reuse many times by destroying all of the buckets in the brigade and putting new buckets into it later.</p> <h3>&quot;concat&quot;</h3>
<p>Concatenate brigade $bb2 onto the end of brigade $bb1, leaving brigade $bb2 empty:</p>

<pre>  $bb1-&gt;concat($bb2);
</pre>
<dl> 
<dt>obj: $bb1 ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The brigade to concatenate to.</dd> 
<dt>arg1: $bb2 ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The brigade to concatenate and empty afterwards.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;destroy&quot;</h3>
<p>destroy an entire bucket brigade, includes all of the buckets within the bucket brigade's bucket list.</p>

<pre>  $bb-&gt;destroy();
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The bucket brigade to destroy.</dd> 
<dt>ret: no return value</dt> 
 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;is_empty&quot;</h3>
<p>Test whether the bucket brigade is empty</p>

<pre>  $ret = $bb-&gt;is_empty();
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>ret: $ret ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;first&quot;</h3>
<p>Return the first bucket in a brigade</p>

<pre>  $b_first = $bb-&gt;first;
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>ret: $b_first ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The first bucket in the bucket brigade $bb. <p>&quot;undef&quot; is returned if there are no buckets in $bb.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;flatten&quot;</h3>
<p>Get the data from buckets in the bucket brigade as one string</p>

<pre>  $len = $bb-&gt;flatten($buffer);
  $len = $bb-&gt;flatten($buffer, $wanted);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>arg1: $buffer ( SCALAR )</dt> 
<dd>The buffer to fill. All previous data will be lost.</dd> 
<dt>opt arg2: $wanted ( number )</dt> 
<dd>If no argument is passed then all data will be returned. If $wanted is specified -- that number or less bytes will be returned.</dd> 
<dt>ret: $len ( number )</dt> 
<dd>How many bytes were actually read. <p>$buffer gets populated with the string that is read. It will contain an empty string if there was nothing to read.</p> </dd> 
<dt>since: 2.0.00</dt> 
 
<dt>excpt: &quot;APR::Error&quot;</dt> 

</dl> <h3>&quot;insert_head&quot;</h3>
<p>Insert a list of buckets at the front of a brigade</p>

<pre>  $bb-&gt;insert_head($b);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>Brigade to insert into</dd> 
<dt>arg1: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>the bucket to insert. More buckets could be attached to that bucket.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;insert_tail&quot;</h3>
<p>Insert a list of buckets at the end of a brigade</p>

<pre>  $bb-&gt;insert_tail($b);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>Brigade to insert into</dd> 
<dt>arg1: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>the bucket to insert. More buckets could be attached to that bucket.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;last&quot;</h3>
<p>Return the last bucket in the brigade</p>

<pre>  $b_last = $bb-&gt;last;
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>ret: $b_last ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The last bucket in the bucket brigade $bb. <p>&quot;undef&quot; is returned if there are no buckets in $bb.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;length&quot;</h3>
<p>Return the total length of the data in the brigade (not the number of buckets)</p>

<pre>  $len = $bb-&gt;length;
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>ret: $len ( number )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;new&quot;</h3>
<pre>  my $nbb = APR::Brigade-&gt;new($p, $bucket_alloc);
  my $nbb =          $bb-&gt;new($p, $bucket_alloc);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object or class&quot; )</dt> 
 
<dt>arg1: $p ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>arg2: $bucket_alloc ( &quot;APR::BucketAlloc object&quot; )</dt> 
 
<dt>ret: $nbb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>a newly created bucket brigade object</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>
<p>Create a new bucket brigade, using the request object's pool:</p>

<pre>  use Apache2::Connection ();
  use Apache2::RequestRec ();
  use APR::Brigade ();
  my $bb = APR::Brigade-&gt;new($r-&gt;pool, $r-&gt;connection-&gt;bucket_alloc);
</pre> <h3>&quot;bucket_alloc&quot;</h3>
<p>Get the bucket allocator associated with this brigade.</p>

<pre>  my $ba = $bb-&gt;bucket_alloc();
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object or class&quot; )</dt> 
 
<dt>ret: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;next&quot;</h3>
<p>Return the next bucket in a brigade</p>

<pre>  $b_next = $bb-&gt;next($b);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>arg1: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The bucket after which the next bucket $b_next is located</dd> 
<dt>ret: $b_next ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The next bucket after bucket $b. <p>&quot;undef&quot; is returned if there is no next bucket (i.e. $b is the last bucket).</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;pool&quot;</h3>
<p>The pool the brigade is associated with.</p>

<pre>  $pool = $bb-&gt;pool;
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>ret: $pool ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The data is not allocated out of the pool, but a cleanup is registered with this pool. If the brigade is destroyed by some mechanism other than pool destruction, the destroying function is responsible for killing the registered cleanup.</p> <h3>&quot;prev&quot;</h3>
<p>Return the previous bucket in the brigade</p>

<pre>  $b_prev = $bb-&gt;prev($b);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
 
<dt>arg1: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The bucket located after bucket $b_prev</dd> 
<dt>ret: $b_prev ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The bucket located before bucket $b. <p>&quot;undef&quot; is returned if there is no previous bucket (i.e. $b is the first bucket).</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;split&quot;</h3>
<p>Split a bucket brigade into two, such that the given bucket is the first in the new bucket brigade.</p>

<pre>  $bb2 = $bb-&gt;split($b);
</pre>
<dl> 
<dt>obj: $bb ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The brigade to split</dd> 
<dt>arg1: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The first bucket of the new brigade</dd> 
<dt>ret: $bb2 ( &quot;APR::Brigade object&quot; )</dt> 
<dd>The new brigade.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This function is useful when a filter wants to pass only the initial part of a brigade to the next filter.</p>
<p>Example:</p>
<p>Create a bucket brigade with three buckets, and split it into two brigade such that the second brigade will have the last two buckets.</p>

<pre>  my $bb1 = APR::Brigade-&gt;new($r-&gt;pool, $c-&gt;bucket_alloc);
  my $ba  = $c-&gt;bucket_alloc();
  $bb1-&gt;insert_tail(APR::Bucket-&gt;new($ba, &quot;1&quot;));
  $bb1-&gt;insert_tail(APR::Bucket-&gt;new($ba, &quot;2&quot;));
  $bb1-&gt;insert_tail(APR::Bucket-&gt;new($ba, &quot;3&quot;));
</pre>
<p>$bb1 now contains buckets &quot;1&quot;, &quot;2&quot;, &quot;3&quot;. Now do the split at the second bucket:</p>

<pre>  my $b = $bb1-&gt;first; # 1
  $b = $bb1-&gt;next($b); # 2
  my $bb2 = $bb1-&gt;split($b);
</pre>
<p>Now $bb1 contains bucket &quot;1&quot;. $bb2 contains buckets: &quot;2&quot;, &quot;3&quot;</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
