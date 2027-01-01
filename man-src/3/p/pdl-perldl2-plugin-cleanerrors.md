---
title: "PDL::Perldl2::Plugin::CleanErrors(3)"
name: "pdl-perldl2-plugin-cleanerrors"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-perldl2-plugin-cleanerrors/"
description: "PDL::Perldl2::Plugin::CleanErrors – filter out Moose cruft"
---

<p>PDL::Perldl2::Plugin::CleanErrors – filter out Moose cruft</p> <h2>DESCRIPTION</h2>
<p>Runtime errors in pdl2 are extremely verbose since they include the entire call chain from the start of the interactive Devel::REPL shell, through the Moose and Class::MOP stuff and including Lexical::Persistence as well. This plugin, which is loaded by default, strips out the non-PDL stuff to make the error messages much more concise.</p> <h2>SEE ALSO</h2>
<p>&quot;Devel::REPL&quot;</p> <h2>AUTHOR</h2>
<p>Chris Marshall, &quot;&lt;chm at cpan dot org&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011 by Christopher Marshall</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
