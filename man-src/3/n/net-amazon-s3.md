---
title: "Net::Amazon::S3(3)"
name: "net-amazon-s3"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3/"
description: "Net::Amazon::S3 – Use the Amazon S3 - Simple Storage Service"
---

<p>Net::Amazon::S3 – Use the Amazon S3 - Simple Storage Service</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Amazon::S3;
  use Net::Amazon::S3::Authorization::Basic;
  use Net::Amazon::S3::Authorization::IAM;
  my $aws_access_key_id     = 'fill me in';
  my $aws_secret_access_key = 'fill me in too';
  my $s3 = Net::Amazon::S3-&gt;new (
    authorization_context =&gt; Net::Amazon::S3::Authorization::Basic-&gt;new (
      aws_access_key_id     =&gt; $aws_access_key_id,
      aws_secret_access_key =&gt; $aws_secret_access_key,
    ),
    retry =&gt; 1,
  );
  # or use an IAM role.
  my $s3 = Net::Amazon::S3-&gt;new (
    authorization_context =&gt; Net::Amazon::S3::Authorization::IAM-&gt;new (
      aws_access_key_id     =&gt; $aws_access_key_id,
      aws_secret_access_key =&gt; $aws_secret_access_key,
    ),
    retry =&gt; 1,
  );
  # a bucket is a globally-unique directory
  # list all buckets that i own
  my $response = $s3-&gt;buckets;
  foreach my $bucket ( @{ $response-&gt;{buckets} } ) {
      print "You have a bucket: " . $bucket-&gt;bucket . "\n";
  }
  # create a new bucket
  my $bucketname = 'acmes_photo_backups';
  my $bucket = $s3-&gt;add_bucket( { bucket =&gt; $bucketname } )
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  # or use an existing bucket
  $bucket = $s3-&gt;bucket($bucketname);
  # store a file in the bucket
  $bucket-&gt;add_key_filename( '1.JPG', 'DSC06256.JPG',
      { content_type =&gt; 'image/jpeg', },
  ) or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  # store a value in the bucket
  $bucket-&gt;add_key( 'reminder.txt', 'this is where my photos are backed up' )
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  # list files in the bucket
  $response = $bucket-&gt;list_all
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  foreach my $key ( @{ $response-&gt;{keys} } ) {
      my $key_name = $key-&gt;{key};
      my $key_size = $key-&gt;{size};
      print "Bucket contains key '$key_name' of size $key_size\n";
  }
  # fetch file from the bucket
  $response = $bucket-&gt;get_key_filename( '1.JPG', 'GET', 'backup.jpg' )
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  # fetch value from the bucket
  $response = $bucket-&gt;get_key('reminder.txt')
      or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  print "reminder.txt:\n";
  print "  content length: " . $response-&gt;{content_length} . "\n";
  print "    content type: " . $response-&gt;{content_type} . "\n";
  print "            etag: " . $response-&gt;{content_type} . "\n";
  print "         content: " . $response-&gt;{value} . "\n";
  # delete keys
  $bucket-&gt;delete_key('reminder.txt') or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  $bucket-&gt;delete_key('1.JPG')        or die $s3-&gt;err . ": " . $s3-&gt;errstr;
  # and finally delete the bucket
  $bucket-&gt;delete_bucket or die $s3-&gt;err . ": " . $s3-&gt;errstr;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a Perlish interface to Amazon S3. From the developer blurb: &quot;Amazon S3 is storage for the Internet. It is designed to make web-scale computing easier for developers. Amazon S3 provides a simple web services interface that can be used to store and retrieve any amount of data, at any time, from anywhere on the web. It gives any developer access to the same highly scalable, reliable, fast, inexpensive data storage infrastructure that Amazon uses to run its own global network of web sites. The service aims to maximize benefits of scale and to pass those benefits on to developers&quot;.</p>
<p>To find out more about S3, please visit: http://s3.amazonaws.com/</p>
<p>To use this module you will need to sign up to Amazon Web Services and provide an &quot;Access Key ID&quot; and &quot; Secret Access Key&quot;. If you use this module, you will incurr costs as specified by Amazon. Please check the costs. If you use this module with your Access Key ID and Secret Access Key you must be responsible for these costs.</p>
<p>I highly recommend reading all about S3, but in a nutshell data is stored in values. Values are referenced by keys, and keys are stored in buckets. Bucket names are global.</p>
<p>Note: This is the legacy interface, please check out Net::Amazon::S3::Client instead.</p>
<p>Development of this code happens here: https://github.com/happy-barney/perl-net-amazon-s3</p> <h3>Bucket names with dots, HTTPS, and Signature V4</h3>
<p>At the moment Amazon S3 doesn't play well with HTTPS and virtual bucket hosts if bucket name contains dots.</p>
<p>Due the current implementation of Signature V4 handling you should use workaround consisting of usage of region hostnames</p>

<pre>        my $bucket_region = $global_s3-&gt;bucket ($bucket)-&gt;_head_region;
        my $region_s3 = Net::Amazon:S3-&gt;new (
                ...,
                vendor =&gt; Net::Amazon::S3::Vendor::Amazon-&gt;new (
                        host =&gt; &quot;s3-$bucket_region.amazonaws.com&quot;,
                        use_virtual_host =&gt; 0,
                ),
        );
        my $bucket = $region_s3-&gt;bucket ($bucket);
</pre>
<p>And use bucket instance / region s3 connection.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Create a new S3 client object. Takes some arguments:</p>
<dl> 
<dt>authorization_context</dt> 
<dd>Class that provides authorization information. <p>See one of available implementations for more</p> </dd>
</dl> <dl> 
<dt>Net::Amazon::S3::Authorization::Basic</dt> 
 
<dt>Net::Amazon::S3::Authorization::IAM</dt> 

</dl> 
<dl> 
<dt>vendor</dt> 
<dd>Instance of Net::Amazon::S3::Vendor holding vendor specific deviations. <p>S3 became widely used object storage protocol with many vendors providing different feature sets and different compatibility level.</p> <p>One common difference is bucket's HEAD request to determine its region.</p> <p>To maintain currently known differences along with any differencies that may rise in feature it's better to hold vendor specification in dedicated classes. This also allows users to build their own fine-tuned vendor classes.</p> </dd>
</dl> <dl> 
<dt>Net::Amazon::S3::Vendor::Amazon</dt> 
 
<dt>Net::Amazon::S3::Vendor::Generic</dt> 

</dl> 
<dl> 
<dt>aws_access_key_id</dt> 
<dd>Deprecated. <p>When used it's used to create authorization context.</p> <p>Use your Access Key ID as the value of the AWSAccessKeyId parameter in requests you send to Amazon Web Services (when required). Your Access Key ID identifies you as the party responsible for the request.</p> </dd> 
<dt>aws_secret_access_key</dt> 
<dd>Deprecated. <p>When used it's used to create authorization context.</p> <p>Since your Access Key ID is not encrypted in requests to AWS, it could be discovered and used by anyone. Services that are not free require you to provide additional information, a request signature, to verify that a request containing your unique Access Key ID could only have come from you.</p> <p>DO NOT INCLUDE THIS IN SCRIPTS OR APPLICATIONS YOU DISTRIBUTE. YOU'LL BE SORRY</p> </dd> 
<dt>aws_session_token</dt> 
<dd>Deprecated. <p>When used it's used to create authorization context.</p> <p>If you are using temporary credentials provided by the AWS Security Token Service, set the token here, and it will be added to the request in order to authenticate it.</p> </dd> 
<dt>use_iam_role</dt> 
<dd>Deprecated. <p>When used it's used to create authorization context.</p> <p>If you'd like to use IAM provided temporary credentials, pass this option with a true value.</p> </dd> 
<dt>secure</dt> 
<dd>Deprecated. <p>Set this to 0 if you don't want to use SSL-encrypted connections when talking to S3. Defaults to 1.</p> <p>To use SSL-encrypted connections, LWP::Protocol::https is required.</p> <p>See #vendor and Net::Amazon::S3::Vendor.</p> </dd> 
<dt>keep_alive_cache_size</dt> 
<dd>Set this to 0 to disable Keep-Alives. Default is 10.</dd> 
<dt>timeout</dt> 
<dd>How many seconds should your script wait before bailing on a request to S3? Defaults to 30.</dd> 
<dt>retry</dt> 
<dd>If this library should retry upon errors. This option is recommended. This uses exponential backoff with retries after 1, 2, 4, 8, 16, 32 seconds, as recommended by Amazon. Defaults to off. <p>When retry is on, request will be automatically retried when one of following HTTP statuses happens</p> </dd>
</dl> <dl> 
<dt>408 - Request Timeout</dt> 
 
<dt>500 - Internal Server Error</dt> 
 
<dt>502 - Bad Gateway</dt> 
 
<dt>503 - Service Unavailable</dt> 
 
<dt>504 - Gateway Timeout</dt> 

</dl> <p>For more details see LWP::UserAgent::Determined.</p> <dl> 
<dt>host</dt> 
<dd>Deprecated. <p>The S3 host endpoint to use. Defaults to 's3.amazonaws.com'. This allows you to connect to any S3-compatible host.</p> <p>See #vendor and Net::Amazon::S3::Vendor.</p> </dd> 
<dt>use_virtual_host</dt> 
<dd>Deprecated. <p>Use the virtual host method ('bucketname.s3.amazonaws.com') instead of specifying the bucket at the first part of the path. This is particularly useful if you want to access buckets not located in the US-Standard region (such as EU, Asia Pacific or South America). See &lt;http://docs.aws.amazon.com/AmazonS3/latest/dev/VirtualHosting.html&gt; for the pros and cons.</p> <p>See #vendor and Net::Amazon::S3::Vendor.</p> </dd> 
<dt>authorization_method</dt> 
<dd>Deprecated. <p>Authorization implementation package name.</p> <p>This library provides Net::Amazon::S3::Signature::V2 and Net::Amazon::S3::Signature::V4</p> <p>Default is Signature 4 if host is &quot;s3.amazonaws.com&quot;, Signature 2 otherwise</p> <p>See #vendor and Net::Amazon::S3::Vendor.</p> </dd> 
<dt>error_handler_class</dt> 
<dd>Error handler class name (package name), see Net::Amazon::S3::Error::Handler for more. <p>Default: Net::Amazon::S3::Error::Handler::Legacy</p> </dd> 
<dt>error_handler</dt> 
<dd>Instance of error handler class.</dd>
</dl>
<p><i>Notes</i></p>
<p>When using Net::Amazon::S3 in child processes using fork (such as in combination with the excellent Parallel::ForkManager) you should create the S3 object in each child, use a fresh LWP::UserAgent in each child, or disable the LWP::ConnCache in the parent:</p>

<pre>    $s3-&gt;ua( LWP::UserAgent-&gt;new( 
        keep_alive =&gt; 0, requests_redirectable =&gt; [qw'GET HEAD DELETE PUT POST'] );
</pre> <h3>buckets</h3>
<p>Returns undef on error, else hashref of results</p> <h3>add_bucket</h3>
<pre>        # Create new bucket with default location
        my $bucket = $s3-&gt;add_bucket ('new-bucket');
        # Create new bucket in another location
        my $bucket = $s3-&gt;add_bucket ('new-bucket', location_constraint =&gt; 'eu-west-1');
        my $bucket = $s3-&gt;add_bucket ('new-bucket', { location_constraint =&gt; 'eu-west-1' });
        my $bucket = $s3-&gt;add_bucket (bucket =&gt; 'new-bucket', location_constraint =&gt; 'eu-west-1');
        my $bucket = $s3-&gt;add_bucket ({ bucket =&gt; 'new-bucket', location_constraint =&gt; 'eu-west-1' });
</pre>
<p>Method creates and returns new bucket.</p>
<p>In case of error it reports it and returns &quot;undef&quot; (refer &quot;ERROR HANDLING&quot;).</p>
<p>Recognized positional arguments (refer &quot;CALLING CONVENTION&quot;)</p>
<dl> 
<dt>bucket</dt> 
<dd>Required, recognized as positional. <p>The name of the bucket you want to add.</p> </dd>
</dl>
<p>Recognized optional arguments</p>
<dl> 
<dt>acl</dt> 
<dd> <pre>        acl =&gt; 'private'
        acl =&gt; Net::Amazon::S3::ACL::Canned-&gt;PRIVATE
        acl =&gt; Net::Amazon::S3::ACL::Set-&gt;grant_read (email =&gt; 'foo@bar.baz')
    </pre> <p><i>Available since v0.94</i></p> <p>Set ACL to the newly created bucket. Refer Net::Amazon::S3::ACL for possibilities.</p> </dd> 
<dt>acl_short (deprecated)</dt> 
<dd><i>Deprecated since v0.94</i> <p>When specified its value is used to populate &quot;acl&quot; argument (unless it exists).</p> </dd> 
<dt>location_constraint</dt> 
<dd>Optional. <p>Sets the location constraint of the new bucket. If left unspecified, the default S3 datacenter location will be used.</p> <p>This library recognizes regions according Amazon S3 documentation</p> </dd>
</dl> <dl> 
<dt>→</dt> 
<dd>&lt;https://docs.aws.amazon.com/general/latest/gr/rande.html#s3_region&gt;</dd> 
<dt>→</dt> 
<dd>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html#API_CreateBucket_RequestSyntax&gt;</dd>
</dl> 
<p>Provides operation CreateBucket &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html&gt;.</p> <h3>bucket BUCKET</h3>
<pre>        # build bucket with guessed region
        $s3-&gt;bucket ('foo');
        $s3-&gt;bucket (bucket =&gt; 'foo');
        $s3-&gt;bucket (name   =&gt; 'foo');
        # build with explicit region
        $s3-&gt;bucket ('foo', region =&gt; 'bar');
</pre>
<p>Returns an (unverified) bucket object from an account. Does no network access.</p>
<p>However, when guessing region, &quot;HeadRegion&quot; operation may be called before first network access.</p>
<p>Region is mandatory when using Signature V4 authorization, which is default for AWS. AWS limits number of HTTP requests, see &lt;https://aws.amazon.com/premiumsupport/knowledge-center/s3-request-limit-avoid-throttling/&gt;</p> <h3>delete_bucket</h3>
<pre>        $s3-&gt;delete_bucket ($bucket);
        $s3-&gt;delete_bucket (bucket =&gt; $bucket);
</pre>
<p>Deletes bucket from account.</p>
<p>Returns &quot;true&quot; if the bucket is successfully deleted.</p>
<p>Returns &quot;false&quot; and reports an error otherwise (refer &quot;ERROR HANDLING&quot;)</p>
<p>Positional arguments (refer &quot;CALLING CONVENTION&quot;)</p>
<dl> 
<dt>bucket</dt> 
<dd>Required. <p>The name of the bucket or Net::Amazon::S3::Bucket instance you want to delete.</p> </dd>
</dl>
<p>Provides operation &quot;DeleteBucket&quot; &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html&gt;</p> <h3>list_bucket</h3>
<p>List all keys in this bucket.</p>
<p>Takes a hashref of arguments:</p>
<p>MANDATORY</p>
<dl> 
<dt>bucket</dt> 
<dd>The name of the bucket you want to list keys on</dd>
</dl>
<p>OPTIONAL</p>
<dl> 
<dt>prefix</dt> 
<dd>Restricts the response to only contain results that begin with the specified prefix. If you omit this optional argument, the value of prefix for your query will be the empty string. In other words, the results will be not be restricted by prefix.</dd> 
<dt>delimiter</dt> 
<dd>If this optional, Unicode string parameter is included with your request, then keys that contain the same string between the prefix and the first occurrence of the delimiter will be rolled up into a single result element in the CommonPrefixes collection. These rolled-up keys are not returned elsewhere in the response. For example, with prefix=&quot;USA/&quot; and delimiter=&quot;/&quot;, the matching keys &quot;USA/Oregon/Salem&quot; and &quot;USA/Oregon/Portland&quot; would be summarized in the response as a single &quot;USA/Oregon&quot; element in the CommonPrefixes collection. If an otherwise matching key does not contain the delimiter after the prefix, it appears in the Contents collection. <p>Each element in the CommonPrefixes collection counts as one against the MaxKeys limit. The rolled-up keys represented by each CommonPrefixes element do not. If the Delimiter parameter is not present in your request, keys in the result set will not be rolled-up and neither the CommonPrefixes collection nor the NextMarker element will be present in the response.</p> </dd> 
<dt>max-keys</dt> 
<dd>This optional argument limits the number of results returned in response to your query. Amazon S3 will return no more than this number of results, but possibly less. Even if max-keys is not specified, Amazon S3 will limit the number of results in the response. Check the IsTruncated flag to see if your results are incomplete. If so, use the Marker parameter to request the next page of results. For the purpose of counting max-keys, a 'result' is either a key in the 'Contents' collection, or a delimited prefix in the 'CommonPrefixes' collection. So for delimiter requests, max-keys limits the total number of list results, not just the number of keys.</dd> 
<dt>marker</dt> 
<dd>This optional parameter enables pagination of large result sets. &quot;marker&quot; specifies where in the result set to resume listing. It restricts the response to only contain results that occur alphabetically after the value of marker. To retrieve the next page of results, use the last key from the current page of results as the marker in your next request. <p>See also &quot;next_marker&quot;, below.</p> <p>If &quot;marker&quot; is omitted,the first page of results is returned.</p> </dd>
</dl>
<p>Returns undef on error and a hashref of data on success:</p>
<p>The hashref looks like this:</p>

<pre>  {
        bucket          =&gt; $bucket_name,
        prefix          =&gt; $bucket_prefix,
        common_prefixes =&gt; [$prefix1,$prefix2,...]
        marker          =&gt; $bucket_marker,
        next_marker     =&gt; $bucket_next_available_marker,
        max_keys        =&gt; $bucket_max_keys,
        is_truncated    =&gt; $bucket_is_truncated_boolean
        keys            =&gt; [$key1,$key2,...]
   }
</pre>
<p>Explanation of bits of that:</p>
<dl> 
<dt>common_prefixes</dt> 
<dd>If list_bucket was requested with a delimiter, common_prefixes will contain a list of prefixes matching that delimiter. Drill down into these prefixes by making another request with the prefix parameter.</dd> 
<dt>is_truncated</dt> 
<dd>B flag that indicates whether or not all results of your query were returned in this response. If your results were truncated, you can make a follow-up paginated request using the Marker parameter to retrieve the rest of the results.</dd> 
<dt>next_marker</dt> 
<dd>A convenience element, useful when paginating with delimiters. The value of &quot;next_marker&quot;, if present, is the largest (alphabetically) of all key names and all CommonPrefixes prefixes in the response. If the &quot;is_truncated&quot; flag is set, request the next page of results by setting &quot;marker&quot; to the value of &quot;next_marker&quot;. This element is only present in the response if the &quot;delimiter&quot; parameter was sent with the request.</dd>
</dl>
<p>Each key is a hashref that looks like this:</p>

<pre>     {
        key           =&gt; $key,
        last_modified =&gt; $last_mod_date,
        etag          =&gt; $etag, # An MD5 sum of the stored content.
        size          =&gt; $size, # Bytes
        storage_class =&gt; $storage_class # Doc?
        owner_id      =&gt; $owner_id,
        owner_displayname =&gt; $owner_name
    }
</pre> <h3>list_bucket_all</h3>
<p>List all keys in this bucket without having to worry about 'marker'. This is a convenience method, but may make multiple requests to S3 under the hood.</p>
<p>Takes the same arguments as list_bucket.</p> <h3>_perform_operation</h3>
<pre>    my $response = $s3-&gt;_perform_operation ('Operation' =&gt; (
        # ... operation request parameters
    ));
</pre>
<p>Internal operation implementation method, takes request construction parameters, performs necessary HTTP requests(s) and returns Response instance.</p>
<p>Method takes same named parameters as realted Request class.</p>
<p>Method provides available contextual parameters by default (eg s3, bucket)</p>
<p>Method invokes contextual error handler.</p> <h2>CALLING CONVENTION</h2>
<p><i>Available since v0.97</i> - calling convention extentend</p>
<p>In order to make method calls somehow consistent, backward compatible, and extendable, API's methods support multiple ways how to provide their arguments</p>
<dl> 
<dt>plain named arguments (preferred)</dt> 
<dd> <pre>        method (named =&gt; 'argument', another =&gt; 'argument');
    </pre> </dd> 
<dt>trailing configuration hash</dt> 
<dd> <pre>        method ({ named =&gt; 'argument', another =&gt; 'argument' });
        method (positional, { named =&gt; 'argument', another =&gt; 'argument' } );
    </pre> <p>Last argument of every method can be configuration hash, treated as additional named arguments. Can be combined with named arguments.</p> </dd> 
<dt>positional arguments with optional named arguments</dt> 
<dd> <pre>        method (positional, named =&gt; 'argument', another =&gt; 'argument');
        method (positional, { named =&gt; 'argument', another =&gt; 'argument' } );
    </pre> <p>For methods supporting mandatory positional arguments additional named arguments and/or configuration hash is supported.</p> <p>Named arguments or configuration hash can specify value of positional arguments as well removing it from list of required positional arguments for given call (see example)</p>  <pre>        $s3-&gt;bucket-&gt;add_key ('key', 'value', acl =&gt; $acl);
        $s3-&gt;bucket-&gt;add_key ('value', key =&gt; 'key', acl =&gt; $acl);
        $s3-&gt;bucket-&gt;add_key (key =&gt; 'key', value =&gt; 'value', acl =&gt; $acl);
    </pre> </dd>
</dl> <h2>ERROR HANDLING</h2>
<p>Net::Amazon::S3 supports pluggable error handling via Net::Amazon::S3::Error::Handler.</p>
<p>When response ends up with an error, every method reports it, and in case it receives control back (no exception), it returns &quot;undef&quot;.</p>
<p>Default error handling for Net::Amazon::S3 is Net::Amazon::S3::Error::Handler::Legacy which (mostly) sets &quot;err&quot; and &quot;errstr&quot;.</p> <h2>LICENSE</h2>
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
<p>Testing S3 is a tricky thing. Amazon wants to charge you a bit of money each time you use their service. And yes, testing counts as using. Because of this, the application's test suite skips anything approaching a real test unless you set these three environment variables:</p>
<dl> 
<dt>AMAZON_S3_EXPENSIVE_TESTS</dt> 
<dd>Doesn't matter what you set it to. Just has to be set</dd> 
<dt>AWS_ACCESS_KEY_ID</dt> 
<dd>Your AWS access key</dd> 
<dt>AWS_ACCESS_KEY_SECRET</dt> 
<dd>Your AWS sekkr1t passkey. Be forewarned that setting this environment variable on a shared system might leak that information to another user. Be careful.</dd>
</dl> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt; and unknown Amazon Digital Services programmers.</p>
<p>Brad Fitzpatrick &lt;brad@danga.com&gt; - return values, Bucket object</p>
<p>Pedro Figueiredo &lt;me@pedrofigueiredo.org&gt; - since 0.54</p>
<p>Branislav Zahradník &lt;barney@cpan.org&gt; - since v0.81</p> <h2>SEE ALSO</h2>
<p>Net::Amazon::S3::Bucket</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
