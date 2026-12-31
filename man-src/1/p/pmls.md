---

title: "pmls(1)"
name: "pmls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmls/"
description: "pmls – long list the module path"
---

<p>pmls – long list the module path</p> <h2>DESCRIPTION</h2>
<p>This is mostly here for people too lazy to type</p>

<pre>    $ ls -l `pmpath CGI`
</pre> <h2>EXAMPLES</h2>
<pre>    $ pmls CGI
    -r--r--r--   1 root     root       190901 Dec  6 03:19
                /usr/local/devperl/lib/5.00554/CGI.pm
    $ oldperl -S pmls CGI
    -r--r--r--   1 root     root       186637 Sep 10 00:18 
                /usr/lib/perl5/CGI.pm
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmpath/">pmpath</a></b>(1)</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
