---
title: "htslib-s3-plugin(7)"
name: "htslib-s3-plugin"
section: "7"
letter: "h"
url: "/docs/linux/man/7-htslib-s3-plugin/"
description: "htslib-s3-plugin – htslib AWS S3 plugin"
---

<p>htslib-s3-plugin – htslib AWS S3 plugin</p>
 <h2>DESCRIPTION</h2>
<p>The S3 plugin allows htslib file functions to communicate with servers that use the AWS S3 protocol. Files are identified by their bucket and object key in a URL format e.g.</p>
<p><b>s3://mybucket/path/to/file</b></p>
<p>With <i>path/to/file</i> being the object key.</p>
<p>Necessary security information can be provided in as part of the URL, in environment variables or from configuration files.</p>
<p>The full URL format is:</p>
<p><b>s3[+SCHEME]://[ID[:SECRET[:TOKEN]]@]BUCKET/PATH</b></p>
<p>The elements are:</p>
<dl> 
<dt><i>SCHEME</i></dt> 
<dd>The protocol used. Defaults to <i>https</i>.</dd> 
<dt><i>ID</i></dt> 
<dd>The user AWS access key.</dd> 
<dt><i>SECRET</i></dt> 
<dd>The secret key for use with the access key.</dd> 
<dt><i>TOKEN</i></dt> 
<dd>Token used for temporary security credentials.</dd> 
<dt><i>BUCKET</i></dt> 
<dd>AWS S3 bucket.</dd> 
<dt><i>PATH</i></dt> 
<dd>Path to the object under the bucket.</dd>
</dl>
<p>The environment variables below will be used if the user ID is not set.</p>
<dl> 
<dt><b>AWS_ACCESS_KEY_ID</b></dt> 
<dd>The user AWS access key.</dd> 
<dt><b>AWS_SECRET_ACCESS_KEY</b></dt> 
<dd>The secret key for use with the access key.</dd> 
<dt><b>AWS_DEFAULT_REGION</b></dt> 
<dd>The region to use. Defaults to <i>us-east-1</i>.</dd> 
<dt><b>AWS_SESSION_TOKEN</b></dt> 
<dd>Token used for temporary security credentials.</dd> 
<dt><b>AWS_DEFAULT_PROFILE</b></dt> 
<dd>The profile to use in <i>credentials</i>, <i>config</i> or <i>s3cfg</i> files. Defaults to <i>default</i>.</dd> 
<dt><b>AWS_PROFILE</b></dt> 
<dd>Same as above.</dd> 
<dt><b>AWS_SHARED_CREDENTIALS_FILE</b></dt> 
<dd>Location of the credentials file. Defaults to <i>~/.aws/credentials</i>.</dd> 
<dt><b>HTS_S3_S3CFG</b></dt> 
<dd>Location of the s3cfg file. Defaults to <i>~/.s3cfg</i>.</dd> 
<dt><b>HTS_S3_HOST</b></dt> 
<dd>Sets the host. Defaults to <i>s3.amazonaws.com</i>.</dd> 
<dt><b>HTS_S3_V2</b></dt> 
<dd>If set use signature v2 rather the default v4. This will limit the plugin to reading only.</dd> 
<dt><b>HTS_S3_PART_SIZE</b></dt> 
<dd>Sets the upload part size in Mb, the minimum being 5Mb. By default the part size starts at 5Mb and expands at regular intervals to accommodate bigger files (up to 2.5 Tbytes with the current rate). Using this setting disables the automatic part size expansion.</dd> 
<dt><b>HTS_S3_ADDRESS_STYLE</b></dt> 
<dd>Sets the URL style. Options are auto (default), virtual or path.</dd>
</dl>
<p>In the absence of an ID from the previous two methods the credential/config files will be used. The default file locations are either <i>~/.aws/credentials</i> or <i>~/.s3cfg</i> (in that order).</p>
<p>Entries used in aws style credentials file are aws_access_key_id, aws_secret_access_key, aws_session_token, region, addressing_style and expiry_time (unofficial, see SHORT-LIVED CREDENTIALS below). Only the first two are usually needed.</p>
<p>Entries used in s3cmd style config files are access_key, secret_key, access_token, host_base, bucket_location and host_bucket. Again only the first two are usually needed. The host_bucket option is only used to set a path-style URL, see below.</p>
 <h2>SHORT-LIVED CREDENTIALS</h2>
<p>Some cloud identity and access management (IAM) systems can make short-lived credentials that allow access to resources. These credentials will expire after a time and need to be renewed to give continued access. To enable this, the S3 plugin allows an <i>expiry_time</i> entry to be set in the <i>.aws/credentials</i> file. The value for this entry should be the time when the token expires, following the format in RFC3339 section 5.6, which takes the form:</p>
<p> <br/> 2012-04-29T05:20:48Z</p>
<p>That is, year - month - day, the letter &quot;T&quot;, hour : minute : second. The time can be followed by the letter &quot;Z&quot;, indicating the UTC timezone, or an offset from UTC which is a &quot;+&quot; or &quot;-&quot; sign followed by two digits for the hours offset, &quot;:&quot;, and two digits for the minutes.</p>
<p>The S3 plugin will attempt to re-read the credentials file up to 1 minute before the given expiry time, which means the file needs to be updated with new credentials before then. As the exact way of doing this can vary between services and IAM providers, the S3 plugin expects this to be done by an external user-supplied process. This may be achieved by running a program that replaces the file as new credentials become available. The following script shows how it might be done for AWS instance credentials:</p>

<pre>#!/bin/sh
instance='http://169.254.169.254'
tok_url=&quot;$instance/latest/api/token&quot;
ttl_hdr='X-aws-ec2-metadata-token-ttl-seconds: 10'
creds_url=&quot;$instance/latest/meta-data/iam/security-credentials&quot;
key1='aws_access_key_id = \(.AccessKeyId)\n'
key2='aws_secret_access_key = \(.SecretAccessKey)\n'
key3='aws_session_token = \(.Token)\n'
key4='expiry_time = \(.Expiration)\n'
while true; do
    token=`curl -X PUT -H &quot;$ttl_hdr&quot; &quot;$tok_url&quot;`
    tok_hdr=&quot;X-aws-ec2-metadata-token: $token&quot;
    role=`curl -H &quot;$tok_hdr&quot; &quot;$creds_url/&quot;`
    expires='now'
    ( curl -H &quot;$tok_hdr&quot; &quot;$creds_url/$role&quot; \
      | jq -r &quot;\&quot;${key1}${key2}${key3}${key4}\&quot;&quot; &gt; credentials.new ) \
      &amp;&amp; mv -f credentials.new credentials \
      &amp;&amp; expires=`grep expiry_time credentials | cut -d ' ' -f 3-`
    if test $? -ne 0 ; then break ; fi
    expiry=`date -d &quot;$expires - 3 minutes&quot; '+%s'`
    now=`date '+%s'`
    test &quot;$expiry&quot; -gt &quot;$now&quot; &amp;&amp; sleep $((($expiry - $now) / 2))
    sleep 30
done
</pre>
<p>Note that the <i>expiry_time</i> key is currently only supported for the <i>.aws/credentials</i> file (or the file referred to in the <b>AWS_SHARED_CREDENTIALS_FILE</b> environment variable).</p>
 <h2>NOTES</h2>
<p>In most cases this plugin transforms the given URL into a virtual host-style format e.g. <i>https://bucket.host/path/to/file</i>. A path-style format is used where the URL is not DNS compliant or the bucket name contains a dot e.g. <i>https://host/bu.cket/path/to/file</i>.</p>
<p>Path-style can be forced by setting one either HTS_S3_ADDRESS_STYLE, addressing_style or host_bucket. The first two can be set to <b>path</b> while host_bucket must <b>not</b> include the <b>%(bucket).s</b> string.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-htsfile/">htsfile</a></i>(1) <i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>RFC 3339: &lt;https://www.rfc-editor.org/rfc/rfc3339#section-5.6&gt;</p>
<p>htslib website: &lt;http://www.htslib.org/&gt;</p>
