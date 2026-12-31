---

title: "sitepods(1)"
name: "sitepods"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sitepods/"
description: "sitepods – print out the paths to the modules that this site added"
---

<p>sitepods – print out the paths to the modules that this site added</p> <h2>DESCRIPTION</h2>
<p>This program shows the paths to module pods that are in the <i>site_perl</i> directories.</p> <h2>EXAMPLES</h2>
<pre>    $ sitepods
    /usr/local/devperl/lib/site_perl/5.00554/i686-linux/XML/Parser/Expat.pm
    /usr/local/devperl/lib/site_perl/5.00554/i686-linux/XML/Parser.pm
</pre>
<p>You can also run this using alternate perl binaries, like so:</p>

<pre>    $ oldperl -S sitepods  
    ....
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-faqpods/">faqpods</a></b>(1), <b><a href="/docs/linux/man/1-modpods/">modpods</a></b>(1), <b><a href="/docs/linux/man/1-pods/">pods</a></b>(1), <b><a href="/docs/linux/man/1-podpath/">podpath</a></b>(1), and <b>stdpod</b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
