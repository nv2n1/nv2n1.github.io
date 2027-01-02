---
title: "POE::Component::Resolver::Sidecar(3)"
name: "poe-component-resolver-sidecar"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-resolver-sidecar/"
description: "POE::Component::Resolver::Sidecar – delegate subprocess to call getaddrinfo()"
---

<p>POE::Component::Resolver::Sidecar – delegate subprocess to call getaddrinfo()</p> <h2>VERSION</h2>
<p>version 0.921</p> <h2>SYNOPSIS</h2>
<pre><code>Used internally by POE::Component::Resolver.</code></pre><h2>DESCRIPTION</h2>
<p>POE::Component::Resolver creates subprocesses to call <b>getaddrinfo()</b> so that the main program doesn't block during that time.</p>
<p>The actual <b>getaddrinfo()</b> calling code is abstracted into this module so it can be run in a separate executable program. This reduces the memory footprint of forking the entire main process for just <b>getaddrinfo()</b>.</p>
<p>It's a strong, useful pattern that other POE::Components have implemented before. POE::Quickie does it generically. POE::Component::SimpleDBI and POE::Component::EasyDBI do it so their DBI subprocesses are relatively lightweight.</p> <h3>main</h3>
<p>The main code to read POE::Component::Resolver requests from STDIN and write <b>getaddrinfo()</b> responses to STDOUT.</p> <h2>SEE ALSO</h2>
<p>POE::Component::Generic is one generic implementation of this pattern.</p>
<p>POE::Quickie is another generic implementation of this pattern.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>LICENSE</h2>
<p>Except where otherwise noted, this distribution is Copyright 2011 by Rocco Caputo. All rights reserved. This distribution is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p>
