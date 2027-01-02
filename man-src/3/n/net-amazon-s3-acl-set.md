---
title: "Net::Amazon::S3::ACL::Set(3)"
name: "net-amazon-s3-acl-set"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-acl-set/"
description: "Net::Amazon::S3::ACL::Set – Representation of explicit ACL"
---

<p>Net::Amazon::S3::ACL::Set – Representation of explicit ACL</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::Amazon::S3::ACL;
        $acl = Net::Amazon::S3::ACL-&gt;new
                -&gt;grant_full_control (
                        id =&gt; 11112222333,
                        id =&gt; 444455556666,
                        uri =&gt; 'predefined group uri',
                        email =&gt; 'email-address',
                )
                -&gt;grant_write (
                        ...
                )
                ;</code></pre><h2>DESCRIPTION</h2>
<p>Class representing explicit Amazon S3 ACL configuration.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates new instance.</p> <h3>grant_full_control (@grantees)</h3> <h3>grant_read (@grantees)</h3> <h3>grant_read_acp (@grantees)</h3> <h3>grant_write (@grantees)</h3> <h3>grant_write_acp (@grantees)</h3> <h2>GRANTEES</h2>
<p>See also &quot;Who Is a Grantee?&quot; &lt;https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#specifying-grantee&gt; in Amazon S3 documentation.</p>
<p>Each grant_* method accepts list of grantees either in key-value format or as an instance of &quot;Net::Amazon::S3::ACL::Grantee::*&quot;.</p>
<dl> 
<dt>canonical user ID</dt> 
<dd> <pre>        -&gt;grant_read (
                id =&gt; 123,
                Net::Amazon::S3::ACL::Grantee::User-&gt;new (123),
        )
    </pre> </dd> 
<dt>predefined group uri</dt> 
<dd> <pre>        -&gt;grant_read (
                uri =&gt; 'http://...',
                Net::Amazon::S3::ACL::Grantee::Group-&gt;new ('http://...'),
                Net::Amazon::S3::ACL::Grantee::Group-&gt;ALL_USERS,
        )
    </pre> </dd> 
<dt>email address</dt> 
<dd> <pre>        -&gt;grant_read (
                email =&gt; 'foo@bar.baz',
                Net::Amazon::S3::ACL::Grantee::Email-&gt;new ('foo@bar.baz'),
        );
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is part of Net::Amazon::S3.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
