---

title: "faqpods(1)"
name: "faqpods"
section: "1"
letter: "f"
url: "/docs/linux/man/1-faqpods/"
description: "faqpods – print out pod paths for the standard perl faqs"
---

<p>faqpods – print out pod paths for the standard perl faqs</p> <h2>DESCRIPTION</h2>
<p>This program uses your configuration's &quot;installprivlib&quot; directory to look up the full paths to those pod pages. Any files in that directory whose names start in &quot;perlfaq&quot; will be printed to the standard output, one per line. This is normally used in backticks to produce a list of filenames for other commands.</p> <h2>EXAMPLES</h2>
<pre>    $ podgrep typeglob `faqpods`
    ....
</pre>
<p>You can also run this using alternate perl binaries, like so:</p>

<pre>    $ podgrep -i thread `filsperl faqpods`
    ....
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-basepods/">basepods</a></b>(1), <b><a href="/docs/linux/man/1-modpods/">modpods</a></b>(1), <b><a href="/docs/linux/man/1-pods/">pods</a></b>(1), <b>sitepod</b>(1), <b><a href="/docs/linux/man/1-podpath/">podpath</a></b>(1), and <b>stdpod</b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
