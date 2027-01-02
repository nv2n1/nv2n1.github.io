---
title: "Pinto::Server::Responder(3)"
name: "pinto-server-responder"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-server-responder/"
description: "Pinto::Server::Responder – Base class for responders"
---

<p>Pinto::Server::Responder – Base class for responders</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>METHODS</h2> <h3>respond( $request )</h3>
<p>Given a Plack::Request, responds with the appropriate PSGI-compatible response. This is an abstract method. It is your job to implement it in a concrete subclass.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
