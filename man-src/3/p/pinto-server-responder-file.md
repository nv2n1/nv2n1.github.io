---
title: "Pinto::Server::Responder::File(3)"
name: "pinto-server-responder-file"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-server-responder-file/"
description: "Pinto::Server::Responder::File – Responder for static files"
---

<p>Pinto::Server::Responder::File – Responder for static files</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>METHODS</h2> <h3>should_not_cache($file)</h3>
<p>Returns true if the file should not be cached, and therefore the Cache-Control header should be set to 'no-cache' in the response. Currently, only the index files should not be cached.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
