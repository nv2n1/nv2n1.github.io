---
title: "APR::BucketAlloc(3)"
name: "apr-bucketalloc"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-bucketalloc/"
description: "APR::BucketAlloc – Perl API for Bucket Allocation"
---

<p>APR::BucketAlloc – Perl API for Bucket Allocation</p> <h2>Synopsis</h2>
<pre><code>  use APR::BucketAlloc ();
  $ba = APR::BucketAlloc-&gt;new($pool);
  $ba-&gt;destroy;</code></pre><h2>Description</h2>
<p>&quot;APR::BucketAlloc&quot; is used for bucket allocation.</p> <h3>&quot;new&quot;</h3>
<p>Create an &quot;APR::BucketAlloc&quot; object:</p>

<pre>  $ba = APR::BucketAlloc-&gt;new($pool);
</pre>
<dl> 
<dt>class: &quot;APR::BucketAlloc&quot;</dt> 
 
<dt>arg1: $pool ( &quot;APR::Pool object&quot; )</dt> 
<dd>The pool used to create this object.</dd> 
<dt>ret: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
<dd>The new object.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This bucket allocation list (freelist) is used to create new buckets (via &quot;APR::Bucket-&gt;new&quot;) and bucket brigades (via &quot;APR::Brigade-&gt;new&quot;).</p>
<p>You only need to use this method if you aren't running under httpd. If you are running under mod_perl, you already have a bucket allocation available via &quot;$c-&gt;bucket_alloc&quot; and &quot;$bb-&gt;bucket_alloc&quot;.</p>
<p>Example:</p>

<pre>  use APR::BucketAlloc ();
  use APR::Pool ();
  my $ba = APR::BucketAlloc-&gt;(APR::Pool-&gt;pool);
  my $eos_b = APR::Bucket::eos_create($ba);
</pre> <h3>&quot;destroy&quot;</h3>
<p>Destroy an &quot;APR::BucketAlloc object&quot;:</p>

<pre>  $ba-&gt;destroy;
</pre>
<dl> 
<dt>arg1: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
<dd>The freelist to destroy.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Once destroyed this object may not be used again.</p>
<p>You need to destroy $ba <b>only</b> if you have created it via &quot;APR::BucketAlloc-&gt;new&quot;. If you try to destroy an allocation not created by this method, you will get a segmentation fault.</p>
<p>Moreover normally it is not necessary to destroy allocators, since the pool which created them will destroy them during that pool's cleanup phase.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
