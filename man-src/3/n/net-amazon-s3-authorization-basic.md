---
title: "Net::Amazon::S3::Authorization::Basic(3)"
name: "net-amazon-s3-authorization-basic"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-authorization-basic/"
description: "Net::Amazon::S3::Authorization::Basic – Basic authorization information"
---

<p>Net::Amazon::S3::Authorization::Basic – Basic authorization information</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::Amazon::S3;
        my $s3 = Net::Amazon::S3-&gt;new (
                authorization_context =&gt; Net::Amazon::S3::Authorization::Basic-&gt;new (
                        aws_access_key_id     =&gt; ...,
                        aws_secret_access_key =&gt; ...,
                ),
                ...
        );</code></pre><h2>DESCRIPTION</h2>
<p>Basic authorization context for access_key / secret_key authorization.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
