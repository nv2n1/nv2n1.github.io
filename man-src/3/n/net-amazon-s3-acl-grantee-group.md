---
title: "Net::Amazon::S3::ACL::Grantee::Group(3)"
name: "net-amazon-s3-acl-grantee-group"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-acl-grantee-group/"
description: "Net::Amazon::S3::ACL::Grantee::Group – Represents group reference for ACL"
---

<p>Net::Amazon::S3::ACL::Grantee::Group – Represents group reference for ACL</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        use Net::Amazon::S3::ACL::Grantee::Group;
        my $group = Net::Amazon::S3::ACL::Grantee::Group-&gt;AUTHENTICATED_USERS;
        my $group = Net::Amazon::S3::ACL::Grantee::Group-&gt;ALL_USERS;
        my $group = Net::Amazon::S3::ACL::Grantee::Group-&gt;LOG_DELIVERY;
        my $group = Net::Amazon::S3::ACL::Grantee::Group-&gt;new ('http://...');
        my $group = Net::Amazon::S3::ACL::Grantee::Group-&gt;new (group =&gt; 'http://...');</code></pre><h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is part of Net::Amazon::S3.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
