---
title: "s3rmbucket(1)"
name: "s3rmbucket"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3rmbucket/"
description: "s3rmbucket – Delete Amazon AWS S3 buckets"
---

<p>s3rmbucket – Delete Amazon AWS S3 buckets</p> <h2>SYNOPSIS</h2>
<p>s3rmbucket [options] [bucket ...]</p><pre><code> Options:
   --access-key    AWS Access Key ID
   --secret-key    AWS Secret Access Key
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
<dt><b>bucket</b></dt> 
<dd>One or more bucket names. As many as possible will be deleted. <p>A bucket may only be deleted if it is empty.</p> <p>Bucket names must be between 3 and 255 characters long, and can only contain alphanumeric characters, underscore, period, and dash. Bucket names are case sensitive.</p> <p>If a bucket name begins with one or more dashes, it might be mistaken for a command line option. If this is the case, separate the command line options from the bucket names with two dashes, like so:</p>  <pre>  s3rmbucket --verbose -- --bucketname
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
<p>Delete buckets in the Amazon Simple Storage Service (S3). A bucket may only be deleted if it is empty.</p> <h2>BUGS</h2>
<p>Report bugs to Mark Atwood mark@fallenpegasus.com.</p>
<p>Occasionally the S3 service will randomly fail for no externally apparent reason. When that happens, this tool should retry, with a delay and a backoff.</p>
<p>Access to the S3 service can be authenticated with a X.509 certificate, instead of via the &quot;AWS Access Key Identifiers&quot;. This tool should support that.</p>
<p>It might be useful to be able to specify the &quot;AWS Access Key Identifiers&quot; in the user's &quot;~/.netrc&quot; file. This tool should support that.</p>
<p>Some errors and warnings are very &quot;Perl-ish&quot;, and can be confusing.</p>
<p>A bucket can only be deleted if it is empty. It might be useful to add an option to delete every item in the bucket before then deleting it, similar to the semantics of the &quot;rm -rf dir&quot; command. This tool should support that.</p> <h2>AUTHOR</h2>
<p>Written by Mark Atwood mark@fallenpegasus.com.</p>
<p>Many thanks to Wotan LLC &lt;http://wotanllc.com&gt;, for supporting the development of these S3 tools.</p>
<p>Many thanks to the Amazon AWS engineers for developing S3.</p> <h2>SEE ALSO</h2>
<p>These tools use the Net::Amazon:S3 Perl module.</p>
<p>The Amazon Simple Storage Service (S3) is documented at &lt;http://aws.amazon.com/s3&gt;.</p>
