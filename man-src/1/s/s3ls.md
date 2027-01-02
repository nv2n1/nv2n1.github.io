---
title: "s3ls(1)"
name: "s3ls"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3ls/"
description: "s3ls – List S3 buckets and bucket contents"
---

<p>s3ls – List S3 buckets and bucket contents</p> <h2>SYNOPSIS</h2>
<p>s3ls [options]</p><p>s3ls [options] [ [ bucket | bucket/item ] ...]</p><pre><code> Options:
   --access-key    AWS Access Key ID
   --secret-key    AWS Secret Access Key
   --long
 Environment:
   AWS_ACCESS_KEY_ID
   AWS_ACCESS_KEY_SECRET</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Output what is being done as it is done.</dd> 
<dt><b>--access-key</b> and <b>--secret-key</b></dt> 
<dd>Specify the &quot;AWS Access Key Identifiers&quot; for the AWS account. <b>--access-key</b> is the &quot;Access Key ID&quot;, and <b>--secret-key</b> is the &quot;Secret Access Key&quot;. These are effectively the &quot;username&quot; and &quot;password&quot; to the AWS account, and should be kept confidential. <p>The access keys MUST be specified, either via these command line parameters, or via the <b>AWS_ACCESS_KEY_ID</b> and <b>AWS_ACCESS_KEY_SECRET</b> environment variables.</p> <p>Specifying them on the command line overrides the environment variables.</p> </dd> 
<dt><b>--secure</b></dt> 
<dd>Uses SSL/TLS HTTPS to communicate with the AWS service, instead of HTTP.</dd> 
<dt><b>--long</b></dt> 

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
<p>Lists the buckets owned by the user, or all the item keys in a given bucket, or attributes associated with a given item.</p>
<p>If no buckets or bucket/itemkey is specified on the command line, all the buckets owned by the user are listed.</p>
<p>If the &quot;--long&quot; option is specified, the creation date of each bucket is also output.</p>
<p>If a bucket name is specified on the command line, all the item keys in that bucket are listed.</p>
<p>If the &quot;--long&quot; option is specified, the ID and display string of the item owner, the creation date, the MD5, and the size of the item are also output.</p>
<p>If a bucket name and an item key, separated by a slash character, is specified on the command line, then the bucket name and the item key are output. This is useful to check that the item actually exists.</p>
<p>If the &quot;--long&quot; option is specified, all the HTTP attributes of the item are also output. This will include Content-Length, Content-Type, ETag (which is the MD5 of the item contents), and Last-Modifed.</p>
<p>It may also include the HTTP attributes Content-Language, Expires, Cache-Control, Content-Disposition, and Content-Encoding.</p>
<p>It will also include any x-amz- metadata headers.</p> <h2>BUGS</h2>
<p>Report bugs to Mark Atwood mark@fallenpegasus.com.</p>
<p>Occasionally the S3 service will randomly fail for no externally apparent reason. When that happens, this tool should retry, with a delay and a backoff.</p>
<p>Access to the S3 service can be authenticated with a X.509 certificate, instead of via the &quot;AWS Access Key Identifiers&quot;. This tool should support that.</p>
<p>It might be useful to be able to specify the &quot;AWS Access Key Identifiers&quot; in the user's &quot;~/.netrc&quot; file. This tool should support that.</p>
<p>Errors and warnings are very &quot;Perl-ish&quot;, and can be confusing.</p>
<p>Trying to access a bucket or item that does not exist or is not accessible by the user generates less than helpful error messages.</p>
<p>This tool does not efficiently handle listing huge buckets, as it downloads and parses the entire bucket listing, before it outputs anything.</p>
<p>This tool does not take advantage of the prefix, delimiter, and hierarchy features of the AWS S3 key listing API.</p> <h2>AUTHOR</h2>
<p>Written by Mark Atwood mark@fallenpegasus.com.</p>
<p>Many thanks to Wotan LLC &lt;http://wotanllc.com&gt;, for supporting the development of these S3 tools.</p>
<p>Many thanks to the Amazon AWS engineers for developing S3.</p> <h2>SEE ALSO</h2>
<p>These tools use the Net::Amazon:S3 Perl module.</p>
<p>The Amazon Simple Storage Service (S3) is documented at &lt;http://aws.amazon.com/s3&gt;.</p>
