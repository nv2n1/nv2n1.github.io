---

title: "basepods(1)"
name: "basepods"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basepods/"
description: "basepods – print out pod paths for the standard perl manpages"
---

<p>basepods – print out pod paths for the standard perl manpages</p> <h2>DESCRIPTION</h2>
<p>This program uses your configuration's &quot;installprivlib&quot; directory to look up the full paths to those pod pages. Any files in that directory whose names end in &quot;.pod&quot; will be printed to the standard output, one per line. This is normally used in backticks to produce a list of filenames for other commands.</p> <h2>EXAMPLES</h2>
<pre>    $ podgrep typeglob `basepods`
    $ basepods | grep delt
    /usr/local/devperl/lib/5.00554/pod/perl5004delta.pod
    /usr/local/devperl/lib/5.00554/pod/perl5005delta.pod
    /usr/local/devperl/lib/5.00554/pod/perldelta.pod
</pre>
<p>You can also run this using alternate perl binaries, like so:</p>

<pre>    $ oldperl -S basepods | grep delt
    /usr/lib/perl5/pod/perldelta.pod
    $ podgrep -i thread `filsperl basepods | grep delt`
    ....
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-faqpods/">faqpods</a></b>(1), <b><a href="/docs/linux/man/1-modpods/">modpods</a></b>(1), <b><a href="/docs/linux/man/1-pods/">pods</a></b>(1), <b>sitepod</b>(1), <b><a href="/docs/linux/man/1-podpath/">podpath</a></b>(1), and <b>stdpod</b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen. Copyright (C) 2006-2014 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
