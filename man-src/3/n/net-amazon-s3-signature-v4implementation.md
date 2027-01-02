---
title: "Net::Amazon::S3::Signature::V4Implementation(3)"
name: "net-amazon-s3-signature-v4implementation"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-signature-v4implementation/"
description: "Net::Amazon::S3::Signature::V4Implementation – Implements the Amazon Web Services signature version 4, AWS4-HMAC-SHA256 (copy of Net::Amazon::Signature::V4)"
---

<p>Net::Amazon::S3::Signature::V4Implementation – Implements the Amazon Web Services signature version 4, AWS4-HMAC-SHA256 (copy of Net::Amazon::Signature::V4)</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>DESCRIPTION</h2>
<p>This package clones Net::Amazon::Signature::V4 0.19 adding support for signing URIs (GET request)</p>
<p>Until https://github.com/Grinnz/Net-Amazon-Signature-V4/pull/5 will be merged we have to maintain our clone.</p> <h2>Net::Amazon::Signature::S4 AUTHORS</h2>
<p>Tim Nordenfur, &quot;&lt;tim at gurka.se&gt;&quot;</p>
<p>Maintained by Dan Book, &quot;&lt;dbook at cpan.org&gt;&quot;</p> <h3>sign( $request )</h3>
<p>Signs a request with your credentials by appending the Authorization header. $request should be an HTTP::Request. The signed request is returned.</p> <h3>sign_uri( $uri, $expires_in?, $for_method? )</h3>
<p>Signs an uri with your credentials by appending the Authorization query parameters.</p>
<p>$expires_in integer value in range 1..604800 (1 second .. 7 days).</p>
<p>$expires_in default value is its maximum: 604800</p>
<p>$for_method HTTP method this uri should be signed for, default &quot;GET&quot;</p>
<p>The signed uri is returned.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
