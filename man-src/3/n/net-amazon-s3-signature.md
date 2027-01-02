---
title: "Net::Amazon::S3::Signature(3)"
name: "net-amazon-s3-signature"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-signature/"
description: "Net::Amazon::S3::Signature – S3 Signature implementation base class"
---

<p>Net::Amazon::S3::Signature – S3 Signature implementation base class</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>METHODS</h2> <h3>new</h3>
<p>Signature class should accept HTTPRequest instance and determine every required parameter via this instance</p> <h3>sign_request( $request )</h3>
<p>Signature class should return authenticated request based on given parameter. Parameter can be modified.</p> <h3>sign_uri( $request, $expires_at?, $method? )</h3>
<p>Signature class should return authenticated uri based on given request.</p>
<p>$expires_at is expiration time in seconds (epoch). Default and maximal allowed value may depend on signature version.</p>
<p>Default request date is current time. Signature class should accept provided &quot;X-Amz-Date&quot; header instead (if signing request) or query parameter (if signing uri)</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
