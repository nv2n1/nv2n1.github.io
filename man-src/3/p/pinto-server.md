---
title: "Pinto::Server(3)"
name: "pinto-server"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-server/"
description: "Pinto::Server – Web interface to a Pinto repository"
---

<p>Pinto::Server – Web interface to a Pinto repository</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>ATTRIBUTES</h2> <h3>root</h3>
<p>The path to the root directory of your Pinto repository. The repository must already exist at this location. This attribute is required.</p> <h3>auth</h3>
<p>The hashref of authentication options, if authentication is to be used within the server. One of the options must be 'backend', to specify which Authen::Simple:: class to use; the other key/value pairs will be passed as-is to the Authen::Simple class.</p> <h3>router</h3>
<p>An object that does the Pinto::Server::Handler role. This object will do the work of processing the request and returning a response.</p> <h3>default_port</h3>
<p>Returns the default port number that the server will listen on. This is a class attribute.</p> <h2>METHODS</h2> <h3><b>to_app()</b></h3>
<p>Returns the application as a subroutine reference.</p> <h3>call( $env )</h3>
<p>Invokes the application with the specified environment. Returns a PSGI-compatible response.</p>
<p>There is nothing to see here.</p>
<p>Look at pintod if you want to start the server.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
