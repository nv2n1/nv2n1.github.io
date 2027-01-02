---
title: "Net::Amazon::S3::Client::Bucket(3)"
name: "net-amazon-s3-client-bucket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-client-bucket/"
description: "Net::Amazon::S3::Client::Bucket – An easy-to-use Amazon S3 client bucket"
---

<p>Net::Amazon::S3::Client::Bucket – An easy-to-use Amazon S3 client bucket</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>  # return the bucket name
  print $bucket-&gt;name . "\n";
  # return the bucket location constraint
  print "Bucket is in the " . $bucket-&gt;location_constraint . "\n";
  # return the ACL XML
  my $acl = $bucket-&gt;acl;
  # list objects in the bucket
  # this returns a L&lt;Data::Stream::Bulk&gt; object which returns a
  # stream of L&lt;Net::Amazon::S3::Client::Object&gt; objects, as it may
  # have to issue multiple API requests
  my $stream = $bucket-&gt;list;
  until ( $stream-&gt;is_done ) {
    foreach my $object ( $stream-&gt;items ) {
      ...
    }
  }
  # or list by a prefix
  my $prefix_stream = $bucket-&gt;list( { prefix =&gt; 'logs/' } );
  # returns a L&lt;Net::Amazon::S3::Client::Object&gt;, which can then
  # be used to get or put
  my $object = $bucket-&gt;object( key =&gt; 'this is the key' );
  # delete the bucket (it must be empty)
  $bucket-&gt;delete;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents buckets.</p> <h2>METHODS</h2> <h3>acl</h3>
<pre>  # return the ACL XML
  my $acl = $bucket-&gt;acl;
</pre> <h3>add_tags</h3>
<pre>        $bucket-&gt;add_tags (
                tags =&gt; { tag1 =&gt; 'val1', ... },
        )
</pre> <h3>delete_tags</h3>
<pre>        $bucket-&gt;delete_tags;
</pre> <h3>delete</h3>
<pre>  # delete the bucket (it must be empty)
  $bucket-&gt;delete;
</pre> <h3>list</h3>
<pre>  # list objects in the bucket
  # this returns a L&lt;Data::Stream::Bulk&gt; object which returns a
  # stream of L&lt;Net::Amazon::S3::Client::Object&gt; objects, as it may
  # have to issue multiple API requests
  my $stream = $bucket-&gt;list;
  until ( $stream-&gt;is_done ) {
    foreach my $object ( $stream-&gt;items ) {
      ...
    }
  }
  # or list by a prefix
  my $prefix_stream = $bucket-&gt;list( { prefix =&gt; 'logs/' } );
  # you can emulate folders by using prefix with delimiter
  # which shows only entries starting with the prefix but
  # not containing any more delimiter (thus no subfolders).
  my $folder_stream = $bucket-&gt;list( { prefix =&gt; 'logs/', delimiter =&gt; '/' } );
</pre> <h3>location_constraint</h3>
<pre>  # return the bucket location constraint
  print &quot;Bucket is in the &quot; . $bucket-&gt;location_constraint . &quot;\n&quot;;
</pre> <h3>name</h3>
<pre>  # return the bucket name
  print $bucket-&gt;name . &quot;\n&quot;;
</pre> <h3>object</h3>
<pre>  # returns a L&lt;Net::Amazon::S3::Client::Object&gt;, which can then
  # be used to get or put
  my $object = $bucket-&gt;object( key =&gt; 'this is the key' );
</pre> <h3>delete_multi_object</h3>
<pre>  # delete multiple objects using a multi object delete operation
  # Accepts a list of L&lt;Net::Amazon::S3::Client::Object or String&gt; objects.
  $bucket-&gt;delete_multi_object($object1, $object2)
</pre> <h3>object_class</h3>
<pre>  # returns string &quot;Net::Amazon::S3::Client::Object&quot;
  # allowing subclasses to add behavior.
  my $object_class = $bucket-&gt;object_class;
</pre> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
