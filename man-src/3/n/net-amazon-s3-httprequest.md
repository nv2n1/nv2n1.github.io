---
title: "Net::Amazon::S3::HTTPRequest(3)"
name: "net-amazon-s3-httprequest"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-amazon-s3-httprequest/"
description: "Net::Amazon::S3::HTTPRequest – Create a signed HTTP::Request"
---

<p>Net::Amazon::S3::HTTPRequest – Create a signed HTTP::Request</p> <h2>VERSION</h2>
<p>version 0.992</p> <h2>SYNOPSIS</h2>
<pre><code>  my $http_request = Net::Amazon::S3::HTTPRequest-&gt;new(
    s3      =&gt; $self-&gt;s3,
    method  =&gt; 'PUT',
    path    =&gt; $self-&gt;bucket . '/',
    headers =&gt; $headers,
    content =&gt; $content,
  )-&gt;http_request;</code></pre><h2>DESCRIPTION</h2>
<p>This module creates an HTTP::Request object that is signed appropriately for Amazon S3.</p> <h2>METHODS</h2> <h3>http_request</h3>
<p>This method creates, signs and returns a HTTP::Request object.</p> <h3>query_string_authentication_uri</h3>
<p>This method creates, signs and returns a query string authentication URI.</p> <h2>AUTHOR</h2>
<p>Branislav Zahradník &lt;barney@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Amazon Digital Services, Leon Brocard, Brad Fitzpatrick, Pedro Figueiredo, Rusty Conover, Branislav Zahradník.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
