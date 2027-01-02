---
title: "Net::Amazon::S3::Client::Object(3)"
name: "net-amazon-s3-client-object"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-client-object/"
description: "Net::Amazon::S3::Client::Object – An easy-to-use Amazon S3 client object"
---

<p>Net::Amazon::S3::Client::Object – An easy-to-use Amazon S3 client object</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>  # show the key
  print $object-&gt;key . "\n";
  # show the etag of an existing object (if fetched by listing
  # a bucket)
  print $object-&gt;etag . "\n";
  # show the size of an existing object (if fetched by listing
  # a bucket)
  print $object-&gt;size . "\n";
  # to create a new object
  my $object = $bucket-&gt;object( key =&gt; 'this is the key' );
  $object-&gt;put('this is the value');
  # to get the value of an object
  my $value = $object-&gt;get;
  # to get the metadata of an object
  my %metadata = %{$object-&gt;head};
  # to see if an object exists
  if ($object-&gt;exists) { ... }
  # to delete an object
  $object-&gt;delete;
  # to create a new object which is publically-accessible with a
  # content-type of text/plain which expires on 2010-01-02
  my $object = $bucket-&gt;object(
    key          =&gt; 'this is the public key',
    acl          =&gt; Net::Amazon::S3::ACL::CANNED-&gt;PUBLIC_READ,
    content_type =&gt; 'text/plain',
    expires      =&gt; '2010-01-02',
  );
  $object-&gt;put('this is the public value');
  # return the URI of a publically-accessible object
  my $uri = $object-&gt;uri;
  # to view if an object is available for downloading
  # Basically, the storage class isn't GLACIER or the object was
  # fully restored
  $object-&gt;available;
  # to restore an object on a GLACIER storage class
  $object-&gt;restore(
    days =&gt; 1,
    tier =&gt; 'Standard',
  );
  # to store a new object with server-side encryption enabled
  my $object = $bucket-&gt;object(
    key        =&gt; 'my secret',
    encryption =&gt; 'AES256',
  );
  $object-&gt;put('this data will be stored using encryption.');
  # upload a file
  my $object = $bucket-&gt;object(
    key          =&gt; 'images/my_hat.jpg',
    content_type =&gt; 'image/jpeg',
  );
  $object-&gt;put_filename('hat.jpg');
  # upload a file if you already know its md5_hex and size
  my $object = $bucket-&gt;object(
    key          =&gt; 'images/my_hat.jpg',
    content_type =&gt; 'image/jpeg',
    etag         =&gt; $md5_hex,
    size         =&gt; $size,
  );
  $object-&gt;put_filename('hat.jpg');
  # download the value of the object into a file
  my $object = $bucket-&gt;object( key =&gt; 'images/my_hat.jpg' );
  $object-&gt;get_filename('hat_backup.jpg');
  # use query string authentication for object fetch
  my $object = $bucket-&gt;object(
    key          =&gt; 'images/my_hat.jpg',
    expires      =&gt; '2009-03-01',
  );
  my $uri = $object-&gt;query_string_authentication_uri();
        # use query string authentication for object upload
        my $object = $bucket-&gt;object(
                key          =&gt; 'images/my_hat.jpg',
                expires      =&gt; '2009-03-01',
        );
        my $uri = $object-&gt;query_string_authentication_uri_for_method('PUT');</code></pre><h2>DESCRIPTION</h2>
<p>This module represents objects in buckets.</p> <h2>METHODS</h2> <h3>range</h3>
<pre>        my $value = $object-&gt;range ('bytes=1024-10240')-&gt;get;
</pre>
<p>Provides simple interface to ranged download. See also Net::Amazon::S3::Client::Object::Range.</p> <h3>etag</h3>
<pre>  # show the etag of an existing object (if fetched by listing
  # a bucket)
  print $object-&gt;etag . &quot;\n&quot;;
</pre> <h3>delete</h3>
<pre>  # to delete an object
  $object-&gt;delete;
</pre> <h3>exists</h3>
<pre>  # to see if an object exists
  if ($object-&gt;exists) { ... }
</pre>
<p>Method doesn't report error when bucket or key doesn't exist.</p> <h3>get</h3>
<pre>  # to get the vaue of an object
  my $value = $object-&gt;get;
</pre> <h3>head</h3>
<pre>  # to get the metadata of an object
  my %metadata = %{$object-&gt;head};
</pre>
<p>Unlike &quot;exists&quot; this method does report error.</p> <h3>get_decoded</h3>
<pre>  # get the value of an object, and decode any Content-Encoding and/or
  # charset; see decoded_content in HTTP::Response
  my $value = $object-&gt;get_decoded;
</pre> <h3>get_filename</h3>
<pre>  # download the value of the object into a file
  my $object = $bucket-&gt;object( key =&gt; 'images/my_hat.jpg' );
  $object-&gt;get_filename('hat_backup.jpg');
</pre> <h3>last_modified, last_modified_raw</h3>
<pre>  # get the last_modified data as DateTime (slow)
  my $dt = $obj-&gt;last_modified;
  # or raw string in form '2015-05-15T10:12:40.000Z' (fast)
  # use this form if you are working with thousands of objects and
  # do not actually need an expensive DateTime for each of them
  my $raw = $obj-&gt;last_modified_raw;
</pre> <h3>key</h3>
<pre>  # show the key
  print $object-&gt;key . &quot;\n&quot;;
</pre> <h3>available</h3>
<pre>  # to view if an object is available for downloading
  # Basically, the storage class isn't GLACIER or the object was
  # fully restored
  $object-&gt;available;
</pre> <h3>restore</h3>
<pre>  # to restore an object on a GLACIER storage class
  $object-&gt;restore(
    days =&gt; 1,
    tier =&gt; 'Standard',
  );
</pre> <h3>put</h3>
<pre>  # to create a new object
  my $object = $bucket-&gt;object( key =&gt; 'this is the key' );
  $object-&gt;put('this is the value');
  # to create a new object which is publically-accessible with a
  # content-type of text/plain
  my $object = $bucket-&gt;object(
    key          =&gt; 'this is the public key',
    acl          =&gt; 'public-read',
    content_type =&gt; 'text/plain',
  );
  $object-&gt;put('this is the public value');
</pre>
<p>For &quot;acl&quot; refer Net::Amazon::S3::ACL.</p>
<p>You may also set Content-Encoding using &quot;content_encoding&quot;, and Content-Disposition using &quot;content_disposition&quot;.</p>
<p>You may specify the S3 storage class by setting &quot;storage_class&quot; to either &quot;standard&quot;, &quot;reduced_redundancy&quot;, &quot;standard_ia&quot;, &quot;onezone_ia&quot;, &quot;intelligent_tiering&quot;, &quot;glacier&quot;, or &quot;deep_archive&quot;; the default is &quot;standard&quot;.</p>
<p>You may set website-redirect-location object metadata by setting &quot;website_redirect_location&quot; to either another object name in the same bucket, or to an external URL.</p> <h3>put_filename</h3>
<pre>  # upload a file
  my $object = $bucket-&gt;object(
    key          =&gt; 'images/my_hat.jpg',
    content_type =&gt; 'image/jpeg',
  );
  $object-&gt;put_filename('hat.jpg');
  # upload a file if you already know its md5_hex and size
  my $object = $bucket-&gt;object(
    key          =&gt; 'images/my_hat.jpg',
    content_type =&gt; 'image/jpeg',
    etag         =&gt; $md5_hex,
    size         =&gt; $size,
  );
  $object-&gt;put_filename('hat.jpg');
</pre>
<p>You may also set Content-Encoding using &quot;content_encoding&quot;, and Content-Disposition using &quot;content_disposition&quot;.</p>
<p>You may specify the S3 storage class by setting &quot;storage_class&quot; to either &quot;standard&quot;, &quot;reduced_redundancy&quot;, &quot;standard_ia&quot;, &quot;onezone_ia&quot;, &quot;intelligent_tiering&quot;, &quot;glacier&quot;, or &quot;deep_archive&quot;; the default is &quot;standard&quot;.</p>
<p>You may set website-redirect-location object metadata by setting &quot;website_redirect_location&quot; to either another object name in the same bucket, or to an external URL.</p>
<p>User metadata may be set by providing a non-empty hashref as &quot;user_metadata&quot;.</p> <h3>query_string_authentication_uri</h3>
<pre>  # use query string authentication, forcing download with custom filename
  my $object = $bucket-&gt;object(
    key          =&gt; 'images/my_hat.jpg',
    expires      =&gt; '2009-03-01',
  );
  my $uri = $object-&gt;query_string_authentication_uri({
    'response-content-disposition' =&gt; 'attachment; filename=abc.doc',
  });
</pre> <h3>query_string_authentication_uri_for_method</h3>
<pre>        my $uri = $object-&gt;query_string_authentication_uri_for_method ('PUT');
</pre>
<p>Similar to &quot;query_string_authentication_uri&quot; but creates presigned uri for specified HTTP method (Signature V4 uses also HTTP method).</p>
<p>Methods providee authenticated uri only for direct object operations.</p>
<p>See &lt;https://docs.aws.amazon.com/AmazonS3/latest/dev/PresignedUrlUploadObject.html&gt;</p> <h3>size</h3>
<pre>  # show the size of an existing object (if fetched by listing
  # a bucket)
  print $object-&gt;size . &quot;\n&quot;;
</pre> <h3>uri</h3>
<pre>  # return the URI of a publically-accessible object
  my $uri = $object-&gt;uri;
</pre> <h3>initiate_multipart_upload</h3>
<pre>        #initiate a new multipart upload for this object
        my $object = $bucket-&gt;object(
                key         =&gt; 'massive_video.avi',
                acl         =&gt; ...,
        );
        my $upload_id = $object-&gt;initiate_multipart_upload;
</pre>
<p>For description of &quot;acl&quot; refer &quot;Net::Amazon::S3::ACL&quot;.</p> <h3>put_part</h3>
<pre>  #add a part to a multipart upload
  my $put_part_response = $object-&gt;put_part(
     upload_id      =&gt; $upload_id,
     part_number    =&gt; 1,
     value          =&gt; $chunk_content,
  );
  my $part_etag = $put_part_response-&gt;header('ETag')
  Returns an L&lt;HTTP::Response&gt; object. It is necessary to keep the ETags for
  each part, as these are required to complete the upload.
</pre> <h3>complete_multipart_upload</h3>
<pre>  #complete a multipart upload
  $object-&gt;complete_multipart_upload(
    upload_id       =&gt; $upload_id,
    etags           =&gt; [$etag_1, $etag_2],
    part_numbers    =&gt; [$part_number_1, $part_number2],
  );
  The etag and part_numbers parameters are ordered lists specifying the part
  numbers and ETags for each individual part of the multipart upload.
</pre> <h3>user_metadata</h3>
<pre>  my $object = $bucket-&gt;object(key =&gt; $key);
  my $content = $object-&gt;get; # or use $object-&gt;get_filename($filename)
  # return the user metadata downloaded, as a hashref
  my $user_metadata = $object-&gt;user_metadata;
</pre>
<p>To upload an object with user metadata, set &quot;user_metadata&quot; at construction time to a hashref, with no &quot;x-amz-meta-&quot; prefixes on the key names. When downloading an object, the &quot;get&quot;, &quot;get_decoded&quot; and &quot;get_filename&quot; ethods set the contents of &quot;user_metadata&quot; to the same format.</p> <h3>add_tags</h3>
<pre>        $object-&gt;add_tags (
                tags        =&gt; { tag1 =&gt; 'val1', tag2 =&gt; 'val2' },
        );
        $object-&gt;add_tags (
                tags        =&gt; { tag1 =&gt; 'val1', tag2 =&gt; 'val2' },
                version_id  =&gt; $version_id,
        );
</pre> <h3>delete_tags</h3>
<pre>        $object-&gt;delete_tags;
        $object-&gt;delete_tags (
                version_id  =&gt; $version_id,
        );
</pre> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
