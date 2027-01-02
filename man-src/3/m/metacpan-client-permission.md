---
title: "MetaCPAN::Client::Permission(3)"
name: "metacpan-client-permission"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-permission/"
description: "MetaCPAN::Client::Permission – A Permission data object"
---

<p>MetaCPAN::Client::Permission – A Permission data object</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $permission = $mcpan-&gt;permission('MooseX::Types');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN permission entity object.</p> <h2>ATTRIBUTES</h2> <h3>module_name</h3>
<p>Returns the name of the module.</p> <h3>owner</h3>
<p>The module owner (first-come permissions).</p> <h3>co_maintainers</h3>
<p>Other maintainers with permissions to this module.</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
