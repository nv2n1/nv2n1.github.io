---
title: "Net::Amazon::S3::Bucket(3)"
name: "net-amazon-s3-bucket"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-bucket/"
description: "Net::Amazon::S3::Bucket – convenience object for working with Amazon S3 buckets"
---

<p>Net::Amazon::S3::Bucket – convenience object for working with Amazon S3 buckets</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Amazon::S3;
  my $bucket = $s3-&gt;bucket("foo");
  ok($bucket-&gt;add_key("key", "data"));
  ok($bucket-&gt;add_key("key", "data", {
     content_type =&gt; "text/html",
    'x-amz-meta-colour' =&gt; 'orange',
  }));
  # Enable server-side encryption
  ok($bucket-&gt;add_key("key", "data", {
     encryption =&gt; 'AES256',
  }));
  # the err and errstr methods just proxy up to the Net::Amazon::S3's
  # objects err/errstr methods.
  $bucket-&gt;add_key("bar", "baz") or
      die $bucket-&gt;err . $bucket-&gt;errstr;
  # fetch a key
  $val = $bucket-&gt;get_key("key");
  is( $val-&gt;{value},               'data' );
  is( $val-&gt;{content_type},        'text/html' );
  is( $val-&gt;{etag},                'b9ece18c950afbfa6b0fdbfa4ff731d3' );
  is( $val-&gt;{'x-amz-meta-colour'}, 'orange' );
  # fetch a part of the key
  $val = $bucket-&gt;get_key("key", { range =&gt; "bytes=1024-10240" });
  # returns undef on missing or on error (check $bucket-&gt;err)
  is(undef, $bucket-&gt;get_key("non-existing-key"));
  die $bucket-&gt;errstr if $bucket-&gt;err;
  # fetch a key's metadata
  $val = $bucket-&gt;head_key("key");
  is( $val-&gt;{value},               '' );
  is( $val-&gt;{content_type},        'text/html' );
  is( $val-&gt;{etag},                'b9ece18c950afbfa6b0fdbfa4ff731d3' );
  is( $val-&gt;{'x-amz-meta-colour'}, 'orange' );
  # delete a key
  ok($bucket-&gt;delete_key($key_name));
  ok(! $bucket-&gt;delete_key("non-exist-key"));
  # delete the entire bucket (Amazon requires it first be empty)
  $bucket-&gt;delete_bucket;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents an S3 bucket. You get a bucket object from the Net::Amazon::S3 object.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new bucket object. Expects a hash containing these two arguments:</p>
<dl> 
<dt>bucket</dt> 
 
<dt>account</dt> 

</dl> <h3>add_key</h3>
<p>Takes three positional parameters:</p>
<dl> 
<dt>key</dt> 
 
<dt>value</dt> 
 
<dt>configuration</dt> 
<dd>A hash of configuration data for this key.</dd>
</dl> <dl> 
<dt>acl</dt> 
 
<dt>encryption</dt> 
 
<dt>any additional HTTP header</dt> 

</dl> <p>See Net::Amazon::S3::Operation::Object::Add::Request for details</p> <p>Returns a boolean.</p> <h3>add_key_filename</h3>
<p>Use this to upload a large file to S3. Takes three positional parameters:</p>
<dl> 
<dt>key</dt> 
 
<dt>filename</dt> 
 
<dt>configuration</dt> 
<dd>A hash of configuration data for this key. (See synopsis);</dd>
</dl>
<p>Returns a boolean.</p> <h3>copy_key</h3>
<p>Creates (or replaces) a key, copying its contents from another key elsewhere in S3. Takes the following parameters:</p>
<dl> 
<dt>key</dt> 
<dd>The key to (over)write</dd> 
<dt>source</dt> 
<dd>Where to copy the key from. Should be in the form &quot;/<i>bucketname</i>/<i>keyname</i>&quot;/.</dd> 
<dt>conf</dt> 
<dd>Optional configuration hash. If present and defined, the configuration (ACL and headers) there will be used for the new key; otherwise it will be copied from the source key.</dd>
</dl> <h3>edit_metadata</h3>
<p>Changes the metadata associated with an existing key. Arguments:</p>
<dl> 
<dt>key</dt> 
<dd>The key to edit</dd> 
<dt>conf</dt> 
<dd>The new configuration hash to use</dd>
</dl> <h3>head_key KEY</h3>
<p>Takes the name of a key in this bucket and returns its configuration hash</p> <h3>query_string_authentication_uri KEY, EXPIRES_AT</h3>
<pre>        my $uri = $bucket-&gt;query_string_authentication_uri (
                key =&gt; 'foo',
                expires_at =&gt; time + 3_600, # valid for one hour
        );
        my $uri = $bucket-&gt;query_string_authentication_uri (
                key =&gt; 'foo',
                expires_at =&gt; time + 3_600,
                method =&gt; 'PUT',
        );
</pre>
<p>Returns uri presigned with your credentials.</p>
<p>When used with Signature V4 you have to specify also HTTP method this presigned uri will be used for (default: &quot;GET&quot;)</p>
<p>Method provides authenticated uri only for direct object operations.</p>
<p>Method follows API's &quot;CALLING CONVENTION&quot;.</p>
<p>Recognized positional arguments (mandatory).</p>
<dl> 
<dt>key</dt> 
 
<dt>expires_at</dt> 
<dd>Expiration time (epoch time).</dd>
</dl>
<p>Optional arguments</p>
<dl> 
<dt>method</dt> 
<dd>Default: &quot;GET&quot; <p>Intended HTTP method this uri will be presigned for.</p> <p>Signature V2 doesn't use it but Signature V4 does.</p> <p>See &lt;https://docs.aws.amazon.com/AmazonS3/latest/dev/PresignedUrlUploadObject.html&gt;</p> </dd>
</dl> <h3>get_key $key_name [$method]</h3>
<p>Takes a key name and an optional HTTP method (which defaults to &quot;GET&quot;. Fetches the key from AWS.</p>
<p>On failure:</p>
<p>Returns undef on missing content, throws an exception (dies) on server errors.</p>
<p>On success:</p>
<p>Returns a hashref of { content_type, etag, value, @meta } on success. Other values from the server are there too, with the key being lowercased.</p> <h3>get_key_filename $key_name $method $filename</h3>
<p>Use this to download large files from S3. Takes a key name and an optional HTTP method (which defaults to &quot;GET&quot;. Fetches the key from AWS and writes it to the filename. THe value returned will be empty.</p>
<p>On failure:</p>
<p>Returns undef on missing content, throws an exception (dies) on server errors.</p>
<p>On success:</p>
<p>Returns a hashref of { content_type, etag, value, @meta } on success</p> <h3>delete_key $key_name</h3>
<p>Removes $key from the bucket. Forever. It's gone after this.</p>
<p>Returns true on success and false on failure</p> <h3>delete_bucket</h3>
<p>Delete the current bucket object from the server. Takes no arguments.</p>
<p>Fails if the bucket has anything in it.</p>
<p>This is an alias for &quot;$s3-&gt;delete_bucket($bucket)&quot;</p> <h3>list</h3>
<p>List all keys in this bucket.</p>
<p>see &quot;list_bucket&quot; in Net::Amazon::S3 for documentation of this method.</p> <h3>list_all</h3>
<p>List all keys in this bucket without having to worry about 'marker'. This may make multiple requests to S3 under the hood.</p>
<p>see &quot;list_bucket_all&quot; in Net::Amazon::S3 for documentation of this method.</p> <h3>get_acl</h3>
<p>Takes one optional positional parameter</p>
<dl> 
<dt>key (optional)</dt> 
<dd>If no key is specified, it returns the acl for the bucket.</dd>
</dl>
<p>Returns an acl in XML format.</p> <h3>set_acl</h3>
<p>Takes a configuration hash_ref containing:</p>
<dl> 
<dt>acl_xml (cannot be used in conjunction with acl_short)</dt> 
<dd>An XML string which contains access control information which matches Amazon's published schema. There is an example of one of these XML strings in the tests for this module.</dd> 
<dt>acl_short (cannot be used in conjunction with acl_xml)</dt> 
<dd>You can use the shorthand notation instead of specifying XML for certain 'canned' types of acls. <p>(from the Amazon API documentation)</p> <p>private: Owner gets FULL_CONTROL. No one else has any access rights. This is the default.</p> <p>public-read:Owner gets FULL_CONTROL and the anonymous principal is granted READ access. If this policy is used on an object, it can be read from a browser with no authentication.</p> <p>public-read-write:Owner gets FULL_CONTROL, the anonymous principal is granted READ and WRITE access. This is a useful policy to apply to a bucket, if you intend for any anonymous user to PUT objects into the bucket.</p> <p>authenticated-read:Owner gets FULL_CONTROL, and any principal authenticated as a registered Amazon S3 user is granted READ access.</p> </dd> 
<dt>key (optional)</dt> 
<dd>If the key is not set, it will apply the acl to the bucket.</dd>
</dl>
<p>Returns a boolean.</p> <h3>get_location_constraint</h3>
<p>Retrieves the location constraint set when the bucket was created. Returns a string (eg, 'EU'), or undef if no location constraint was set.</p> <h3>err</h3>
<p>The S3 error code for the last error the object ran into</p> <h3>errstr</h3>
<p>A human readable error string for the last error the object ran into</p> <h3>add_tags</h3>
<pre>        # Add tags for a bucket
        $s3-&gt;add_tags ({
                bucket =&gt; 'bucket-name',
                tags   =&gt; { tag1 =&gt; 'value-1', tag2 =&gt; 'value-2' },
        });
        # Add tags for an object
        $s3-&gt;add_tags ({
                bucket =&gt; 'bucket-name',
                key    =&gt; 'key',
                tags   =&gt; { tag1 =&gt; 'value-1', tag2 =&gt; 'value-2' },
        });
</pre>
<p>Takes configuration parameters</p>
<dl> 
<dt>key (optional, scalar)</dt> 
<dd>If key is specified, add tag(s) to object, otherwise on bucket.</dd> 
<dt>tags (mandatory, hashref)</dt> 
<dd>Set specified tags and their respective values.</dd> 
<dt>version_id (optional)</dt> 
<dd>Is specified (in conjunction with &quot;key&quot;) add tag(s) to versioned object.</dd>
</dl>
<p>Returns &quot;true&quot; on success.</p>
<p>Returns &quot;false&quot; and sets &quot;err&quot;/&quot;errstr&quot; otherwise.</p> <h3>delete_tags</h3>
<pre>        # Add tags for a bucket
        $s3-&gt;delete_tags ({
                bucket =&gt; 'bucket-name',
        });
        # Add tags for an object
        $s3-&gt;delete_tags ({
                bucket     =&gt; 'bucket-name',
                key        =&gt; 'key',
                version_id =&gt; $version_id,
        });
</pre>
<p>Takes configuration parameters</p>
<dl> 
<dt>key (optional, scalar)</dt> 
<dd>If key is specified, add tag(s) to object, otherwise on bucket.</dd> 
<dt>version_id (optional)</dt> 
<dd>Is specified (in conjunction with &quot;key&quot;) add tag(s) to versioned object.</dd>
</dl>
<p>Returns &quot;true&quot; on success.</p>
<p>Returns &quot;false&quot; and sets &quot;err&quot;/&quot;errstr&quot; otherwise.</p> <h2>SEE ALSO</h2>
<p>Net::Amazon::S3</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
