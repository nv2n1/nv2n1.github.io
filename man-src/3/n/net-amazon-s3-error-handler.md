---
title: "Net::Amazon::S3::Error::Handler(3)"
name: "net-amazon-s3-error-handler"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-error-handler/"
description: "Net::Amazon::S3::Error::Handler – A base class for S3 response error handler"
---

<p>Net::Amazon::S3::Error::Handler – A base class for S3 response error handler</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>s3</dt> 
<dd>Instance of Net::Amazon::S3</dd>
</dl> <h2>METHODS</h2> <h3>handle_error ($response)</h3> <h3>handle_error ($response, $request)</h3>
<p>Method will receive instance of Net::Amazon::S3::Response sub-class.</p>
<p>Method should return false (or throw exception) in case of error, true otherwise.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
