---
title: "APR::BucketType(3)"
name: "apr-buckettype"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-buckettype/"
description: "APR::BucketType – Perl API for APR bucket types"
---

<p>APR::BucketType – Perl API for APR bucket types</p> <h2>Synopsis</h2>
<pre><code>  use APR::BucketType ();
  
  my $name = $b_type-&gt;name;</code></pre><h2>Description</h2>
<p>&quot;APR::BucketType&quot; allows you to query bucket object type properties.</p> <h2>API</h2>
<p>&quot;APR::BucketType&quot; provides the following functions and/or methods:</p> <h3>&quot;name&quot;</h3>
<p>Get the name of the bucket type:</p>

<pre>  my $bucket_type_name = $b_type-&gt;name;
</pre>
<dl> 
<dt>arg1: $b_type ( &quot;APR::BucketType object&quot; )</dt> 
 
<dt>ret: $bucket_type_name ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Example:</p>

<pre>  use APR::Bucket ();
  use APR::BucketType ();
  my $eos_b = APR::Bucket::eos_create($ba);
  my $b_type = $eos_b-&gt;type;
  my $name = $b_type-&gt;name;
</pre>
<p>Now $name contains <i>'EOS'</i>.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
