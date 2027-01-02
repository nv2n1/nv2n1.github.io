---
title: "Net::Amazon::S3::Tools(3)"
name: "net-amazon-s3-tools"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-tools/"
description: "Net::Amazon::S3::Tools – command line tools for Amazon S3"
---

<p>Net::Amazon::S3::Tools – command line tools for Amazon S3</p> <h2>SYNOPSIS</h2>
<pre><code>  s3acl [options] [[bucket|bucket/key] ...]
  s3ls [options]
  s3ls [options] [ bucket/item ... ]
  s3get [options] [ bucket/item ... ]
  s3put [options] [ bucket/item ... ]
  s3mkbucket [options] [ bucket ... ]
  s3rmbucket [options] [ bucket ... ]</code></pre><h2>OPTIONS</h2>
<p>Each of the tools have their own specific command line options, but the also all share some common command line options, which are described here.</p>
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
</dl> <h2>DESCRIPTION</h2>
<p>These S3 command line tools allow you to manipulate and populate an S3 account. Refer to the documentation (pod and man) for each of the tools.</p>
<p>This Net::Amazon::S3::Tools module is mostly just a stub, to hoist the bundling and installation of the executable scripts that make up the actual tools.</p> <h2>BUGS</h2>
<p>Report bugs to Mark Atwood mark@fallenpegasus.com.</p>
<p>Occasionally the S3 service will randomly fail for no externally apparent reason. When that happens, these tools should retry, with a delay and a backoff.</p>
<p>Access to the S3 service can be authenticated with a X.509 certificate, instead of via the &quot;AWS Access Key Identifiers&quot;. These tools should support that.</p>
<p>It might be useful to be able to specify the &quot;AWS Access Key Identifiers&quot; in the user's &quot;~/.netrc&quot; file. These tools should support that.</p>
<p>Errors and warnings are very &quot;Perl-ish&quot;, and can be confusing.</p> <h2>SEE ALSO</h2>
<p>These tools use the Net::Amazon::S3 Perl module.</p>
<p>The Amazon Simple Storage Service is documented at &lt;http://aws.amazon.com/s3&gt;.</p>
<p>These tools are hosted at &lt;http://fallenpegasus.com/code/s3-tools&gt;.</p> <h2>AUTHOR</h2>
<p>Written by Mark Atwood mark@fallenpegasus.com.</p>
<p>Many thanks to Wotan LLC &lt;http://wotanllc.com&gt;, for supporting the development of these S3 tools.</p>
<p>Many thanks to the Amazon AWS engineers for developing S3.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2007,2008 by Mark Atwood</p>
<p>This module is not an official Amazon product or service. Information used to create this module was obtained only from publicly available information, mainly from the published Amazon documentation.</p>

<pre>    This module is free software: you can redistribute it and/or modify
    it under the terms of the GNU Lesser General Public License as published
    by the Free Software Foundation, either version 2.1 of the License, or
    (at your option) any later version.
    This program is distributed in the hope that it will be useful,
    but WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
    GNU General Public License for more details.
    You should have received a copy of the GNU General Public License
    and the GNU Lesser General Public License along with this program.
    If not, see &lt;http://www.gnu.org/licenses/&gt;.
</pre>
