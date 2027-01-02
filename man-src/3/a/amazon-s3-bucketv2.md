---
title: "Amazon::S3::BucketV2(3)"
name: "amazon-s3-bucketv2"
section: "3"
letter: "a"
url: "/docs/linux/man/3-amazon-s3-bucketv2/"
description: "Amazon::S3::BucketV2 – lightweight interface to various S3 methods"
---

<p>Amazon::S3::BucketV2 – lightweight interface to various S3 methods</p> <h2>SYNOPSIS</h2>
<pre><code>  use Amazon::S3;
  use Amazon::S3::BucketV2;
  my $s3 = Amazon::S3-&gt;new(
      {   aws_access_key_id     =&gt; $aws_access_key_id,
          aws_secret_access_key =&gt; $aws_secret_access_key,
      }
  );
  my $s3 = Amazon::S3-&gt;new();
  my $bucket = Amazon::S3::BucketV2-&gt;new(account =&gt; $s3, bucket =&gt; 'foo');
  $bucket-&gt;DeleteObject($key);
  $bucket-&gt;DeleteObjects(undef,
    { Delete =&gt; { Object =&gt; [ { Key =&gt; $key, Version =&gt; $version } ] } } );</code></pre><h2>DESCRIPTION</h2>
<p>A lightweight, generic interface to the AWS S3 API. &quot;Amazon::S3::BucketV2&quot; is a subclass of Amazon::S3::Bucket. In addition to the methods described below you can still use the convenience methods offered in the parent class.</p>
<p><i>Note that this is an experimental implementation and may change in</i> <i>the future.</i></p>
<p>The methods listed below should be called with a list (or hash reference) of key/value pairs. Depending on your needs and the API being invoked some of these keys may not be required.</p>
<dl> 
<dt>key</dt> 
<dd>The key in the S3 bucket.</dd> 
<dt>body</dt> 
<dd>The request body. This should be a hash ref which will be converted to an XML payload to be sent for the request. <p>You need to review the required payload for the API being invoked and provide the appropriate Perl object to be converted to XML.</p> <p>To see how your Perl object will be serialized call the &quot;create_xml&quot; method.</p> <p>For example the DeleteObjects API takes a payload that looks like this:</p>  <pre> &lt;Delete xmlns=&quot;http://s3.amazonaws.com/doc/2006-03-01/&quot;&gt;
    &lt;Object&gt;
       &lt;Key&gt;string&lt;/Key&gt;
       &lt;VersionId&gt;string&lt;/VersionId&gt;
    &lt;/Object&gt;
    ...
    &lt;Quiet&gt;boolean&lt;/Quiet&gt;
 &lt;/Delete&gt;
    </pre> <p>The corresponding Perl object would be created like this:</p>  <pre> my $content = {
   Delete =&gt; {
     Object =&gt; [
       { Key       =&gt; '/foo',
         VersionId =&gt; 'OYcLXagmS.WaD..oyH4KRguB95_YhLs7'
       }
     ]
   }
 };
    </pre> <p>...and to verify how that Perl object would be serialized as XML:</p>  <pre> use Amazon::S3::Util qw(create_xml_request);
 my $content = {
   Delete =&gt; {
     Object =&gt; [
       { Key       =&gt; '/foo',
         VersionId =&gt; 'OYcLXagmS.WaD..oyH4KRguB95_YhLs7'
       }
     ]
   }
 };
 print create_xml_request($content);
    </pre> </dd> 
<dt>uri_params</dt> 
<dd>A hash ref of additional query string parameters.</dd> 
<dt>headers</dt> 
<dd>A hash ref of additional headers to send with the request. The API methods will automatically add the rquired headers for most calls. Review the API specifications to see how to send additional headers you might require.</dd>
</dl>
<p>Example:</p>

<pre> $bucket-&gt;DeleteObject(key =&gt; $key);
 $bucket-&gt;DeleteObject(key =&gt; $key, uri_param =&gt; { versionId =&gt; $version });
 my $content
   = { Delete =&gt; { Object =&gt; [ { Key =&gt; $key, Version =&gt; $version } ] } };
 $bucket-&gt;DeleteObject(body =&gt; $content);
</pre> <h2>METHODS AND SUBROUTINES</h2>
<p>The methods below can be called in snake or CamelCase. Consult the official AWS S3 API guide for documentation on each method.</p>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/Welcome.html&gt;</p> <h3>delete_bucket</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html&gt;</p> <h3>delete_bucket_analytics_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketAnalyticsConfiguration.html&gt;</p> <h3>delete_bucket_cors</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketCors.html&gt;</p> <h3>delete_bucket_encryption</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketEncryption.html&gt;</p> <h3>delete_bucket_intelligent_tiering</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketIntelligentTiering.html&gt;</p> <h3>delete_bucket_inventory_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketInventoryConfiguration.html&gt;</p> <h3>delete_bucket_lifecycle</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketLifecycle.html&gt;</p> <h3>delete_bucket_metrics_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketMetricsConfiguration.html&gt;</p> <h3>delete_bucket_ownership_controls</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketOwnershipControls.html&gt;</p> <h3>delete_bucket_policy</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketPolicy.html&gt;</p> <h3>delete_bucket_replication</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketReplication.html&gt;</p> <h3>delete_bucket_tagging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketTagging.html&gt;</p> <h3>delete_bucket_website</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketWebsite.html&gt;</p> <h3>delete_object</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html&gt;</p> <h3>delete_objects</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjects.html&gt;</p> <h3>delete_object_tagging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObjectTagging.html&gt;</p> <h3>delete_public_access_block</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeletePublicAccessBlock.html&gt;</p> <h3>get_bucket_accelerate_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAccelerateConfiguration.html&gt;</p> <h3>get_bucket_acl</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAcl.html&gt;</p> <h3>get_bucket_analytics</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketAnalytics.html&gt;</p> <h3>get_bucket_cors</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketCors.html&gt;</p> <h3>get_bucket_encryption</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketEncryption.html&gt;</p> <h3>get_bucket_intelligent_tiering_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketIntelligentTieringConfiguration.html&gt;</p> <h3>get_bucket_inventory_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketInventoryConfiguration.html&gt;</p> <h3>get_bucket_lifecycle_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycleConfiguration.html&gt;</p> <h3>get_bucket_location</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLocation.html&gt;</p> <h3>get_bucket_logging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLogging.html&gt;</p> <h3>get_bucket_metrics_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketMetricsConfiguration.html&gt;</p> <h3>get_bucket_notification_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketNotificationConfiguration.html&gt;</p> <h3>get_bucket_ownership_controls</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketOwnershipControls.html&gt;</p> <h3>get_bucket_policy</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketPolicy.html&gt;</p> <h3>get_bucket_policy_status</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketPolicyStatus.html&gt;</p> <h3>get_bucket_replication</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketReplication.html&gt;</p> <h3>get_bucket_request_payment</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketRequestPayment.html&gt;</p> <h3>get_bucket_tagging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketTagging.html&gt;</p> <h3>get_bucket_versioning</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html&gt;</p> <h3>get_bucket_website</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketWebsite.html&gt;</p> <h3>get_object_acl</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAcl.html&gt;</p> <h3>get_object_attributes</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectAttributes.html&gt;</p> <h3>get_object_legal_hold</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectLegalHold.html&gt;</p> <h3>get_object_lock_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectLockConfiguration.html&gt;</p> <h3>get_object_retention</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectRetention.html&gt;</p> <h3>get_object_tagging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTagging.html&gt;</p> <h3>get_object_torrent</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObjectTorrent.html&gt;</p> <h3>get_public_access_block</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html&gt;</p> <h3>put_bucket_cors</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketCors.html&gt;</p> <h3>put_bucket_encryption</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketEncryption.html&gt;</p> <h3>put_bucket_intelligent_tiering_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketIntelligentTieringConfiguration.html&gt;</p> <h3>put_bucket_lifecycle</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycle.html&gt;</p> <h3>put_bucket_lifecycle_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketLifecycleConfiguration.html&gt;</p> <h3>put_bucket_replication_configuration</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketReplicationConfiguration.html&gt;</p> <h3>put_bucket_tagging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html&gt;</p> <h3>put_bucket_versioning</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html&gt;</p> <h3>put_object</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html&gt;</p> <h3>put_object_acl</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectAcl.html&gt;</p> <h3>put_object_legal_hold</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLegalHold.html&gt;</p> <h3>put_object_lock_configuraiton</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLockConfiguraiton.html&gt;</p> <h3>put_object_retention</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectRetention.html&gt;</p> <h3>put_object_tagging</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectTagging.html&gt;</p> <h3>put_public_access_block</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutPublicAccessBlock.html&gt;</p> <h3>restore_object</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_RestoreObject.html&gt;</p> <h3>upload_part</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPart.html&gt;</p> <h3>upload_part_copy</h3>
<p>&lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_UploadPartCopy.html&gt;</p> <h2>SEE OTHER</h2>
<p>Amazon::S3, Amazon::S3::Bucket</p> <h2>AUTHOR</h2>
<p>Rob Lauer - &lt;bigfoot@cpan.org&gt;</p>
