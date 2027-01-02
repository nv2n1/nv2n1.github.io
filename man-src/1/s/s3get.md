---
title: "s3get(1)"
name: "s3get"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3get/"
description: "s3get – Retrieve contents of S3 items"
---

<p>s3get – Retrieve contents of S3 items</p> <h2>SYNOPSIS</h2>
<p>s3get [options]</p><p>s3get [options] [ bucket/item ...]</p><pre><code> Options:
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
<dd>Output what is being done as it is done.</dd> 
<dt><b>--access-key</b> and <b>--secret-key</b></dt> 
<dd>Specify the &quot;AWS Access Key Identifiers&quot; for the AWS account. <b>--access-key</b> is the &quot;Access Key ID&quot;, and <b>--secret-key</b> is the &quot;Secret Access Key&quot;. These are effectively the &quot;username&quot; and &quot;password&quot; to the AWS account, and should be kept confidential. <p>The access keys MUST be specified, either via these command line parameters, or via the <b>AWS_ACCESS_KEY_ID</b> and <b>AWS_ACCESS_KEY_SECRET</b> environment variables.</p> <p>Specifying them on the command line overrides the environment variables.</p> </dd> 
<dt><b>--secure</b></dt> 
<dd>Uses SSL/TLS HTTPS to communicate with the AWS service, instead of HTTP.</dd>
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
<p>Retrieves S3 items, and outputs them to stdout.</p> <h2>BUGS</h2>
<p>Report bugs to Mark Atwood mark@fallenpegasus.com.</p>
<p>Occasionally the S3 service will randomly fail for no externally apparent reason. When that happens, this tool should retry, with a delay and a backoff.</p>
<p>Access to the S3 service can be authenticated with a X.509 certificate, instead of via the &quot;AWS Access Key Identifiers&quot;. This tool should support that.</p>
<p>It might be useful to be able to specify the &quot;AWS Access Key Identifiers&quot; in the user's &quot;~/.netrc&quot; file. This tool should support that.</p>
<p>Errors and warnings are very &quot;Perl-ish&quot;, and can be confusing.</p>
<p>Trying to access an item that does not exist or is not accessible by the user generates less than helpful error messages.</p>
<p>Trying to retrieve a bucket instead of an item is silently skipped.</p> <h2>TODO</h2>
<pre>  option to write to files instead of stdout
  option to write to paths instead of stdout
  option to write to a tar file stream, for multiple items
  option to write extended file attributes based on S3 &amp; HTTP metadata
  option to have a progress bar
</pre> <h2>AUTHOR</h2>
<p>Written by Mark Atwood mark@fallenpegasus.com.</p>
<p>Many thanks to Wotan LLC &lt;http://wotanllc.com&gt;, for supporting the development of these S3 tools.</p>
<p>Many thanks to the Amazon AWS engineers for developing S3.</p> <h2>SEE ALSO</h2>
<p>These tools use the Net::Amazon:S3 Perl module.</p>
<p>The Amazon Simple Storage Service (S3) is documented at &lt;http://aws.amazon.com/s3&gt;.</p>
