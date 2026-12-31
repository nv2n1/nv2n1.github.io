---

title: "pman(1)"
name: "pman"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pman/"
description: "pman – show a module's man page"
---

<p>pman – show a module's man page</p> <h2>DESCRIPTION</h2>
<p>Send a module's pod through pod2text and your pager.</p>
<p>This is mostly here for people too lazy to type</p>

<pre>    $ pod2text `pmpath CGI` | $PAGER
</pre> <h2>EXAMPLES</h2>
<pre>    $ pman CGI
    $ pman Curses
</pre>
<p>Or running under different versions of Perl:</p>

<pre>    $ oldperl -S pman CGI
    $ filsperl -S pman Threads
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pod2text/">pod2text</a></b>(1), <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1), <b><a href="/docs/linux/man/1-pod2man/">pod2man</a></b>(1), <b><a href="/docs/linux/man/1-pod2html/">pod2html</a></b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
