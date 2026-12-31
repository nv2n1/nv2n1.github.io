---

title: "pmpath(1)"
name: "pmpath"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmpath/"
description: "pmpath – show full path to a perl module"
---

<p>pmpath – show full path to a perl module</p> <h2>SYNOPSIS</h2>
<pre><code>pmpath module ...</code></pre><h2>DESCRIPTION</h2>
<p>For each module name given as an argument, produces its full path on the standard output, one per line.</p> <h2>EXAMPLES</h2>
<pre>    $ pmpath CGI
    /usr/local/devperl/lib/5.00554/CGI.pm
    $ filsperl -S pmpath IO::Socket CGI::Carp
    /usr/local/filsperl/lib/5.00554/i686-linux-thread/IO/Socket.pm
    /usr/local/filsperl/lib/5.00554/CGI/Carp.pm
    $ oldperl -S pmpath CGI CGI::Imagemap
    /usr/lib/perl5/CGI.pm
    /usr/lib/perl5/site_perl/CGI/Imagemap.pm
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmdesc/">pmdesc</a></b>(1), <b><a href="/docs/linux/man/1-pmvers/">pmvers</a></b>(1), <b><a href="/docs/linux/man/1-pmcat/">pmcat</a></b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
