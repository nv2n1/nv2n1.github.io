---

title: "podlint(1)"
name: "podlint"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podlint/"
description: "podlint – check POD for correctness using Pod::POM"
---

<p>podlint – check POD for correctness using Pod::POM</p> <h2>SYNOPSIS</h2>
<pre><code>    podlint MyFile.pm</code></pre><h2>DESCRIPTION</h2>
<p>This script uses Pod::POM to parse a Pod document with full warnings enabled, effectively acting as a syntax and structure checker.</p>
<p>The -f option can be specified to have the parsed Pod Object Model printed to STDOUT with any markup errors fixed. Note there are some critical parse errors that can't be handled and fixed by the parser and in this case the script will terminate reporting the error.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@kfs.org&gt;</p> <h2>VERSION</h2>
<p>This is version 0.2 of podlint.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000, 2001 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>For further information please see Pod::POM.</p>
