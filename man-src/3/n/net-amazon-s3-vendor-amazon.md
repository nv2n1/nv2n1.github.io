---
title: "Net::Amazon::S3::Vendor::Amazon(3)"
name: "net-amazon-s3-vendor-amazon"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-vendor-amazon/"
description: "Net::Amazon::S3::Vendor::Amazon – Amazon AWS specific behaviour"
---

<p>Net::Amazon::S3::Vendor::Amazon – Amazon AWS specific behaviour</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        my $s3 = Net::Amazon::S3-&gt;new (
                vendor =&gt; Net::Amazon::S3::Vendor::Amazon-&gt;new,
                ...
        );</code></pre><h2>DESCRIPTION</h2>
<p>Amazon AWS vendor specification.</p>
<p>Supports all Net::Amazon::S3::Vendor constructor parameters although usually there is no reason to change it :-)</p>
<p>Guess bucket region implementation uses bucket's HEAD region request.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
