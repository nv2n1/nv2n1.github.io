---
title: "Net::Amazon::S3::ACL(3)"
name: "net-amazon-s3-acl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-acl/"
description: "Net::Amazon::S3::ACL – Amazon S3 ACL support"
---

<p>Net::Amazon::S3::ACL – Amazon S3 ACL support</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>DESCRIPTION</h2>
<p>Every S3 action supporting ACL specification in request supports &quot;acl&quot; parameter.</p>
<p>Parameter is backward compatible with former &quot;acl_short&quot;.</p>
<dl> 
<dt>canned ACL</dt> 
<dd> <pre>        $s3-&gt;action (
                acl =&gt; Net::Amazon::S3::ACL::Canned-&gt;PRIVATE,
        );
    </pre> <p>Amazon S3 predefined grants are provided by builder methods, each representing corresponding canned ACL.</p> </dd>
</dl> <dl> 
<dt>PRIVATE</dt> 
 
<dt>PUBLIC_READ</dt> 
 
<dt>PUBLIC_READ_WRITE</dt> 
 
<dt>AWS_EXEC_READ</dt> 
 
<dt>AUTHENTICATED_READ</dt> 
 
<dt>BUCKET_OWNER_READ</dt> 
 
<dt>BUCKET_OWNER_FULL_CONTROL</dt> 
 
<dt>LOG_DELIVERY_WRITE</dt> 

</dl> <p>See Net::Amazon::S3::ACL::Canned for implementation details.</p>
<p>See Canned ACL &lt;https://docs.aws.amazon.com/AmazonS3/latest/dev/acl-overview.html#canned-acl&gt; in Amazon documentation.</p> <dl> 
<dt>canned ACL (coerced)</dt> 
<dd> <pre>        $s3-&gt;action (
                acl =&gt; 'private',
        );
    </pre> <p>Earlier versions of Net::Amazon::S3 supported only textual canned ACL. To not break code that use it coercion to Net::Amazon::S3::ACL::Canned is supported as well as &quot;acl_short&quot; operation argument.</p> <p>&quot;acl_short&quot; is deprecated now, only &quot;acl&quot; is supported.</p> <p>&quot;acl_short&quot; behaves like an &quot;acl&quot; alias. In case when both are defined, &quot;acl&quot; takes precedence.</p> </dd> 
<dt>exact ACL set</dt> 
<dd> <pre>        $s3-&gt;action (
                acl =&gt; Net::Amazon::S3::ACL::Set
                        -&gt;grant_read (id =&gt; $canonical_user_id)
                        -&gt;grant_full_control (email =&gt; $email_address)
                        ,
        );
    </pre> <p>Exact ACL set provides interface to &quot;x-amz-grant-*&quot; header fields.</p> <p>See Net::Amazon::S3::ACL::Set for implementation details.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is a part of Net::Amazon::S3 distribution.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
