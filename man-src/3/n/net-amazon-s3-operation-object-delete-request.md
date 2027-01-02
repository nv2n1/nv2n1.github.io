---
title: "Net::Amazon::S3::Operation::Object::Delete::Request(3)"
name: "net-amazon-s3-operation-object-delete-request"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-operation-object-delete-request/"
description: "Net::Amazon::S3::Operation::Object::Delete::Request – An internal class to delete an object"
---

<p>Net::Amazon::S3::Operation::Object::Delete::Request – An internal class to delete an object</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        my $http_request = Net::Amazon::S3::Operation::Object::Delete::Request-&gt;new (
                s3     =&gt; $s3,
                bucket =&gt; $bucket,
                key    =&gt; $key,
        );</code></pre><h2>DESCRIPTION</h2>
<p>Implements operation DeleteObject &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html&gt;</p>
<p>This module deletes an object.</p> <h2>METHODS</h2> <h3>http_request</h3>
<p>This method returns a HTTP::Request object.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
