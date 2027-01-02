---
title: "Amazon::S3::Bucket(3)"
name: "amazon-s3-bucket"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-s3-bucket/"
description: "Amazon::S3::Bucket – A container class for a S3 bucket and its contents."
---

<p>Amazon::S3::Bucket – A container class for a S3 bucket and its contents.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Amazon::S3;
  
  # creates bucket object (no "bucket exists" check)
  my $bucket = $s3-&gt;bucket("foo"); 
  
  # create resource with meta data (attributes)
  my $keyname = 'testing.txt';
  my $value   = 'T';
  $bucket-&gt;add_key(
      $keyname, $value,
      {   content_type        =&gt; 'text/plain',
          'x-amz-meta-colour' =&gt; 'orange',
      }
  );
  
  # list keys in the bucket
  $response = $bucket-&gt;list
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  print $response-&gt;{bucket}."\n";
  for my $key (@{ $response-&gt;{keys} }) {
        print "\t".$key-&gt;{key}."\n";  
  }
  # check if resource exists.
  print "$keyname exists\n" if $bucket-&gt;head_key($keyname);
  # delete key from bucket
  $bucket-&gt;delete_key($keyname);</code></pre><h2>DESCRIPTION</h2>
<p>Class for interacting with AWS S3 buckets.</p> <h2>METHODS AND SUBROUTINES</h2> <h3>new</h3>
<p>Instaniates a new bucket object.</p>
<p>Pass a hash or hash reference containing various options:</p>
<dl> 
<dt>bucket (required)</dt> 
<dd>The name (identifier) of the bucket.</dd> 
<dt>account (required)</dt> 
<dd>The S3::Amazon object (representing the S3 account) this bucket is associated with.</dd> 
<dt>buffer_size</dt> 
<dd>The buffer size used for reading and writing objects to S3. <p>default: 4K</p> </dd> 
<dt>region</dt> 
<dd>If no region is set and &quot;verify_region&quot; is set to true, the region of the bucket will be determined by calling the &quot;get_location_constraint&quot; method. Note that this will decrease performance of the constructor. If you know the region or are operating in only 1 region, set the region in the &quot;account&quot; object (&quot;Amazon::S3&quot;).</dd> 
<dt>logger</dt> 
<dd>Sets the logger. The logger should be a blessed reference capable of providing at least a &quot;debug&quot; and &quot;trace&quot; method for recording log messages. If no logger object is passed the &quot;account&quot; object's logger object will be used.</dd> 
<dt>verify_region</dt> 
<dd>Indicates that the bucket's region should be determined by calling the &quot;get_location_constraint&quot; method. <p>default: false</p> </dd>
</dl>
<p><i>NOTE:</i> This method does not check if a bucket actually exists unless you set &quot;verify_region&quot; to true. If the bucket does not exist, the constructor will set the region to the default region specified by the Amazon::S3 object (&quot;account&quot;) that you passed.</p>
<p>Typically a developer will not call this method directly, but work through the interface in S3::Amazon that will handle their creation.</p> <h3>add_key</h3>
<pre> add_key( key, value, configuration)
</pre>
<p>Write a new or existing object to S3.</p>
<dl> 
<dt>key</dt> 
<dd>A string identifier for the object being written to the bucket.</dd> 
<dt>value</dt> 
<dd>A SCALAR string representing the contents of the object.</dd> 
<dt>configuration</dt> 
<dd>A HASHREF of configuration data for this key. The configuration is generally the HTTP headers you want to pass to the S3 service. The client library will add all necessary headers. Adding them to the configuration hash will override what the library would send and add headers that are not typically required for S3 interactions.</dd> 
<dt>acl_short (optional)</dt> 
<dd>In addition to additional and overridden HTTP headers, this HASHREF can have a &quot;acl_short&quot; key to set the permissions (access) of the resource without a separate call via &quot;add_acl&quot; or in the form of an XML document. See the documentation in &quot;add_acl&quot; for the values and usage.</dd>
</dl>
<p>Returns a boolean indicating the sucess or failure of the call. Check &quot;err&quot; and &quot;errstr&quot; for error messages if this operation fails. To examine the raw output of the response from the API call, use the last_response() method.</p>

<pre>  my $retval = $bucket-&gt;add_key('foo', $content, {});
  if ( !$retval ) {
    print STDERR Dumper([$bucket-&gt;err, $bucket-&gt;errstr, $bucket-&gt;last_response]);
  }
</pre> <h3>add_key_filename</h3>
<p>The method works like &quot;add_key&quot; except the value is assumed to be a filename on the local file system. The file will be streamed rather then loaded into memory in one big chunk.</p> <h3>copy_object %parameters</h3>
<p>Copies an object from one bucket to another bucket. <i>Note that the</i> <i>bucket represented by the bucket object is the destination.</i> Returns a hash reference to the response object (&quot;CopyObjectResult&quot;).</p>
<p>Headers returned from the request can be obtained using the last_response() method.</p>

<pre> my $headers = { $bucket-&gt;last_response-&gt;headers-&gt;flatten };
</pre>
<p>Throws an exception if the response code is not 2xx. You can get an extended error message using the errstr() method.</p>

<pre> my $result = eval { return $s3-&gt;copy_object( key =&gt; 'foo.jpg',
     source =&gt; 'boo.jpg' ); };
 
 if ($@) {
   die $s3-&gt;errstr;
 }
</pre>
<p>Examples:</p>

<pre> $bucket-&gt;copy_object( key =&gt; 'foo.jpg', source =&gt; 'boo.jpg' );
 $bucket-&gt;copy_object(
   key    =&gt; 'foo.jpg',
   source =&gt; 'boo.jpg',
   bucket =&gt; 'my-source-bucket'
 );
 
 $bucket-&gt;copy_object(
   key     =&gt; 'foo.jpg',
   headers =&gt; { 'x-amz-copy-source' =&gt; 'my-source-bucket/boo.jpg'
   );
</pre>
<p>See CopyObject for more details.</p>
<p>%parameters is a list of key/value pairs described below:</p>
<dl> 
<dt>key (required)</dt> 
<dd>Name of the destination key in the bucket represented by the bucket object.</dd> 
<dt>headers (optional)</dt> 
<dd>Hash or array reference of headers to send in the request.</dd> 
<dt>bucket (optional)</dt> 
<dd>Name of the source bucket. Default is the same bucket as the destination.</dd> 
<dt>source (optional)</dt> 
<dd>Name of the source key in the source bucket. If not provided, you must provide the source in the `x-amz-copy-source` header.</dd>
</dl> <h3>head_key $key_name</h3>
<p>Returns a configuration HASH of the given key. If a key does not exist in the bucket &quot;undef&quot; will be returned.</p>
<p>HASH will contain the following members:</p>
<dl> 
<dt>content_length</dt> 
 
<dt>content_type</dt> 
 
<dt>etag</dt> 
 
<dt>value</dt> 

</dl> <h3>delete_key</h3>
<pre> delete_key(key, [version])
</pre>
<p>Permanently removes $key_name from the bucket. Returns a boolean value indicating the operation's success.</p> <h3>delete_keys @keys</h3> <h3>delete_keys $keys</h3>
<p>Permanently removes keys from the bucket. Returns the response body from the API call. Returns &quot;undef&quot; on non '2xx' return codes.</p>
<p>See &lt;Deleting Amazon S3 objects | https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjects.html&gt;</p>
<p>The argument to &quot;delete_keys&quot; can be:</p>
<ul> <li>list of key names</li> <li>an array of hashes where each hash reference contains the keys &quot;Key&quot; and optionally &quot;VersionId&quot;.</li> <li>an array of scalars where each scalar is a key name</li> <li>a hash of options where the hash contains</li> <li>a callback that returns the key and optionally the version id</li>
</ul> <dl> 
<dt>quiet</dt> 
<dd>Boolean indicating quiet mode</dd> 
<dt>keys</dt> 
<dd>An array of keys containing scalars or hashes as describe above.</dd>
</dl> 
<p>Examples:</p>

<pre> # delete a list of keys
 $bucket-&gt;delete_keys(qw( foo bar baz));
 # delete an array of keys
 $bucket-&gt;delete_keys([qw(foo bar baz)]);
 # delete an array of keys in quiet mode 
 $bucket-&gt;delete({ quiet =&gt; 1, keys =&gt; [ qw(foo bar baz) ]);
 # delete an array of versioned objects
 $bucket-&gt;delete_keys([ { Key =&gt; 'foo', VersionId =&gt; '1'} ]);
 # callback
 my @key_list = qw(foo =&gt; 1, bar =&gt; 3, biz =&gt; 1);
 $bucket-&gt;delete_keys(
   sub {
     return ( shift @key_list, shift @key_list );
   }
 );
</pre>
<p><i>When using a callback, the keys are deleted in bulk. The</i> <i></i><i>&quot;DeleteObjects&quot;</i><i> API is only called once.</i></p> <h3>delete_bucket</h3>
<p>Permanently removes the bucket from the server. A bucket cannot be removed if it contains any keys (contents).</p>
<p>This is an alias for &quot;$s3-&gt;delete_bucket($bucket)&quot;.</p> <h3>get_key key, [method, headers, uri_params]</h3> <h3>get_key hashref</h3>
<p>Takes a key and optional arguments and returns the hash of metatdata which includes the contents of the S3 object.</p>
<p>Example:</p>

<pre> $bucket-&gt;get_key(
   key        =&gt; 'foo',
   uri_params =&gt; { versionId =&gt; $version },
   headers    =&gt; { Range     =&gt; 'bytes=0-9' }
 );
</pre>
<dl> 
<dt>key</dt> 
<dd>Key name</dd> 
<dt>method</dt> 
<dd>HTTP method (GET or HEAD) <p>default: GET</p> </dd> 
<dt>headers</dt> 
<dd>A hashref of additional headers to send with the request</dd> 
<dt>uri-params</dt> 
<dd>A hashref containing key/value pairs representing the URI parameters you want to include in the request. Possible parameters are shown below. <p>See &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html#API_GetObject_RequestSyntax&gt;</p> </dd>
</dl> <dl> 
<dt>partNumber</dt> 
 
<dt>response-cache-control</dt> 
 
<dt>response-content-disposition</dt> 
 
<dt>response-content-encoding</dt> 
 
<dt>response-content-language</dt> 
 
<dt>response-content-type</dt> 
 
<dt>response-expires</dt> 
 
<dt>versionId</dt> 

</dl> 
<p>The method returns &quot;undef&quot; if the key does not exist in the bucket and throws an exception (dies) on server errors.</p>
<p>On success, the method returns a HASHREF containing:</p>
<dl> 
<dt>content_type</dt> 
 
<dt>etag</dt> 
 
<dt>value</dt> 
 
<dt>@meta</dt> 
 
<dt>content_range</dt> 
 
<dt>last_modified</dt> 

</dl>
<p><i>Note that the </i><i>&quot;etag&quot;</i><i> for ranged gets is the MD5 value for the entire file.</i></p> <h3>get_key_filename $key_name, [$method, $filename, $headers, $uri_params]</h3> <h3>get_key_filename $args</h3>
<p>Pass a list of arguments or a hash of key value/pairs.</p>
<p>This method works like &quot;get_key&quot;, but takes an added filename that the S3 resource will be written to.</p>
<p>If &quot;filename&quot; is undefined or an empty string, the a file with the key name will be created.</p>
<dl> 
<dt>key (required)</dt> 
 
<dt>method</dt> 
<dd>default: GET</dd> 
<dt>filename</dt> 
<dd>default: name of the key</dd> 
<dt>headers</dt> 
<dd>A hashref of additional headers to send with the request</dd> 
<dt>uri-params</dt> 
<dd>A hashref containing key/value pairs representing the URI parameters you want to include in the request. See &quot;get_key&quot; for possible parameters. <p>See &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html#API_GetObject_RequestSyntax&gt;</p> </dd>
</dl> <h3>list</h3>
<p>List all keys in this bucket.</p>
<p>See &quot;list_bucket&quot; in Amazon::S3 for documentation of this method.</p> <h3>list_v2</h3>
<p>See &quot;list_bucket_v2&quot; in Amazon::S3 for documentation of this method.</p> <h3>list_all</h3>
<p>List all keys in this bucket without having to worry about 'marker'. This may make multiple requests to S3 under the hood.</p>
<p>See &quot;list_bucket_all&quot; in Amazon::S3 for documentation of this method.</p> <h3>list_all_v2</h3>
<p>Same as &quot;list_all&quot; but uses the version 2 API for listing keys.</p>
<p>See &quot;list_bucket_all_v2&quot; in Amazon::S3 for documentation of this method.</p> <h3>get_acl</h3>
<p>Retrieves the Access Control List (ACL) for the bucket or resource as an XML document.</p>
<dl> 
<dt>key</dt> 
<dd>The key of the stored resource to fetch. This parameter is optional. By default the method returns the ACL for the bucket itself.</dd>
</dl> <h3>set_acl</h3>
<pre> set_acl(acl)
</pre>
<p>Sets the Access Control List (ACL) for the bucket or resource. Requires a HASHREF argument with one of the following keys:</p>
<dl> 
<dt>acl_xml</dt> 
<dd>An XML string which contains access control information which matches Amazon's published schema.</dd> 
<dt>acl_short</dt> 
<dd>Alternative shorthand notation for common types of ACLs that can be used in place of a ACL XML document. <p>According to the Amazon S3 API documentation the following recognized acl_short types are defined as follows:</p> </dd>
</dl> <dl> 
<dt>private</dt> 
<dd>Owner gets FULL_CONTROL. No one else has any access rights. This is the default.</dd> 
<dt>public-read</dt> 
<dd>Owner gets FULL_CONTROL and the anonymous principal is granted READ access. If this policy is used on an object, it can be read from a browser with no authentication.</dd> 
<dt>public-read-write</dt> 
<dd>Owner gets FULL_CONTROL, the anonymous principal is granted READ and WRITE access. This is a useful policy to apply to a bucket, if you intend for any anonymous user to PUT objects into the bucket.</dd> 
<dt>authenticated-read</dt> 
<dd>Owner gets FULL_CONTROL, and any principal authenticated as a registered Amazon S3 user is granted READ access.</dd>
</dl> 
<dl> 
<dt>key</dt> 
<dd>The key name to apply the permissions. If the key is not provided the bucket ACL will be set.</dd>
</dl>
<p>Returns a boolean indicating the operations success.</p> <h3>get_location_constraint</h3>
<p>Returns the location constraint (region the bucket resides in) for a bucket. Returns undef if there is no location constraint.</p>
<p>Valid values that may be returned:</p>

<pre> af-south-1
 ap-east-1
 ap-northeast-1
 ap-northeast-2
 ap-northeast-3
 ap-south-1
 ap-southeast-1
 ap-southeast-2
 ca-central-1
 cn-north-1
 cn-northwest-1
 EU
 eu-central-1
 eu-north-1
 eu-south-1
 eu-west-1
 eu-west-2
 eu-west-3
 me-south-1
 sa-east-1
 us-east-2
 us-gov-east-1
 us-gov-west-1
 us-west-1
 us-west-2
</pre>
<p>For more information on location constraints, refer to the documentation for GetBucketLocation &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLocation.html&gt;.</p> <h3>err</h3>
<p>The S3 error code for the last error the account encountered.</p> <h3>errstr</h3>
<p>A human readable error string for the last error the account encountered.</p> <h3>error</h3>
<p>The decoded XML string as a hash object of the last error.</p> <h3>last_response</h3>
<p>Returns the last &quot;HTTP::Response&quot; to an API call.</p> <h2>MULTIPART UPLOAD SUPPORT</h2>
<p>From Amazon's website:</p>
<p><i>Multipart upload allows you to upload a single object as a set of</i> <i>parts. Each part is a contiguous portion of the object's data. You can</i> <i>upload these object parts independently and in any order. If</i> <i>transmission of any part fails, you can retransmit that part without</i> <i>affecting other parts. After all parts of your object are uploaded,</i> <i>Amazon S3 assembles these parts and creates the object. In general,</i> <i>when your object size reaches 100 MB, you should consider using</i> <i>multipart uploads instead of uploading the object in a single</i> <i>operation.</i></p>
<p>See &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/mpuoverview.html&gt; for more information about multipart uploads.</p>
<ul> <li>Maximum object size 5TB</li> <li>Maximum number of parts 10,000</li> <li>Part numbers 1 to 10,000 (inclusive)</li> <li>Part size 5MB to 5GB. There is no limit on the last part of your multipart upload.</li> <li>Maximum nubmer of parts returned for a list parts request - 1000</li> <li>Maximum number of multipart uploads returned in a list multipart uploads request - 1000</li>
</ul>
<p>A multipart upload begins by calling initiate_multipart_upload(). This will return an identifier that is used in subsequent calls.</p>

<pre> my $bucket = $s3-&gt;bucket('my-bucket');
 my $id = $bucket-&gt;initiate_multipart_upload('some-big-object');
 my $part_list = {};
 my $part = 1;
 my $etag = $bucket-&gt;upload_part_of_multipart_upload('my-bucket', $id, $part, $data, length $data);
 $part_list{$part++} = $etag;
 $bucket-&gt;complete_multipart_upload('my-bucket', $id, $part_list);
</pre>

<pre> upload_multipart_object( ... )
</pre>
<p>Convenience routine &quot;upload_multipart_object&quot; that encapsulates the multipart upload process. Accepts a hash or hash reference of arguments. If successful, a reference to a hash that contains the part numbers and etags of the uploaded parts.</p>
<p>You can pass a data object, callback routine or a file handle.</p>
<dl> 
<dt>key</dt> 
<dd>Name of the key to create.</dd> 
<dt>data</dt> 
<dd>Scalar object that contains the data to write to S3.</dd> 
<dt>callback</dt> 
<dd>Optionally provided a callback routine that will be called until you pass a buffer with a length of 0. Your callback will receive no arguments but should return a tuple consisting of a <b>reference</b> to a scalar object that contains the data to write and a scalar that represents the length of data. Once you return a zero length buffer the multipart process will be completed.</dd> 
<dt>fh</dt> 
<dd>File handle of an open file. The file must be greater than the minimum chunk size for multipart uploads otherwise the method will throw an exception.</dd> 
<dt>abort_on_error</dt> 
<dd>Indicates whether the multipart upload should be aborted if an error is encountered. Amazon will charge you for the storage of parts that have been uploaded unless you abort the upload. <p>default: true</p> </dd>
</dl> <h3>abort_multipart_upload</h3>
<pre> abort_multipart_upload(key, multpart-upload-id)
</pre>
<p>Abort a multipart upload</p> <h3>complete_multipart_upload</h3>
<pre> complete_multipart_upload(key, multpart-upload-id, parts)
</pre>
<p>Signal completion of a multipart upload. &quot;parts&quot; is a reference to a hash of part numbers and etags.</p> <h3>initiate_multipart_upload</h3>
<pre> initiate_multipart_upload(key, headers)
</pre>
<p>Initiate a multipart upload. Returns an id used in subsequent call to upload_part_of_multipart_upload().</p> <h3>list_multipart_upload_parts</h3>
<p>List all the uploaded parts of a multipart upload</p> <h3>list_multipart_uploads</h3>
<p>List multipart uploads in progress</p> <h3>upload_part_of_multipart_upload</h3>
<pre>  upload_part_of_multipart_upload(key, id, part, data, length)
</pre>
<p>Upload a portion of a multipart upload</p>
<dl> 
<dt>key</dt> 
<dd>Name of the key in the bucket to create.</dd> 
<dt>id</dt> 
<dd>The multipart-upload id return in the &quot;initiate_multipart_upload&quot; call.</dd> 
<dt>part</dt> 
<dd>The next part number (part numbers start at 1).</dd> 
<dt>data</dt> 
<dd>Scalar or reference to a scalar that contains the data to upload.</dd> 
<dt>length (optional)</dt> 
<dd>Length of the data.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Amazon::S3</p> <h2>AUTHOR</h2>
<p>Please see the Amazon::S3 manpage for author, copyright, and license information.</p> <h2>CONTRIBUTORS</h2>
<p>Rob Lauer Jojess Fournier Tim Mullin Todd Rinaldo luiserd97</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 1871:</dt> 
<dd>Unknown directive: =heads</dd>
</dl>
