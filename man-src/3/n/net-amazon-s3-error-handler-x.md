---
title: "Net::Amazon::S3::Error::Handler::X(3)"
name: "net-amazon-s3-error-handler-x"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-error-handler-x/"
description: "Net::Amazon::S3::Error::Handler::X – Throw error specific exception"
---

<p>Net::Amazon::S3::Error::Handler::X – Throw error specific exception</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>DESCRIPTION</h2>
<p>Raise error specific exception.</p> <h3>S3 error</h3>
<p>For S3 errors exception it raises is instance of &quot;Net::Amazon::S3::X::error-code&quot;. AWS error code list can be found at &lt;https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#ErrorCodeList&gt;</p>

<pre>        my $s3 = Net::Amazon::S3-&gt;new (
                error_handler_class =&gt; 'Net::Amazon::S3::Error::Handler::X',
                ...
        );
        eval { do s3 operation; 1 } or do {
                say 'access denied'
                        if $@-&gt;$Safe::Isa::_isa ('Net::Amazon::S3::X::AccessDenied');
                ...
        };
</pre> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
