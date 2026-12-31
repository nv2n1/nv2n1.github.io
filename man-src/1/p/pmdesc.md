---

title: "pmdesc(1)"
name: "pmdesc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmdesc/"
description: "pmdesc – print out version and whatis description of perl modules"
---

<p>pmdesc – print out version and whatis description of perl modules</p> <h2>DESCRIPTION</h2>
<p>Given one or more module names, show the version number (if known) and the 'whatis' line, that is, the NAME section's description, typically used for generation of whatis databases.</p> <h2>EXAMPLES</h2>
<pre>    $ pmdesc IO::Socket
    IO::Socket (1.25) - Object interface to socket communications
    $ oldperl pmdesc IO::Socket
    IO::Socket (1.1603) - Object interface to socket communications
    $ pmdesc `pminst -s | perl -lane 'print $F[1] if $F[0] =~ /site/'`
    XML::Parser::Expat (2.19) - Lowlevel access to James Clark's expat XML parser
    XML::Parser (2.19) - A perl module for parsing XML documents
</pre> <h2>RESTRICTIONS</h2>
<p>This only works on modules. It should also work on filenames, but then it's a bit tricky finding out the package to call the VERSION method on.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdesc/">pmdesc</a></b>(1) <b><a href="/docs/linux/man/1-pminst/">pminst</a></b>(1) <b><a href="/docs/linux/man/1-pmpath/">pmpath</a></b>(1) <b><a href="/docs/linux/man/1-pmvers/">pmvers</a></b>(1)</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
