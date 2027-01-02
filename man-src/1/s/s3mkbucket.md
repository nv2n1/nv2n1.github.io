---
title: "s3mkbucket(1)"
name: "s3mkbucket"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3mkbucket/"
description: "s3mkbucket – Create Amazon AWS S3 buckets"
---

<p>s3mkbucket – Create Amazon AWS S3 buckets</p> <h2>SYNOPSIS</h2>
<p>s3mkbucket [options] [bucket ...]</p><pre><code> Options:
   --access-key    AWS Access Key ID
   --secret-key    AWS Secret Access Key
   --acl-short     private|public-read|public-read-write|authenticated-read
 Environment:
   AWS_ACCESS_KEY_ID
   AWS_ACCESS_KEY_SECRET</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print a message for each created bucket.</dd> 
<dt><b>--access-key</b> and <b>--secret-key</b></dt> 
<dd>Specify the &quot;AWS Access Key Identifiers&quot; for the AWS account. <b>--access-key</b> is the &quot;Access Key ID&quot;, and <b>--secret-key</b> is the &quot;Secret Access Key&quot;. These are effectively the &quot;username&quot; and &quot;password&quot; to the AWS account, and should be kept confidential. <p>The access keys MUST be specified, either via these command line parameters, or via the <b>AWS_ACCESS_KEY_ID</b> and <b>AWS_ACCESS_KEY_SECRET</b> environment variables.</p> <p>Specifying them on the command line overrides the environment variables.</p> </dd> 
<dt><b>--secure</b></dt> 
<dd>Uses SSL/TLS HTTPS to communicate with the AWS service, instead of HTTP.</dd> 
<dt><b>--acl-short</b></dt> 
<dd>Apply a &quot;canned ACL&quot; to the bucket when it is created. To set a more complex ACL, use the &quot;s3acl&quot; tool after the bucket is created. <p>The following canned ACLs are currently defined by S3:</p> </dd>
</dl> <dl> 
<dt><b>private</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot;. No one else has any access rights. This is the default.</dd> 
<dt><b>public-read</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot;. The anonymous principal is granted &quot;READ&quot; access.</dd> 
<dt><b>public-read-write</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot;. The anonymous principal is granted &quot;READ&quot; and &quot;WRITE&quot; access. This is a useful policy to apply to a bucket, if you intend for any anonymous user to PUT objects into the bucket.</dd> 
<dt><b>authenticated-read</b></dt> 
<dd>Owner gets &quot;FULL_CONTROL&quot; . Any principal authenticated as a registered Amazon S3 user is granted &quot;READ&quot; access.</dd>
</dl> 
<dl> 
<dt><b>bucket</b></dt> 
<dd>One or more bucket names. As many as possible will be created. <p>A user may have no more than 100 buckets.</p> <p>Bucket names must be between 3 and 255 characters long, and can only contain alphanumeric characters, underscore, period, and dash. Bucket names are case sensitive. Buckets with names containing uppercase characters or underscores are not accessible using the virtual hosting method.</p> <p>Buckets are unique in a global namespace. That means if someone has created a bucket with a given name, someone else cannot create another bucket with the same name.</p> <p>If a bucket name begins with one or more dashes, it might be mistaken for a command line option. If this is the case, separate the command line options from the bucket names with two dashes, like so:</p>  <pre>  s3mkbucket --verbose -- --bucketname
    </pre> </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>AWS_ACCESS_KEY_ID</b> and <b>AWS_ACCESS_KEY_SECRET</b></dt> 
<dd>Specify the &quot;AWS Access Key Identifiers&quot; for the AWS account. <b>AWS_ACCESS_KEY_ID</b> contains the &quot;Access Key ID&quot;, and <b>AWS_ACCESS_KEY_SECRET</b> contains the &quot;Secret Access Key&quot;. These are effectively the &quot;username&quot; and &quot;password&quot; to the AWS service, and should be kept confidential. <p>The access keys MUST be specified, either via these environment variables, or via the <b>--access-key</b> and <b>--secret-key</b> command line parameters.</p> <p>If the command line parameters are set, they override these environment variables.</p> </dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The configuration options will be read from the file &quot;~/.s3-tools&quot; if it exists. The format is the same as the command line options with one option per line. For example, the file could contain:</p>

<pre>    --access-key &lt;AWS access key&gt;
    --secret-key &lt;AWS secret key&gt;
    --secure
</pre>
<p>This example configuration file would specify the AWS access keys and that a secure connection using HTTPS should be used for all communications.</p> <h2>DESCRIPTION</h2>
<p>Create buckets in the Amazon Simple Storage Service (S3).</p> <h2>BUGS</h2>
<p>Report bugs to Mark Atwood mark@fallenpegasus.com.</p>
<p>Making a bucket that already exists and is owned by the user does not fail. It is unclear whether this is a bug or not.</p>
<p>Occasionally the S3 service will randomly fail for no externally apparent reason. When that happens, this tool should retry, with a delay and a backoff.</p>
<p>Access to the S3 service can be authenticated with a X.509 certificate, instead of via the &quot;AWS Access Key Identifiers&quot;. This tool should support that.</p>
<p>It might be useful to be able to specify the &quot;AWS Access Key Identifiers&quot; in the user's &quot;~/.netrc&quot; file. This tool should support that.</p>
<p>Errors and warnings are very &quot;Perl-ish&quot;, and can be confusing.</p> <h2>AUTHOR</h2>
<p>Written by Mark Atwood mark@fallenpegasus.com.</p>
<p>Many thanks to Wotan LLC &lt;http://wotanllc.com&gt;, for supporting the development of these S3 tools.</p>
<p>Many thanks to the Amazon AWS engineers for developing S3.</p> <h2>SEE ALSO</h2>
<p>These tools use the Net::Amazon:S3 Perl module.</p>
<p>The Amazon Simple Storage Service (S3) is documented at &lt;http://aws.amazon.com/s3&gt;.</p>
