---
title: "MetaCPAN::Client::Module(3)"
name: "metacpan-client-module"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-module/"
description: "MetaCPAN::Client::Module – A Module data object"
---

<p>MetaCPAN::Client::Module – A Module data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $module = MetaCPAN::Client-&gt;new-&gt;module('Moo');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN module entity object.</p>
<p>This is currently the exact same as MetaCPAN::Client::File.</p> <h2>ATTRIBUTES</h2>
<p>Whatever MetaCPAN::Client::File has.</p> <h2>METHODS</h2> <h3>metacpan_url</h3>
<p>Returns a link to the module page on MetaCPAN.</p> <h3>package</h3>
<p>Returns an MetaCPAN::Client::Package object for the module.</p> <h3>permission</h3>
<p>Returns an MetaCPAN::Client::Permission object for the module.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
