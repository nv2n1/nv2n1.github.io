---
title: "mrest-cli(1)"
name: "mrest-cli"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mrest-cli/"
description: "mrest-cli – Web::MREST demo/testing command-line client"
---

<p>mrest-cli – Web::MREST demo/testing command-line client</p> <h2>SYNOPSIS</h2>
<pre><code>    $ mrest-cli -h
    --help      -h      Get help
    --sitedir   -s      Specify sitedir (defaults to none)
    $ mrest-cli
    Web::MREST&gt; get bugreport
    DISPATCH_BUGREPORT (OK) See payload for bug reporting instructions
    HTTP status: 200 OK
    Non-suppressed headers: {
      'X-Web-Machine-Trace' =&gt; 'b13,b12,b11,b10,b9,b8,b7,b6,b5,b4,b3,c3,c4,d4,e5,f6,g7,g8,h10,i12,l13,m16,n16,o16,o18,o18b'
    }
    Response: {
      'report_bugs_to' =&gt; 'bug-App-MREST@rt.cpan.org'
    }</code></pre><h2>DESCRIPTION</h2>
<p>This is the Web::MREST demo/testing command line interface (CLI). It enables the user to generate HTTP requests (GET, PUT, POST, DELETE) to the REST server and view the server's responses. Each REST resource has a documented CLI syntax that can be viewed by querying the REST server -- e.g., via a web browser.</p>
<p>For more information, see &lt;http://metacpan.org/pod/Web::MREST&gt;.</p>
