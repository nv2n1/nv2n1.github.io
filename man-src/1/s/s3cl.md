---
title: "s3cl(1)"
name: "s3cl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-s3cl/"
description: "s3cl – Command line for Amazon s3 cloud storage"
---

<p>s3cl – Command line for Amazon s3 cloud storage</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<p>s3cl command [options]</p><pre><code>  s3cl buckets
  s3cl mkbucket --bucket some_bucket_name --jurisdiction [EU|US]
  s3cl ls &lt;bucket&gt;:[prefix]
  s3cl cp &lt;bucket&gt;:&lt;key&gt; /path/[filename]
  s3cl sync &lt;bucket&gt;:[prefix] /path/
  s3cl sync_up [--acl_short=public-read] &lt;bucket&gt;:[prefix] /path/
  s3cl rm &lt;bucket&gt;:&lt;key&gt;
 Options:
   -help            brief help message
   -man             full documentation
 We take NO responsibility for the costs incured through using
 this script.
 To run this script, you need to set a pair of environment variables:
 AWS_ACCESS_KEY_ID
 AWS_ACCESS_KEY_SECRET</code></pre><h2>DESCRIPTION</h2>
<p>This program gives a command line interface to Amazons s3 storage service. It does not limit the number of requests (which may cost you more money than if you did it a different way!) and each request costs Money (although some costs from EC2 may be $0.0, check latest from Amazon costs page) - we take NO responsibility for your bill.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>buckets</b></dt> 
<dd>s3cl buckets <p>List all buckets for this account.</p> </dd> 
<dt><b>mkbucket</b></dt> 
<dd>s3cl mkbucket --bucket sombucketname [--jurisdiction [EU|US]] <p>Create a new bucket, optionally specifying what jurisdiction it should be created in.</p> </dd> 
<dt><b>ls</b></dt> 
<dd>s3cl ls &lt;bucket&gt;:[prefix] <p>List contents of a bucket, the optional <b>prefix</b> can be partial, in which case all keys matching this as the start of the key name will be returned. If no <b>prefix</b> is supplied all keys of the bucket will be returned.</p> </dd> 
<dt><b>cp</b></dt> 
<dd>s3cl cp &lt;bucket&gt;:&lt;key&gt; target_file <p>s3cl cp &lt;bucket&gt;:&lt;key&gt; target_directory</p> <p>Copy a single key from the bucket to the target file, or into the target_directory.</p> </dd> 
<dt><b>sync</b></dt> 
<dd>s3cl sync &lt;bucket&gt;:[prefix] target_dir <p>Downloads all files matching the prefix into a directory structure replicating that of the prefix and all 'sub-directories'. It will download ALL files - even if already on your local disk:</p> <p>http://www.amazon.com/gp/browse.html?node=16427261</p>  <pre>  #  Data transfer &quot;in&quot; and &quot;out&quot; refers to transfer into and out
  #  of Amazon S3.  Data transferred between Amazon EC2 and
  #  Amazon S3, is free of charge (i.e., $0.00 per GB), except
  #  data transferred between Amazon EC2 and Amazon S3-Europe,
  #  which will be charged at regular rates.
    </pre> </dd> 
<dt><b>sync_up</b></dt> 
<dd>s3cl sync_up [--acl_short=public-read] &lt;bucket&gt;:[prefix] /path/ <p>Upload all the files below /path/ to S3, with an optional prefix at the start of the key name. The existing S3 files and meta data are fetched from S3 and the md5 (etag) is compaired to what is on the local disk, files are not upload if the content has not changed.</p> <p>Use --acl_short to set access control, options from Net::Amazon::S3::Bucket#set_acl this is only applied when the file is uploaded.</p> <p>Each files content-type is worked out using MIME::Types, if this does not match 'text/plain' is used for ASCII text files, otherwise a warning is issued and the file is NOT uploaded.</p> <p>Currently this does NOT remove old files from S3, and if there is any change to a file then the entire file will be reuploaded.</p> </dd> 
<dt><b>rm</b></dt> 
<dd>s3cl rm &lt;bucket&gt;:&lt;key&gt; <p>Remove a key(file) from the bucket, removing a non-existent file is not classed as an error. Once removed the key (file) can not be restored - so use with care!</p> </dd>
</dl> <h2>ABOUT</h2>
<p>This module contains code modified from Amazon that contains the following notice (which is also applicicable to this code):</p>

<pre>  #  This software code is made available &quot;AS IS&quot; without
  #  warranties of any kind.  You may copy, display, modify and
  #  redistribute the software code either by itself or as incorporated
  #  into your code; provided that you do not remove any proprietary
  #  notices.  Your use of this software code is at your own risk and
  #  you waive any claim against Amazon Digital Services, Inc. or its
  #  affiliates with respect to your use of this software code.
  #  (c) 2006 Amazon Digital Services, Inc. or its affiliates.
</pre> <h2>AUTHOR</h2>
<p>Leo Lapworth &lt;LLAP@cuckoo.org&gt; - Part of the HinuHinu project</p>
