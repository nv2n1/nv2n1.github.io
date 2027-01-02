---
title: "HTTP::Tiny::Multipart(3)"
name: "http-tiny-multipart"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-tiny-multipart/"
description: "HTTP::Tiny::Multipart – Add post_multipart to HTTP::Tiny"
---

<p>HTTP::Tiny::Multipart – Add post_multipart to HTTP::Tiny</p> <h2>VERSION</h2>
<p>version 0.08</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Tiny;
    use HTTP::Tiny::Multipart;
  
    my $http = HTTP::Tiny-&gt;new;
  
    my $content = "This is a test";
  
    my $response = $http-&gt;post_multipart( 'http://localhost:3000/', { 
        file =&gt; {
            filename =&gt; 'test.txt',
            content  =&gt; $content,
        }
    } );</code></pre><p>creates this request</p><pre><code>  POST / HTTP/1.1
  Content-Length: 104
  User-Agent: HTTP-Tiny/0.025
  Content-Type: multipart/form-data; boundary=go7DX
  Connection: close
  Host: localhost:3000
  
  --go7DX
  Content-Disposition: form-data; name="file"; filename="test.txt"
  
  This is a test
  --go7DX--</code></pre><p>And</p><pre><code>    use HTTP::Tiny;
    use HTTP::Tiny::Multipart;
  
    my $http = HTTP::Tiny-&gt;new;
  
    my $content = "This is a test";
  
    my $response = $http-&gt;post_multipart( 'http://localhost:3000/', { 
        file =&gt; {
            filename =&gt; 'test.txt',
            content  =&gt; $content,
            content_type  =&gt; 'text/plain',
        },
        testfield =&gt; 'test'
    } );</code></pre><p>creates</p><pre><code>  POST / HTTP/1.1
  Content-Length: 104
  User-Agent: HTTP-Tiny/0.025
  Content-Type: multipart/form-data; boundary=go7DX
  Connection: close
  Host: localhost:3000
  
  --go7DX
  Content-Disposition: form-data; name="file"; filename="test.txt"
  Content-Type: text/plain
  
  This is a test
  --go7DX
  Content-Disposition: form-data; name="testfield"
  
  test
  --go7DX--</code></pre><h2>CONTRIBUTORS</h2>
<ul> <li>Stephen Thirlwall</li> <li>Markvy</li> <li>Infinoid</li> <li>Mohammad S Anwar</li>
</ul> <h2>AUTHOR</h2>
<p>Renee Baecker &lt;reneeb@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2018 by Renee Baecker.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
