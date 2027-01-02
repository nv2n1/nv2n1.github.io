---
title: "Net::Amazon::S3::Authorization::IAM(3)"
name: "net-amazon-s3-authorization-iam"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-authorization-iam/"
description: "Net::Amazon::S3::Authorization::IAM – IAM authorization information"
---

<p>Net::Amazon::S3::Authorization::IAM – IAM authorization information</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::Amazon::S3;
        use Net::Amazon::S3::Authorization::IAM;
        # obtain instance credentials
        use VM::EC2::Security::CredentialCache;
        my $s3 = Net::Amazon::S3-&gt;new (
                authorization_context =&gt; Net::Amazon::S3::Authorization::IAM-&gt;new,
                ...
        );
        # or just provide your values
        my $s3 = Net::Amazon::S3-&gt;new (
                authorization_context =&gt; Net::Amazon::S3::Authorization::IAM-&gt;new (
                        aws_access_key_id     =&gt; ...,
                        aws_secret_access_key =&gt; ...,
                        aws_session_token     =&gt; ...,
                ),
                ...
        );</code></pre><h2>DESCRIPTION</h2>
<p>Authorization context using instance session credentials.</p>
<p>Unless specified authorization context obtains credentials via VM::EC2::Security::CredentialCache. It is not listed as a Net::Amazon::S3 dependency.</p> <h2>INCOMPATIBILITY WARNING</h2>
<p>This module with its dependencies will be moved out and distributed separately without dependency from Net::Amazon::S3.</p>
<p>If you use IAM, please consider to add proper &quot;use&quot; statement into your code.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
