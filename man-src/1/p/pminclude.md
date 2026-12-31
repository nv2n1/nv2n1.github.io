---

title: "pminclude(1)"
name: "pminclude"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pminclude/"
description: "pminclude – show the include path for modules (@INC)"
---

<p>pminclude – show the include path for modules (@INC)</p> <h2>DESCRIPTION</h2>
<p>This is mostly here for people too lazy to type:</p>

<pre>    $ perl -V | tail
</pre> <h2>EXAMPLES</h2>
<pre>    $ pminclude
    /etc/perl
    /usr/local/lib/perl/5.14.2
    /usr/local/share/perl/5.14.2
    /usr/lib/perl5
    /usr/share/perl5
    /usr/lib/perl/5.14
    /usr/share/perl/5.14
    /usr/local/lib/site_perl
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmls/">pmls</a></b>(1), <b><a href="/docs/linux/man/1-pmpath/">pmpath</a></b>(1)</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 2013-2014 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
