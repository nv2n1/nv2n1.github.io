---
title: "Net::Amazon::S3::Operation::Bucket::Tags::Add::Request(3)"
name: "net-amazon-s3-operation-bucket-tags-add-request"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-operation-bucket-tags-add-request/"
description: "Net::Amazon::S3::Operation::Bucket::Tags::Add::Request – Internal class to build PutObjectTagging requests"
---

<p>Net::Amazon::S3::Operation::Bucket::Tags::Add::Request – Internal class to build PutObjectTagging requests</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        my $request = Net::Amazon::S3::Operation::Bucket::Tags::Add::Request-&gt;new (
                s3      =&gt; $s3,
                bucket  =&gt; $bucket,
                tags    =&gt; { tag1 =&gt; 'val1', ... },
        );</code></pre><h2>DESCRIPTION</h2>
<p>Implements a request part of an operation PutBucketTagging &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html&gt;</p> <h2>PROPERIES</h2> <h3>tags</h3>
<p>Key/value tag pairs</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is a part of Net::Amazon::S3 distribution.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
