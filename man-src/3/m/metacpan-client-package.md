---
title: "MetaCPAN::Client::Package(3)"
name: "metacpan-client-package"
section: "3"
letter: "m"
url: "/docs/linux/man/3-metacpan-client-package/"
description: "MetaCPAN::Client::Package – A package data object (02packages.details entry)"
---

<p>MetaCPAN::Client::Package – A package data object (02packages.details entry)</p> <h2>VERSION</h2>
<p>version 2.044000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $package = $mcpan-&gt;package('MooseX::Types');</code></pre><h2>DESCRIPTION</h2>
<p>A MetaCPAN package (02packages.details) entity object.</p> <h2>ATTRIBUTES</h2> <h3>module_name</h3>
<p>Returns the name of the module.</p> <h3>file</h3>
<p>The file path in CPAN for the module (latest release)</p> <h3>distribution</h3>
<p>The distribution in which the module exist</p> <h3>version</h3>
<p>The (latest) version of the module</p> <h3>dist_version</h3>
<p>The (latest) version of the distribution</p> <h3>author</h3>
<p>The pauseid of the release author</p> <h2>AUTHORS</h2>
<ul> <li>Sawyer X &lt;xsawyerx@cpan.org&gt;</li> <li>Mickey Nasriachi &lt;mickey@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Sawyer X.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
