---
title: "APR::Bucket(3)"
name: "apr-bucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-bucket/"
description: "APR::Bucket – Perl API for manipulating APR Buckets"
---

<p>APR::Bucket – Perl API for manipulating APR Buckets</p> <h2>Synopsis</h2>
<pre><code>  use APR::Bucket ();
  my $ba = $c-&gt;bucket_alloc;
  
  $b1 = APR::Bucket-&gt;new($ba, "aaa");
  $b2 = APR::Bucket::eos_create($ba);
  $b3 = APR::Bucket::flush_create($ba);
  
  $b2-&gt;is_eos;
  $b3-&gt;is_flush;
  
  $len = $b1-&gt;length;
  $len = $b1-&gt;read($data);
  $type = $b1-&gt;type;
  
  $b1-&gt;insert_after($b2);
  $b1-&gt;insert_before($b3);
  $b1-&gt;remove;
  $b1-&gt;destroy;
  
  $b2-&gt;delete; # remove+destroy
  
  $b4 = APR::Bucket-&gt;new($ba, "to be setaside");
  $b4-&gt;setaside($pool);</code></pre><h2>Description</h2>
<p>&quot;APR::Bucket&quot; allows you to create, manipulate and delete APR buckets.</p>
<p>You will probably find the various insert methods confusing, the tip is to read the function right to left. The following code sample helps to visualize the operations:</p>

<pre>  my $bb = APR::Brigade-&gt;new($r-&gt;pool, $ba);
  my $d1 = APR::Bucket-&gt;new($ba, &quot;d1&quot;);
  my $d2 = APR::Bucket-&gt;new($ba, &quot;d2&quot;);
  my $f1 = APR::Bucket::flush_create($ba);
  my $f2 = APR::Bucket::flush_create($ba);
  my $e1 = APR::Bucket::eos_create($ba);
                           # head-&gt;tail
  $bb-&gt;insert_head(  $d1); # head-&gt;d1-&gt;tail
  $d1-&gt;insert_after( $d2); # head-&gt;d1-&gt;d2-&gt;tail
  $d2-&gt;insert_before($f1); # head-&gt;d1-&gt;f1-&gt;d2-&gt;tail
  $d2-&gt;insert_after( $f2); # head-&gt;d1-&gt;f1-&gt;d2-&gt;f2-&gt;tail
  $bb-&gt;insert_tail(  $e1); # head-&gt;d1-&gt;f1-&gt;d2-&gt;f2-&gt;e1-&gt;tail
</pre> <h2>API</h2>
<p>&quot;APR::Bucket&quot; provides the following functions and/or methods:</p> <h3>&quot;delete&quot;</h3>
<p>Tell the bucket to remove itself from the bucket brigade it belongs to, and destroy itself.</p>

<pre>  $bucket-&gt;delete();
</pre>
<dl> 
<dt>obj: $bucket ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>If the bucket is not attached to any bucket brigade then this operation just destroys the bucket.</p>
<p>&quot;delete&quot; is a convenience wrapper, internally doing:</p>

<pre>  $b-&gt;remove;
  $b-&gt;destroy;
</pre>
<p>Examples:</p>
<p>Assuming that $bb already exists and filled with buckets, replace the existing data buckets with new buckets with upcased data;</p>

<pre>  for (my $b = $bb-&gt;first; $b; $b = $bb-&gt;next($b)) {
     if ($b-&gt;read(my $data)) {
          my $nb = APR::Bucket-&gt;new($bb-&gt;bucket_alloc, uc $data);
          $b-&gt;insert_before($nb);
          $b-&gt;delete;
          $b = $nb;
      }
  }
</pre> <h3>&quot;destroy&quot;</h3>
<p>Free the resources used by a bucket. If multiple buckets refer to the same resource it is freed when the last one goes away.</p>

<pre>  $bucket-&gt;destroy();
</pre>
<dl> 
<dt>obj: $bucket ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>A bucket needs to be destroyed if it was removed from a bucket brigade, to avoid memory leak.</p>
<p>If a bucket is linked to a bucket brigade, it needs to be removed from it, before it can be destroyed.</p>
<p>Usually instead of calling:</p>

<pre>  $b-&gt;remove;
  $b-&gt;destroy;
</pre>
<p>it's better to call &quot;delete&quot; which does exactly that.</p> <h3>&quot;eos_create&quot;</h3>
<p>Create an <i>EndOfStream</i> bucket.</p>

<pre>  $b = APR::Bucket::eos_create($ba);
</pre>
<dl> 
<dt>arg1: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
<dd>The freelist from which this bucket should be allocated</dd> 
<dt>ret: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The new bucket</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This bucket type indicates that there is no more data coming from down the filter stack. All filters should flush any buffered data at this point.</p>
<p>Example:</p>

<pre>  use APR::Bucket ();
  use Apache2::Connection ();
  my $ba = $c-&gt;bucket_alloc;
  my $eos_b = APR::Bucket::eos_create($ba);
</pre> <h3>&quot;flush_create&quot;</h3>
<p>Create a flush bucket.</p>

<pre>  $b = APR::Bucket::flush_create($ba);
</pre>
<dl> 
<dt>arg1: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
<dd>The freelist from which this bucket should be allocated</dd> 
<dt>ret: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The new bucket</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This bucket type indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.</p> <h3>&quot;insert_after&quot;</h3>
<p>Insert a list of buckets after a specified bucket</p>

<pre>  $after_bucket-&gt;insert_after($add_bucket);
</pre>
<dl> 
<dt>obj: $after_bucket ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The bucket to insert after</dd> 
<dt>arg1: $add_bucket ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The buckets to insert. It says buckets, since $add_bucket may have more buckets attached after itself.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;insert_before&quot;</h3>
<p>Insert a list of buckets before a specified bucket</p>

<pre>  $before_bucket-&gt;insert_before($add_bucket);
</pre>
<dl> 
<dt>obj: $before_bucket ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The bucket to insert before</dd> 
<dt>arg1: $add_bucket ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The buckets to insert. It says buckets, since $add_bucket may have more buckets attached after itself.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;is_eos&quot;</h3>
<p>Determine if a bucket is an EOS bucket</p>

<pre>  $ret = $bucket-&gt;is_eos();
</pre>
<dl> 
<dt>obj: $bucket ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: $ret ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;is_flush&quot;</h3>
<p>Determine if a bucket is a FLUSH bucket</p>

<pre>  $ret = $bucket-&gt;is_flush();
</pre>
<dl> 
<dt>obj: $bucket ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: $ret ( boolean )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;length&quot;</h3>
<p>Get the length of the data in the bucket.</p>

<pre>  $len = $b-&gt;length;
</pre>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: $len ( integer )</dt> 
<dd>If the length is unknown, $len value will be -1.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;new&quot;</h3>
<p>Create a new bucket and initialize it with data:</p>

<pre>  $nb = APR::Bucket-&gt;new($ba, $data);
  $nb =          $b-&gt;new($ba, $data);
  $nb = APR::Bucket-&gt;new($ba, $data, $offset);
  $nb = APR::Bucket-&gt;new($ba, $data, $offset, $len);
</pre>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object or class&quot; )</dt> 
 
<dt>arg1: $ba ( &quot;APR::BucketAlloc object&quot; )</dt> 
 
<dt>arg2: $data ( string )</dt> 
<dd>The data to initialize with. <p><b>Important:</b> in order to avoid unnecessary data copying the variable is stored in the bucket object. That means that if you modify $data after passing it to new() you will modify the data in the bucket as well. To avoid that pass to new() a copy which you won't modify.</p> </dd> 
<dt>opt arg3: $offset ( number )</dt> 
<dd>Optional offset inside $data. Default: 0.</dd> 
<dt>opt arg4: $len ( number )</dt> 
<dd>Optional partial length to read. <p>If $offset is specified, then:</p>  <pre>  length $buffer - $offset;
    </pre> <p>will be used. Otherwise the default is to use:</p>  <pre>  length $buffer;
    </pre> </dd> 
<dt>ret: $nb ( &quot;APR::Bucket object&quot; )</dt> 
<dd>a newly created bucket object</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<ul> <li>Create a new bucket using a whole string:  <pre>  use APR::Bucket ();
  my $data = &quot;my data&quot;;
  my $b = APR::Bucket-&gt;new($ba, $data);
    </pre> <p>now the bucket contains the string <i>'my data'</i>.</p> </li> <li>Create a new bucket using a sub-string:  <pre>  use APR::Bucket ();
  my $data   = &quot;my data&quot;;
  my $offset = 3;
  my $b = APR::Bucket-&gt;new($ba, $data, $offset);
    </pre> <p>now the bucket contains the string <i>'data'</i>.</p> </li> <li>Create a new bucket not using the whole length and starting from an offset:  <pre>  use APR::Bucket ();
  my $data   = &quot;my data&quot;;
  my $offset = 3;
  my $len    = 3;
  my $b = APR::Bucket-&gt;new($ba, $data, $offset, $len);
    </pre> <p>now the bucket contains the string <i>'dat'</i>.</p> </li>
</ul> <h3>&quot;read&quot;</h3>
<p>Read the data from the bucket.</p>

<pre>  $len = $b-&gt;read($buffer);
  $len = $b-&gt;read($buffer, $block);
</pre>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object&quot; )</dt> 
<dd>The bucket to read from</dd> 
<dt>arg1: $buffer ( SCALAR )</dt> 
<dd>The buffer to fill. All previous data will be lost.</dd> 
<dt>opt arg2: $block ( &quot;APR::Const :read_type constant&quot; )</dt> 
<dd>optional reading mode constant. <p>By default the read is blocking, via &quot;APR::Const::BLOCK_READ constant&quot;.</p> </dd> 
<dt>ret: $len ( number )</dt> 
<dd>How many bytes were actually read <p>$buffer gets populated with the string that is read. It will contain an empty string if there was nothing to read.</p> </dd> 
<dt>since: 2.0.00</dt> 
 
<dt>excpt: &quot;APR::Error&quot;</dt> 

</dl>
<p>It's important to know that certain bucket types (e.g. file bucket), may perform a split and insert extra buckets following the current one. Therefore never call &quot;$b-&gt;remove&quot;, before calling &quot;$b-&gt;read&quot;, or you may lose data.</p>
<p>Examples:</p>
<p>Blocking read:</p>

<pre>  my $len = $b-&gt;read(my $buffer);
</pre>
<p>Non-blocking read:</p>

<pre>  use APR::Const -compile 'NONBLOCK_READ';
  my $len = $b-&gt;read(my $buffer, APR::Const::NONBLOCK_READ);
</pre> <h3>&quot;remove&quot;</h3>
<p>Tell the bucket to remove itself from the bucket brigade it belongs to.</p>

<pre>  $bucket-&gt;remove();
</pre>
<dl> 
<dt>obj: $bucket ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>If the bucket is not attached to any bucket brigade then this operation doesn't do anything.</p>
<p>When the bucket is removed, it's not not destroyed. Usually this is done in order to move the bucket to another bucket brigade. Or to copy the data way before destroying the bucket. If the bucket wasn't moved to another bucket brigade it must be destroyed.</p>
<p>Examples:</p>
<p>Assuming that $bb1 already exists and filled with buckets, move every odd bucket number to $bb2 and every even to $bb3:</p>

<pre>  my $bb2 = APR::Brigade-&gt;new($c-&gt;pool, $c-&gt;bucket_alloc);
  my $bb3 = APR::Brigade-&gt;new($c-&gt;pool, $c-&gt;bucket_alloc);
  my $count = 0;
  while (my $bucket = $bb-&gt;first) {
      $count++;
      $bucket-&gt;remove;
      $count % 2
          ? $bb2-&gt;insert_tail($bucket)
          : $bb3-&gt;insert_tail($bucket);
  }
</pre> <h3>&quot;setaside&quot;</h3>
<p>Ensure the bucket's data lasts at least as long as the given pool:</p>

<pre>  my $status = $b-&gt;setaside($pool);
</pre>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>arg1: $pool ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>ret: ( &quot;APR::Const status constant&quot; )</dt> 
<dd>On success, &quot;APR::Const::SUCCESS&quot; is returned. Otherwise a failure code is returned.</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>when your code deals only with mod_perl buckets, you don't have to ask for the return value. If this method is called in the &quot;VOID&quot; context, i.e.:  <pre>  $b-&gt;setaside($pool);
    </pre> <p>mod_perl will do the error checking on your behalf, and if the return code is not &quot;APR::Const::SUCCESS&quot;, an &quot;APR::Error exception&quot; will be thrown.</p> <p>However if your code doesn't know which bucket types it may need to setaside, you may want to check the return code and deal with any errors. For example one of the possible error codes is &quot;APR::Const::ENOTIMPL&quot;. As of this writing the pipe and socket buckets can't setaside(), in which case you may want to look at the ap_save_brigade() implementation.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Usually setaside is called by certain output filters, in order to buffer socket writes of smaller buckets into a single write. This method works on all bucket types (not only the mod_perl bucket type), but as explained in the exceptions section, not all bucket types implement this method.</p>
<p>When a mod_perl bucket is setaside, its data is detached from the original perl scalar and copied into a pool bucket. That allows downstream filters to deal with the data originally owned by a Perl interpreter, making it possible for that interpreter to go away and do other things, or be destroyed.</p> <h3>&quot;type&quot;</h3>
<p>Get the type of the data in the bucket.</p>

<pre>  $type = $b-&gt;type;
</pre>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: $type ( &quot;APR::BucketType object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>You need to invoke &quot;APR::BucketType&quot; methods to access the data.</p>
<p>Example:</p>
<p>Create a flush bucket and read its type's name:</p>

<pre>  use APR::Bucket ();
  use APR::BucketType ();
  my $b = APR::Bucket::flush_create($ba);
  my $type = $b-&gt;type;
  my $type_name =  $type-&gt;name; # FLUSH
</pre>
<p>The type name will be <i>'FLUSH'</i> in this example.</p> <h2>Unsupported API</h2>
<p>&quot;APR::Socket&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;data&quot;</h3>
<pre>  $data = $b-&gt;data;
</pre>
<p>Gives a C pointer to the address of the data in the bucket. I can't see what use can be done of it in Perl.</p>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: $data ( C pointer )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h3>&quot;start&quot;</h3>
<pre>  $start = $b-&gt;start;
</pre>
<p>It gives the offset to when a new bucket is created with a non-zero offset value:</p>

<pre>  my $b = APR::Bucket-&gt;new($ba, $data, $offset, $len);
</pre>
<p>So if the offset was 3. $start will be 3 too.</p>
<p>I fail to see what it can be useful for to the end user (it's mainly used internally).</p>
<dl> 
<dt>obj: $b ( &quot;APR::Bucket object&quot; )</dt> 
 
<dt>ret: $start ( offset number )</dt> 
 
<dt>since: subject to change</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
