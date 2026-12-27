---
title: "CPAN::Nox(3)"
name: "cpan-nox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-nox/"
description: "CPAN::Nox – Wrapper around CPAN.pm without using any XS module"
---

<p>CPAN::Nox – Wrapper around CPAN.pm without using any XS module</p> <h2>SYNOPSIS</h2>
<p>Interactive mode:</p><pre><code>  perl -MCPAN::Nox -e shell;</code></pre><h2>DESCRIPTION</h2>
<p>This package has the same functionality as CPAN.pm, but tries to prevent the usage of compiled extensions during its own execution. Its primary purpose is a rescue in case you upgraded perl and broke binary compatibility somehow.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>CPAN</p>
