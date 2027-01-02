---
title: "Net::Amazon::S3::Vendor(3)"
name: "net-amazon-s3-vendor"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-vendor/"
description: "Net::Amazon::S3::Vendor – Base class for vendor specific behaviour"
---

<p>Net::Amazon::S3::Vendor – Base class for vendor specific behaviour</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        # use it with Amazon AWS
        my $s3 = Net::Amazon::S3-&gt;new (
                vendor =&gt; Net::Amazon::S3::Vendor::Amazon-&gt;new,
                ...,
        );
        # or build your own vendor description
        my $vendor = Net::Amazon::S3::Vendor::Generic-&gt;new (
                host                 =&gt; 'my.s3.service',
                use_https            =&gt; 1,
                use_virtual_host     =&gt; 1,
                authorization_method =&gt; 'Net::Amazon::S3::Signature::V2',
        );
        # or
        my $vendor = Net::Amazon::S3::Vendor::Generic-&gt;new (
                host                 =&gt; 'my.s3.service',
                use_https            =&gt; 1,
                use_virtual_host     =&gt; 1,
                authorization_method =&gt; 'Net::Amazon::S3::Signature::V4',
                default_region       =&gt; '...',
        );
        # and construct your s3 connection
        my $s3 = Net::Amazon::S3-&gt;new (
                vendor =&gt; $vendor,
                ...
        );</code></pre><h2>DESCRIPTION</h2>
<p>S3 protocol is used not only by Amazon AWS but by many other object-storage services. They provide same API, but it's just there's a little difference.</p>
<p>Examples?</p>
<p>Allright, you can upload file but other provider does not support multipart uploads.</p>
<p>Or although some providers support Signature V4 they may not support HEAD bucket request to fetch it automatically.</p> <h3>Properties</h3>
<p><i>host</i></p>
<p>Required, where service is located.</p>
<p>Available here so one can move its parameters into its own vendor class.</p>
<p><i>authorization_method</i></p>
<p>Default: Net::Amazon::S3::Signature::V2</p>
<p>Signature class used to authorize requests.</p>
<p><i>use_https</i></p>
<p>Default: true.</p>
<p>Whether to use HTTPS or not.</p>
<p><i>use_virtual_host</i></p>
<p>Default: whatever &quot;authorization_method&quot; enforces</p>
<p>Whether to use path or virtual host access style. Path style uses single host with bucket contained in uri path whereas virtual host style use bucket specific virtual hosts.</p>
<p><i>default_region</i></p>
<p>Default: undef</p>
<p>Value that &quot;guess_bucket_region&quot; will return.</p>
<p>Use when your provider doesn't support HEAD region request but uses Signature V4 authorization method.</p> <h3>Methods</h3>
<p><i>guess_bucket_region ($bucket)</i></p>
<p>Returns bucket's region</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
