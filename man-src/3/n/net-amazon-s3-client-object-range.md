---
title: "Net::Amazon::S3::Client::Object::Range(3)"
name: "net-amazon-s3-client-object-range"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-client-object-range/"
description: "Net::Amazon::S3::Client::Object::Range – Object extension allowing to fetch part of an object"
---

<p>Net::Amazon::S3::Client::Object::Range – Object extension allowing to fetch part of an object</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>        my $value = $object-&gt;range ("bytes=1024-10240")-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>Simple implementation dowloads, see use-byte-range-fetches &lt;https://docs.aws.amazon.com/whitepapers/latest/s3-optimizing-performance-best-practices/use-byte-range-fetches.html&gt;.</p> <h2>METHODS</h2>
<p>Provides same get methods as Net::Amazon::S3::Client::Object</p>
<dl> 
<dt>get</dt> 
 
<dt>get_decoded</dt> 
 
<dt>get_callback</dt> 
 
<dt>get_filename</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Net::Amazon::S3::Client::Object</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt; - since v0.99</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is a part of Net::Amazon::S3 distribution.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
