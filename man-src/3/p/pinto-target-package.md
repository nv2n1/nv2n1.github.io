---
title: "Pinto::Target::Package(3)"
name: "pinto-target-package"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pinto-target-package/"
description: "Pinto::Target::Package – Specifies a package by name and version"
---

<p>Pinto::Target::Package – Specifies a package by name and version</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>METHODS</h2> <h3>is_core</h3> <h3>is_core(in =&gt; $version)</h3>
<p>Returns true if this Target is satisfied by the perl core as-of a particular version. If the version is not specified, it defaults to whatever version you are using now.</p> <h3><b>is_perl()</b></h3>
<p>Returns true if this Target is a perl version of perl itself.</p> <h3>is_satisfied_by($version)</h3>
<p>Returns true if this Target is satisfied by version $version of the package.</p> <h3><b>to_string()</b></h3>
<p>Serializes this Target to its string form. This method is called whenever the Target is evaluated in string context.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@stratopan.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Jeffrey Ryan Thalhammer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
