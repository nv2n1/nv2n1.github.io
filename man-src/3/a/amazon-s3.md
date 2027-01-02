---
title: "Amazon::S3(3)"
name: "amazon-s3"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-s3/"
description: "Amazon::S3 – A portable client library for working with and managing Amazon S3 buckets and keys."
---

<p>Amazon::S3 – A portable client library for working with and managing Amazon S3 buckets and keys.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Amazon::S3;
  
  my $aws_access_key_id     = "Fill me in!";
  my $aws_secret_access_key = "Fill me in too!";
  
  my $s3 = Amazon::S3-&gt;new(
      {   aws_access_key_id     =&gt; $aws_access_key_id,
          aws_secret_access_key =&gt; $aws_secret_access_key,
          retry                 =&gt; 1
      }
  );
  
  my $response = $s3-&gt;buckets;
  
  # create a bucket
  my $bucket_name = $aws_access_key_id . '-net-amazon-s3-test';
  my $bucket = $s3-&gt;add_bucket( { bucket =&gt; $bucket_name } )
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  
  # store a key with a content-type and some optional metadata
  my $keyname = 'testing.txt';
  my $value   = 'T';
  $bucket-&gt;add_key(
      $keyname, $value,
      {   content_type        =&gt; 'text/plain',
          'x-amz-meta-colour' =&gt; 'orange',
      }
  );
  # copy an object
  $bucket-&gt;copy_object(
    source =&gt; $source,
    key    =&gt; $new_keyname
  );
  # list keys in the bucket
  $response = $bucket-&gt;list
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  print $response-&gt;{bucket}."\n";
  for my $key (@{ $response-&gt;{keys} }) {
        print "\t".$key-&gt;{key}."\n";  
  }
  # delete key from bucket
  $bucket-&gt;delete_key($keyname);
  # delete multiple keys from bucket
  $bucket-&gt;delete_keys([$key1, $key2, $key3]);
  
  # delete bucket
  $bucket-&gt;delete_bucket;</code></pre><h2>DESCRIPTION</h2>
<p>This documentation refers to version 2.0.2.</p>
<p>&quot;Amazon::S3&quot; provides a portable client interface to Amazon Simple Storage System (S3).</p>
<p>This module is rather dated, however with some help from a few contributors it has had some recent updates. Recent changes include implementations of:</p>
<dl> 
<dt>ListObjectsV2</dt> 
 
<dt>CopyObject</dt> 
 
<dt>DeleteObjects</dt> 
 
<dt>ListObjectVersions</dt> 

</dl>
<p>Additionally, this module now implements Signature Version 4 signing, unit tests have been updated and more documentation has been added or corrected. Credentials are encrypted if you have encryption modules installed.</p>
<p><i>NEW!</i></p>
<p>The &quot;Amazon::S3&quot; modules have been heavily refactored over the last few releases to increase maintainability and to add new features. New features include:</p>
<dl> 
<dt>Amazon::S3::BucketV2</dt> 
<dd>This new module implements a mechanism to invoke <i>almost</i> all of the S3 APIs using a standard calling method. <p>The module will format your Perl objects as XML payloads and enable you to provide all of the parameters required to make an API call. Headers and URI parameters can also be passed to the methods. Amazon::S3::BucketV2 is a subclass of Amazon::S3::Bucket, meaning you can still invoke all of the same methods found there.</p> <p>See Amazon::S3::BucketV2 for more details.</p> </dd> 
<dt>Limited Support for Directory Buckets</dt> 
<dd>This version include limited support for directory buckets. <p>You can create and list directory buckets.</p> <p><i>Directory buckets use the S3 Express One Zone storage class, which</i> <i>is recommended if your application is performance sensitive and</i> <i>benefits from single-digit millisecond PUT and GET latencies.</i> - &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html&gt;</p> </dd>
</dl> <dl> 
<dt>list_directory_buckets</dt> 
<dd>List the directory buckets. Note this only returns a list of you directory buckets, not their contents. In order to list the contents of a directory bucket you must first create a session that establishes temporary credentials used to acces the Zonal endpoints. You then use those credentials for signing requests using the ListObjectV2 API. <p>This process is currently <b>not supported</b> by this class.</p> <p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateSession.html&gt;</p> <p>&lt;Lhttps://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html&gt;</p> </dd> 
<dt>add_bucket</dt> 
<dd>You can add a regin and availability zone to this call in order to create a directory bucket.  <pre> $bucket-&gt;add_bucket({ bucket =&gt; $bucket_name, availability_zone =&gt; 'use1-az5' });
    </pre> <p>Note that your bucket name must conform to the naming conventions for directory buckets. - &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/directory-buckets-overview.html#directory-buckets-name&gt;</p> </dd>
</dl> 
<dl> 
<dt>Addition of version parameter for &quot;delete_key&quot;</dt> 
<dd>You can now delete a version of a key by including its verion ID.  <pre> $bucket-&gt;delete_key($key, $version_id);
    </pre> </dd> 
<dt>Methods that accept a hash reference can now accept a &quot;headers&quot; object that may contain any additional headers you might want to send with a request. Some of the methods that now allow you to pass a header object include:</dt> 

</dl> <dl> 
<dt>add_bucket</dt> 
 
<dt>add_key</dt> 
 
<dt>get_key</dt> 
<dd>Can now be called with a hashref which may include both a &quot;headers&quot; and &quot;uri_params&quot; object.</dd> 
<dt>delete_bucket</dt> 
 
<dt>list_bucket</dt> 
 
<dt>list_object_versions</dt> 
 
<dt>upload_multipart_object</dt> 

</dl>  <h3>Comparison to Other Perl S3 Modules</h3>
<p>Other implementations for accessing Amazon's S3 service include &quot;Net::Amazon::S3&quot; and the &quot;Paws&quot; project. &quot;Amazon::S3&quot; ostensibly was intended to be a drop-in replacement for &quot;Net:Amazon::S3&quot; that &quot;traded some performance in return for portability&quot;. That statement is no longer accurate as &quot;Amazon::S3&quot; may have changed the interface in ways that might break your applications if you are relying on compatibility with &quot;Net::Amazon::S3&quot;.</p>
<p>However, &quot;Net::Amazon::S3&quot; and &quot;Paws::S3&quot; today, are dependent on &quot;Moose&quot; which may in fact level the playing field in terms of performance penalties that may have been introduced by recent updates to &quot;Amazon::S3&quot;. Changes to &quot;Amazon::S3&quot; include the use of more Perl modules in lieu of raw Perl code to increase maintainability and stability as well as some refactoring. &quot;Amazon::S3&quot; also strives now to adhere to best practices as much as possible.</p>
<p>&quot;Paws::S3&quot; may be a much more robust implementation of a Perl S3 interface, however this module may still appeal to those that favor simplicity of the interface and a lower number of dependencies. The new Amazon::S3::BucketV2 module now provides access to nearly all of the main S3 API metods.</p>

<pre> Below is the original description of the module.
</pre>

<p>Amazon S3 is storage for the Internet. It is designed to make web-scale computing easier for developers. Amazon S3 provides a simple web services interface that can be used to store and retrieve any amount of data, at any time, from anywhere on the web. It gives any developer access to the same highly scalable, reliable, fast, inexpensive data storage infrastructure that Amazon uses to run its own global network of web sites. The service aims to maximize benefits of scale and to pass those benefits on to developers.</p><p>To sign up for an Amazon Web Services account, required to use this library and the S3 service, please visit the Amazon Web Services web site at http://www.amazonaws.com/.</p>
<p>You will be billed accordingly by Amazon when you use this module and must be responsible for these costs.</p>
<p>To learn more about Amazon's S3 service, please visit: http://s3.amazonaws.com/.</p>
<p>The need for this module arose from some work that needed to work with S3 and would be distributed, installed and used on many various environments where compiled dependencies may not be an option. Net::Amazon::S3 used XML::LibXML tying it to that specific and often difficult to install option. In order to remove this potential barrier to entry, this module is forked and then modified to use XML::SAX via XML::Simple.</p> <h2>LIMITATIONS AND DIFFERENCES WITH EARLIER VERSIONS</h2>
<p>As noted, this module is no longer a <i>drop-in</i> replacement for &quot;Net::Amazon::S3&quot; and has limitations and differences that may impact the use of this module in your applications. Additionally, one of the original intents of this fork of &quot;Net::Amazon::S3&quot; was to reduce the number of dependencies and make it <i>easy to install</i>. Recent changes to this module have introduced new dependencies in order to improve the maintainability and provide additional features. Installing CPAN modules is never easy, especially when the dependencies of the dependencies are impossible to control and include may include XS modules.</p>
<dl> 
<dt>MINIMUM PERL</dt> 
<dd>Technically, this module should run on versions 5.10 and above, however some of the dependencies may require higher versions of &quot;perl&quot; or some lower versions of the dependencies due to conflicts with other versions of dependencies...it's a crapshoot when dealing with older &quot;perl&quot; versions and CPAN modules. <p>You may however, be able to build this module by installing older versions of those dependencies and take your chances that those older versions provide enough working features to support &quot;Amazon::S3&quot;. It is likely they do...and this module has recently been tested on version 5.10.0 &quot;perl&quot; using some older CPAN modules to resolve dependency issues.</p> <p>To build this module on an earlier version of &quot;perl&quot; you may need to downgrade some modules. In particular I have found this recipe to work for building and testing on 5.10.0.</p> <p>In this order install:</p>  <pre> HTML::HeadParser 2.14
 LWP 6.13
 Amazon::S3
    </pre> <p>...other versions <i>may</i> work...YMMV. If you do decide to run on an earlier version of &quot;perl&quot;, you are encouraged to run the test suite. See the &quot;TESTING&quot; section for more details.</p> </dd> 
<dt>API Signing</dt> 
<dd>Making calls to AWS APIs requires that the calls be signed. Amazon has added a new signing method (Signature Version 4) to increase security around their APIs. This module no longer utilizes Signature Version V2. <p><b>New regions after January 30, 2014 will only support Signature Version 4.</b></p> <p>See &quot;Signature Version V4&quot; below for important details.</p> </dd>
</dl> <dl> 
<dt>Signature Version 4</dt> 
<dd>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-query-string-auth.html&gt; <p><i>IMPORTANT NOTE:</i></p> <p>Unlike Signature Version 2, Version 4 requires a regional parameter. This implies that you need to supply the bucket's region when signing requests for any API call that involves a specific bucket. Starting with version 0.55 of this module, &quot;Amazon::S3::Bucket&quot; provides a new method (region()) and accepts in the constructor a &quot;region&quot; parameter. If a region is not supplied, the region for the bucket will be set to the region set in the &quot;account&quot; object (&quot;Amazon::S3&quot;) that you passed to the bucket's new constructor. Alternatively, you can request that the bucket's new constructor determine the bucket's region for you by calling the get_location_constraint() method.</p> <p>When signing API calls, the region for the specific bucket will be used. For calls that are not regional (buckets(), e.g.) the default region ('us-east-1') will be used.</p> </dd> 
<dt>Signature Version 2</dt> 
<dd>&lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/RESTAuthentication.html&gt;</dd>
</dl> 
<dl> 
<dt>Multipart Upload Support</dt> 
<dd>There are some recently added unit tests for multipart uploads that seem to indicate this feature is working as expected. Please report any deviation from expected results if you are using those methods. <p>For more information regarding multipart uploads visit the link below.</p> <p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateMultipartUpload.html&gt;</p> </dd>
</dl> <h2>METHODS AND SUBROUTINES</h2>
<p>Unless otherwise noted methods will return an &quot;undef&quot; if an error occurs. You can get more information about the error by calling err() and errstr().</p> <h3>new</h3>
<p>Create a new S3 client object. Takes some arguments:</p>
<dl> 
<dt>credentials (optional)</dt> 
<dd>Reference to a class (like &quot;Amazon::Credentials&quot;) that can provide credentials via the methods:  <pre> get_aws_access_key_id()
 get_aws_secret_access_key()
 get_token()
    </pre> <p>If you do not provide a credential class you must provide the keys when you instantiate the object. See below.</p> <p><i>You are strongly encourage to use a class that provides getters. If</i> <i>you choose to provide your credentials to this class then they will be</i> <i>stored in this object. If you dump the class you will likely expose</i> <i>those credentials.</i></p> </dd> 
<dt>aws_access_key_id</dt> 
<dd>Use your Access Key ID as the value of the AWSAccessKeyId parameter in requests you send to Amazon Web Services (when required). Your Access Key ID identifies you as the party responsible for the request.</dd> 
<dt>aws_secret_access_key</dt> 
<dd>Since your Access Key ID is not encrypted in requests to AWS, it could be discovered and used by anyone. Services that are not free require you to provide additional information, a request signature, to verify that a request containing your unique Access Key ID could only have come from you. <p><b>DO NOT INCLUDE THIS IN SCRIPTS OR APPLICATIONS YOU</b> <b>DISTRIBUTE. YOU'LL BE SORRY.</b></p> <p><i>Consider using a credential class as described above to provide</i> <i>credentials, otherwise this class will store your credentials for</i> <i>signing the requests. If you dump this object to logs your credentials</i> <i>could be discovered.</i></p> </dd> 
<dt>token</dt> 
<dd>An optional temporary token that will be inserted in the request along with your access and secret key. A token is used in conjunction with temporary credentials when your EC2 instance has assumed a role and you've scraped the temporary credentials from <i>http://169.254.169.254/latest/meta-data/iam/security-credentials</i></dd> 
<dt>secure</dt> 
<dd>Set this to a true value if you want to use SSL-encrypted connections when connecting to S3. Starting in version 0.49, the default is true. <p>default: true</p> </dd> 
<dt>timeout</dt> 
<dd>Defines the time, in seconds, your script should wait or a response before bailing. <p>default: 30s</p> </dd> 
<dt>retry</dt> 
<dd>Enables or disables the library to retry upon errors. This uses exponential backoff with retries after 1, 2, 4, 8, 16, 32 seconds, as recommended by Amazon. <p>default: off</p> </dd> 
<dt>host</dt> 
<dd>Defines the S3 host endpoint to use. <p>default: s3.amazonaws.com</p> <p>Note that requests are made to domain buckets when possible. You can prevent that behavior if either the bucket name does not conform to DNS bucket naming conventions or you preface the bucket name with '/' or explicitly turn off domain buckets by setting &quot;dns_bucket_names&quot; to false.</p> <p>If you set a region then the host name will be modified accordingly if it is an Amazon endpoint.</p> </dd> 
<dt>region</dt> 
<dd>The AWS region you where your bucket is located. <p>default: us-east-1</p> </dd> 
<dt>buffer_size</dt> 
<dd>The default buffer size when reading or writing files. <p>default: 4096</p> </dd>
</dl> <h3>signer</h3>
<p>Sets or retrieves the signer object. API calls must be signed using your AWS credentials. By default, starting with version 0.54 the module will use Net::Amazon::Signature::V4 as the signer and instantiate a signer object in the constructor. Note however, that signers need your credentials and they <i>will</i> get stored by that class, making them susceptible to inadvertant exfiltration. You have a few options here:</p>
<dl> 
<dt>1. Use your own signer.</dt> 
<dd>You may have noticed that you can also provide your own credentials object forcing this module to use your object for retrieving credentials. Likewise, you can use your own signer so that this module's signer never sees or stores those credentials.</dd> 
<dt>2. Pass the credentials object and set &quot;cache_signer&quot; to a false value.</dt> 
<dd>If you pass a credentials object and set &quot;cache_signer&quot; to a false value, the module will use the credentials object to retrieve credentials and create a new signer each time an API call is made that requires signing. This prevents your credentials from being stored inside of the signer class. <p><i>Note that using your own credentials object that stores your</i> <i>credentials in plaintext is also going to expose your credentials when</i> <i>someone dumps the class.</i></p> </dd> 
<dt>3. Pass credentials, set &quot;cache_signer&quot; to a false value.</dt> 
<dd>Unfortunately, while this will prevent Net::Amazon::Signature::V4 from hanging on to your credentials, you credentials will be stored in the &quot;Amazon::S3&quot; object. <p>Starting with version 0.55 of this module, if you have installed Crypt::CBC and Crypt::Blowfish, your credentials will be encrypted using a random key created when the class is instantiated. While this is more secure than leaving them in plaintext, if the key is discovered (the key however is not stored in the object's hash) and the object is dumped, your <i>encrypted</i> credentials can be exposed.</p> </dd> 
<dt>4. Use very granular credentials for bucket access only.</dt> 
<dd>Use credentials that only allow access to a bucket or portions of a bucket required for your application. This will at least limit the <i>blast radius</i> of any potential security breach.</dd> 
<dt>5. Do nothing...send the credentials, use the default signer.</dt> 
<dd>In this case, both the &quot;Amazon::S3&quot; class and the Net::Amazon::Signature::V4 have your credentials. Caveat Emptor. <p>See also Amazon::Credentials for more information about safely storing your credentials and preventing exfiltration.</p> </dd>
</dl> <h3>region</h3>
<p>Sets the region for the API calls. This will also be the default when instantiating the bucket object unless you pass the region parameter in the &quot;bucket&quot; method or use the &quot;verify_region&quot; flag that will <i>always</i> verify the region of the bucket using the &quot;get_location_constraint&quot; method.</p>
<p>default: us-east-1</p> <h3>buckets</h3>
<pre> buckets([verify-region])
</pre>
<dl> 
<dt>verify-region (optional)</dt> 
<dd>&quot;verify-region&quot; is a boolean value that indicates if the bucket's region should be verified when the bucket object is instantiated. <p>If set to true, this method will call the &quot;bucket&quot; method with &quot;verify_region&quot; set to true causing the constructor to call the &quot;get_location_constraint&quot; for each bucket to set the bucket's region. This will cause a significant decrease in the peformance of the buckets() method. Setting the region for each bucket is necessary since API operations on buckets require the region of the bucket when signing API requests. If all of your buckets are in the same region and you have passed a region parameter to your S3 object, then that region will be used when calling the constructor of your bucket objects.</p> <p>default: false</p> </dd>
</dl>
<p>Returns a reference to a hash containing the metadata for all of the buckets owned by the accout or (see below) or &quot;undef&quot; on error.</p>
<dl> 
<dt>owner_id</dt> 
<dd>The owner ID of the bucket's owner.</dd> 
<dt>owner_display_name</dt> 
<dd>The name of the owner account.</dd> 
<dt>buckets</dt> 
<dd>An array of Amazon::S3::Bucket objects for the account. Returns &quot;undef&quot; if there are not buckets or an error occurs.</dd>
</dl> <h3>add_bucket</h3>
<pre> add_bucket(bucket-configuration)
</pre>
<p>&quot;bucket-configuration&quot; is a reference to a hash with bucket configuration parameters.</p>
<p><i>Note that since April of 2023, new buckets are created that block</i> <i>public access by default. If you attempt to set an ACL with public</i> <i>permissions the create operation will fail. To create a public bucket</i> <i>you must first create the bucket with private permissions, remove the</i> <i>public block and subsequently apply public permissions.</i></p>
<p>See &quot;delete_public_access_block&quot;.</p>
<dl> 
<dt>bucket</dt> 
<dd>The name of the bucket. See Bucket name rules &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html&gt; for more details on bucket naming rules.</dd> 
<dt>acl_short (optional)</dt> 
<dd>See the set_acl subroutine for documentation on the acl_short options. Note that starting in April of 2023 new buckets are configured to automatically block public access. Trying to create a bucket with public permissions will fail. In order to create a public bucket you must first create a private bucket, then call the DeletePublicAccessBlock API. You can then set public permissions for your bucket using ACLs or a bucket policy.</dd> 
<dt>location_constraint</dt> 
 
<dt>region</dt> 
<dd>The region the bucket is to be created in.</dd> 
<dt>headers</dt> 
<dd>Additional headers to send with request.</dd>
</dl>
<p>Returns a Amazon::S3::Bucket object on success or &quot;undef&quot; on failure.</p> <h3>bucket</h3>
<pre> bucket(bucket, [region])
 bucket({ bucket =&gt; bucket-name, verify_region =&gt; boolean, region =&gt; region });
</pre>
<p>Takes a scalar argument or refernce to a hash of arguments.</p>
<p>You can pass the region or set &quot;verify_region&quot; indicating that you want the bucket constructor to detemine the bucket region.</p>
<p>If you do not pass the region or set the &quot;verify_region&quot; value, the region will be set to the default region set in your &quot;Amazon::S3&quot; object.</p>
<p>See Amazon::S3::Bucket for a complete description of the &quot;bucket&quot; method.</p> <h3>delete_bucket</h3>
<p>Takes either a Amazon::S3::Bucket object or a reference to a hash containing:</p>
<dl> 
<dt>bucket</dt> 
<dd>The name of the bucket to remove</dd> 
<dt>region</dt> 
<dd>Region the bucket is located in. If not provided, the method will determine the bucket's region by calling &quot;get_bucket_location&quot;.</dd>
</dl>
<p>Returns a boolean indicating the success or failure of the API call. Check &quot;err&quot; or &quot;errstr&quot; for error messages.</p>
<p>Note from the Amazon's documentation &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketRestrictions.html&gt;</p>

<p>If a bucket is empty, you can delete it. After a bucket is deleted, the name becomes available for reuse. However, after you delete the bucket, you might not be able to reuse the name for various reasons.</p><p>For example, when you delete the bucket and the name becomes available for reuse, another AWS account might create a bucket with that name. In addition, <b>some time might pass before you can reuse the name</b> <b>of a deleted bucket</b>. If you want to use the same bucket name, we recommend that you don't delete the bucket.</p> <h3>delete_public_access_block</h3>
<pre> delete_public_access_block(bucket-obj)
</pre>
<p>Removes the public access block flag for the bucket.</p> <h3>dns_bucket_names</h3>
<p>Set or get a boolean that indicates whether to use DNS bucket names.</p>
<p>default: true</p> <h3>err</h3>
<p>Returns the last error. Usually this is the error code returned from an API call or a short message that the describes the error. Use &quot;errstr&quot; for a more descriptive explanation of the error condition.</p> <h3>errstr</h3>
<p>Detailed error description.</p> <h3>list_bucket, list_bucket_v2</h3>
<p>List keys in a bucket. Note that this method will only return &quot;max-keys&quot;. If you want all of the keys you should use &quot;list_bucket_all&quot; or &quot;list_bucket_all_v2&quot;.</p>
<p><i>See the note in the </i><i>&quot;delimiter&quot;</i><i> and </i><i>&quot;max-keys&quot;</i><i> descriptions below</i> <i>regarding how keys are counted against the </i><i>&quot;max-keys&quot;</i><i> value.</i></p>
<p>Takes a reference to a hash of arguments:</p>
<dl> 
<dt>bucket (required)</dt> 
<dd>The name of the bucket you want to list keys on.</dd> 
<dt>prefix</dt> 
<dd>Restricts the response to only contain results that begin with the specified prefix. If you omit this optional argument, the value of prefix for your query will be the empty string. In other words, the results will be not be restricted by prefix.</dd> 
<dt>delimiter</dt> 
<dd>If this optional, Unicode string parameter is included with your request, then keys that contain the same string between the prefix and the first occurrence of the delimiter will be rolled up into a single result element in the CommonPrefixes collection. These rolled-up keys are not returned elsewhere in the response. For example, with prefix=&quot;USA/&quot; and delimiter=&quot;/&quot;, the matching keys &quot;USA/Oregon/Salem&quot; and &quot;USA/Oregon/Portland&quot; would be summarized in the response as a single &quot;USA/Oregon&quot; element in the CommonPrefixes collection. If an otherwise matching key does not contain the delimiter after the prefix, it appears in the Contents collection. <p>Each element in the CommonPrefixes collection counts as one against the &quot;MaxKeys&quot; limit. The rolled-up keys represented by each CommonPrefixes element do not.</p> <p>In other words, key below the delimiter are not considered in the count.</p> <p>Remember that S3 keys do not represent a file system hierarchy although it might look like that depending on how you choose to store objects. Using the &quot;prefix&quot; and &quot;delimiter&quot; parameters essentially allows you to restrict the return set to parts of your key &quot;hierarchy&quot;. So in the example above If all I wanted was the very top level of the hierarchy I would set my &quot;delimiter to&quot; '/' and omit the &quot;prefix&quot; parameter.</p> <p>If the &quot;Delimiter&quot; parameter is not present in your request, keys in the result set will not be rolled-up and neither the CommonPrefixes collection nor the NextMarker element will be present in the response.</p> <p>NOTE: CommonPrefixes isn't currently supported by Amazon::S3.</p> <p>Example:</p> <p>Suppose I have the keys:</p>  <pre> bar/baz
 bar/buz
 bar/buz/biz
 bar/buz/zip
    </pre> <p>And I'm only interest in object directly below 'bar'</p>  <pre> prefix=bar/
 delimiter=/
    </pre> <p>Would yield:</p>  <pre> bar/baz
 bar/buz
    </pre> <p>Omitting the delimiter would yield:</p>  <pre> bar/baz
 bar/buz
 bar/buz/biz
 bar/buz/zip
    </pre> </dd> 
<dt>max-keys</dt> 
<dd>This optional argument limits the number of results returned in response to your query. Amazon S3 will return no more than this number of results, but possibly less. Even if max-keys is not specified, Amazon S3 will limit the number of results in the response. Check the IsTruncated flag to see if your results are incomplete. If so, use the &quot;Marker&quot; parameter to request the next page of results. For the purpose of counting &quot;max-key&quot;s, a 'result' is either a key in the 'Contents' collection, or a delimited prefix in the 'CommonPrefixes' collection. So for delimiter requests, max-keys limits the total number of list results, not just the number of keys.</dd> 
<dt>marker</dt> 
<dd>This optional parameter enables pagination of large result sets. &quot;marker&quot; specifies where in the result set to resume listing. It restricts the response to only contain results that occur alphabetically after the value of marker. To retrieve the next page of results, use the last key from the current page of results as the marker in your next request. <p>See also &quot;next_marker&quot;, below.</p> <p>If &quot;marker&quot; is omitted,the first page of results is returned.</p> </dd>
</dl>
<p>Returns &quot;undef&quot; on error and a reference to a hash of data on success:</p>
<p>The return value looks like this:</p>

<pre>  {
   bucket       =&gt; $bucket_name,
   prefix       =&gt; $bucket_prefix, 
   marker       =&gt; $bucket_marker, 
   next_marker  =&gt; $bucket_next_available_marker,
   max_keys     =&gt; $bucket_max_keys,
   is_truncated =&gt; $bucket_is_truncated_boolean
   keys          =&gt; [$key1,$key2,...]
  }
</pre>
<dl> 
<dt>is_truncated</dt> 
<dd>Boolean flag that indicates whether or not all results of your query were returned in this response. If your results were truncated, you can make a follow-up paginated request using the Marker parameter to retrieve the rest of the results.</dd> 
<dt>next_marker</dt> 
<dd>A convenience element, useful when paginating with delimiters. The value of &quot;next_marker&quot;, if present, is the largest (alphabetically) of all key names and all CommonPrefixes prefixes in the response. If the &quot;is_truncated&quot; flag is set, request the next page of results by setting &quot;marker&quot; to the value of &quot;next_marker&quot;. This element is only present in the response if the &quot;delimiter&quot; parameter was sent with the request.</dd>
</dl>
<p>Each key is a reference to a hash that looks like this:</p>

<pre>  {
    key           =&gt; $key,
    last_modified =&gt; $last_mod_date,
    etag          =&gt; $etag, # An MD5 sum of the stored content.
    size          =&gt; $size, # Bytes
    storage_class =&gt; $storage_class # Doc?
    owner_id      =&gt; $owner_id,
    owner_displayname =&gt; $owner_name
  }
</pre> <h3>get_bucket_location</h3>
<pre> get_bucket_location(bucket-name)
 get_bucket_locaiton(bucket-obj)
</pre>
<p>This is a convenience routines for the get_location_constraint() of the bucket object. This method will return the default region of 'us-east-1' when get_location_constraint() returns a null value.</p>

<pre> my $region = $s3-&gt;get_bucket_location('my-bucket');
</pre>
<p>Starting with version 0.55, &quot;Amazon::S3::Bucket&quot; will call this get_location_constraint() to determine the region for the bucket. You can get the region for the bucket by using the region() method of the bucket object.</p>

<pre>  my $bucket = $s3-&gt;bucket('my-bucket');
  my $bucket_region = $bucket-&gt;region;
</pre> <h3>get_logger</h3>
<p>Returns the logger object. If you did not set a logger when you created the object then an instance of &quot;Amazon::S3::Logger&quot; is returned. You can log to STDERR using this logger. For example:</p>

<pre> $s3-&gt;get_logger-&gt;debug('this is a debug message');
 $s3-&gt;get_logger-&gt;trace(sub { return Dumper([$response]) });
</pre> <h3>list_bucket_all, list_bucket_all_v2</h3>
<p>List all keys in this bucket without having to worry about 'marker'. This is a convenience method, but may make multiple requests to S3 under the hood.</p>
<p>Takes the same arguments as &quot;list_bucket&quot;.</p>
<p><i>You are encouraged to use the newer </i><i>&quot;list_bucket_all_v2&quot;</i><i> method.</i></p> <h3>list_object_versions</h3>
<pre> list_object_versions( args )
</pre>
<p>Returns metadata about all versions of the objects in a bucket. You can also use request parameters as selection criteria to return metadata about a subset of all the object versions.</p>
<p>This method will only return the raw result set and does not perform pagination or unravel common prefixes as do other methods like &quot;list_bucket&quot;. This may change in the future.</p>
<p>See &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectVersions.html&gt; for more information about the request parameters and the result body.</p>
<p>&quot;args&quot; is hash reference containing the following parameters:</p>
<dl> 
<dt>bucket</dt> 
<dd>Name of the bucket. This method is not vailable for directory buckets.</dd> 
<dt>headers</dt> 
<dd>Optional headers. See &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectVersions.html&gt; for more details regarding optional headers.</dd> 
<dt>delimiter</dt> 
<dd>A delimiter is a character that you specify to group keys. All keys that contain the same string between the prefix and the first occurrence of the delimiter are grouped under a single result element in CommonPrefixes. These groups are counted as one result against the max-keys limitation. These keys are not returned elsewhere in the response.</dd> 
<dt>encoding-type</dt> 
<dd>Requests Amazon S3 to encode the object keys in the response and specifies the encoding method to use.</dd> 
<dt>key-marker</dt> 
<dd>Specifies the key to start with when listing objects in a bucket.</dd> 
<dt>max-keys</dt> 
<dd>Sets the maximum number of keys returned in the response. By default, the action returns up to 1,000 key names. The response might contain fewer keys but will never contain more. If additional keys satisfy the search criteria, but were not returned because max-keys was exceeded, the response contains &lt;isTruncated&gt;true&lt;/isTruncated&gt;. To return the additional keys, see key-marker and version-id-marker. <p>default: 1000</p> </dd> 
<dt>prefix</dt> 
<dd>Use this parameter to select only those keys that begin with the specified prefix. You can use prefixes to separate a bucket into different groupings of keys. (You can think of using prefix to make groups in the same way that you'd use a folder in a file system.) You can use prefix with delimiter to roll up numerous objects into a single result under CommonPrefixes.</dd> 
<dt>version-id-marker</dt> 
<dd>Specifies the object version you want to start listing from.</dd>
</dl> <h3>err</h3>
<p>The S3 error code for the last error encountered.</p> <h3>errstr</h3>
<p>A human readable error string for the last error encountered.</p> <h3>error</h3>
<p>The decoded XML string as a hash object of the last error.</p> <h3>last_response</h3>
<p>Returns the last HTTP::Response object.</p> <h3>last_request</h3>
<p>Returns the last HTTP::Request object.</p> <h3>level</h3>
<p>Set the logging level.</p>
<p>default: error</p> <h3>turn_on_special_retry</h3>
<p>Called to add extra retry codes if retry has been set</p> <h3>turn_off_special_retry</h3>
<p>Called to turn off special retry codes when we are deliberately triggering them</p> <h2>ABOUT</h2>
<p>This module contains code modified from Amazon that contains the following notice:</p>

<pre>  #  This software code is made available &quot;AS IS&quot; without warranties of any
  #  kind.  You may copy, display, modify and redistribute the software
  #  code either by itself or as incorporated into your code; provided that
  #  you do not remove any proprietary notices.  Your use of this software
  #  code is at your own risk and you waive any claim against Amazon
  #  Digital Services, Inc. or its affiliates with respect to your use of
  #  this software code. (c) 2006 Amazon Digital Services, Inc. or its
  #  affiliates.
</pre> <h2>TESTING</h2>
<p>Testing S3 is a tricky thing. Amazon wants to charge you a bit of money each time you use their service. And yes, testing counts as using. Because of this, the application's test suite skips anything approaching a real test unless you set certain environment variables.</p>
<p>For more on testing this module see README-TESTING.md &lt;https://github.com/rlauer6/perl-amazon-s3/blob/master/README-TESTING.md&gt;</p>
<dl> 
<dt>AMAZON_S3_EXPENSIVE_TESTS</dt> 
<dd>Doesn't matter what you set it to. Just has to be set</dd> 
<dt>AMAZON_S3_HOST</dt> 
<dd>Sets the host to use for the API service. <p>default: s3.amazonaws.com</p> <p>Note that if this value is set, DNS bucket name usage will be disabled for testing. Most likely, if you set this variable, you are using a mocking service and your bucket names are probably not resolvable. You can override this behavior by setting &quot;AWS_S3_DNS_BUCKET_NAMES&quot; to any value.</p> </dd> 
<dt>AWS_S3_DNS_BUCKET_NAMES</dt> 
<dd>Set this to any value to override the default behavior of disabling DNS bucket names during testing.</dd> 
<dt>AWS_ACCESS_KEY_ID</dt> 
<dd>Your AWS access key</dd> 
<dt>AWS_SECRET_ACCESS_KEY</dt> 
<dd>Your AWS sekkr1t passkey. Be forewarned that setting this environment variable on a shared system might leak that information to another user. Be careful.</dd> 
<dt>AMAZON_S3_SKIP_ACL_TESTS</dt> 
<dd>Doesn't matter what you set it to. Just has to be set if you want to skip ACLs tests.</dd> 
<dt>AMAZON_S3_SKIP_PERMISSIONS</dt> 
<dd>Skip tests that check for enforcement of ACLs...as of this version, LocalStack for example does not support enforcement of ACLs.</dd> 
<dt>AMAZON_S3_SKIP_REGION_CONSTRAINT_TEST</dt> 
<dd>Doesn't matter what you set it to. Just has to be set if you want to skip region constraint test.</dd> 
<dt>AMAZON_S3_MINIO</dt> 
<dd>Doesn't matter what you set it to. Just has to be set if you want to skip tests that would fail on minio.</dd> 
<dt>AMAZON_S3_LOCALSTACK</dt> 
<dd>Doesn't matter what you set it to. Just has to be set if you want to skip tests that would fail on LocalStack.</dd> 
<dt>AMAZON_S3_REGIONS</dt> 
<dd>A comma delimited list of regions to use for testing. The default will only test creating a bucket in the local region.</dd>
</dl>
<p><i>Consider using an S3 mocking service like </i><i>&quot;minio&quot;</i><i> or </i><i>&quot;LocalStack&quot;</i><i></i> <i>if you want to create real tests for your applications or this module.</i></p>
<p>Here's bash script for testing using LocalStack</p>

<pre> #!/bin/bash
 # -*- mode: sh; -*-
 
 BUCKET=net-amazon-s3-test-test 
 ENDPOINT_URL=s3.localhost.localstack.cloud:4566
 
 AMAZON_S3_EXPENSIVE_TESTS=1 \
 AMAZON_S3_HOST=$ENDPOINT_URL \
 AMAZON_S3_LOCALSTACK=1 \
 AWS_ACCESS_KEY_ID=test \
 AWS_ACCESS_SECRET_KEY=test  \
 AMAZON_S3_DOMAIN_BUCKET_NAMES=1 make test 2&gt;&amp;1 | tee test.log
</pre>
<p>To run the tests...clone the project and build the software.</p>

<pre> cd src/main/perl
 ./test.localstack
</pre> <h2>ADDITIONAL INFORMATION</h2> <h3>LOGGING AND DEBUGGING</h3>
<p>Additional debugging information can be output to STDERR by setting the &quot;level&quot; option when you instantiate the &quot;Amazon::S3&quot; object. Levels are represented as a string. The valid levels are:</p>

<pre> fatal
 error
 warn
 info
 debug
 trace
</pre>
<p>You can set an optionally pass in a logger that implements a subset of the &quot;Log::Log4perl&quot; interface. Your logger should support at least these method calls. If you do not supply a logger the default logger (&quot;Amazon::S3::Logger&quot;) will be used.</p>

<pre> get_logger()
 fatal()
 error()
 warn()
 info()
 debug()
 trace()
 level()
</pre>
<p>At the &quot;trace&quot; level, every HTTP request and response will be output to STDERR. At the &quot;debug&quot; level information regarding the higher level methods will be output to STDERR. There currently is no additional information logged at lower levels.</p> <h3>S3 LINKS OF INTEREST</h3>
<dl> 
<dt>Bucket restrictions and limitations &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketRestrictions.html&gt;</dt> 
 
<dt>Bucket naming rules &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/bucketnamingrules.html&gt;</dt> 
 
<dt>Amazon S3 REST API &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/Welcome.html&gt;</dt> 
 
<dt>Authenticating Requests (AWS Signature Version 4) &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/sig-v4-authenticating-requests.html&gt;</dt> 
 
<dt>Authenticating Requests (AWS Signature Version 2) &lt;https://docs.aws.amazon.com/AmazonS3/latest/userguide/RESTAuthentication.html&gt;</dt> 
 
<dt>LocalStack &lt;https://localstack.io&gt;</dt> 

</dl> <h2>SUPPORT</h2>
<p>Bugs should be reported via the CPAN bug tracker at</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Amazon-S3&gt;</p>
<p>For other issues, contact the author.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/rlauer6/perl-amazon-s3&gt;</p> <h2>AUTHOR</h2>
<p>Original author: Timothy Appnel &lt;tima@cpan.org&gt;</p>
<p>Current maintainer: Rob Lauer &lt;bigfoot@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Amazon::S3::Bucket, Net::Amazon::S3</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This module was initially based on Net::Amazon::S3 0.41, by Leon Brocard. Net::Amazon::S3 was based on example code from Amazon with this notice:</p>
<p><i>This software code is made available &quot;AS IS&quot; without warranties of any</i> <i>kind. You may copy, display, modify and redistribute the software</i> <i>code either by itself or as incorporated into your code; provided that</i> <i>you do not remove any proprietary notices. Your use of this software</i> <i>code is at your own risk and you waive any claim against Amazon</i> <i>Digital Services, Inc. or its affiliates with respect to your use of</i> <i>this software code. (c) 2006 Amazon Digital Services, Inc. or its</i> <i>affiliates.</i></p>
<p>The software is released under the Artistic License. The terms of the Artistic License are described at http://www.perl.com/language/misc/Artistic.html. Except where otherwise noted, &quot;Amazon::S3&quot; is Copyright 2008, Timothy Appnel, tima@cpan.org. All rights reserved.</p>
