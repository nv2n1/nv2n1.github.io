---

title: "podtoc(1)"
name: "podtoc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podtoc/"
description: "podtoc – show outline of pods"
---

<p>podtoc – show outline of pods</p> <h2>DESCRIPTION</h2>
<p>This program shows the structure of one or more pod documents.</p> <h2>EXAMPLES</h2>
<pre>    $ podtoc `pmpath CGI`
     NAME
     SYNOPSIS
     ABSTRACT
     DESCRIPTION
         PROGRAMMING STYLE
         CALLING CGI.PM ROUTINES
         *  1. Use another name for the argument, if one is available.  For
            example, -value is an alias for -values.
         *  2. Change the capitalization, e.g. -Values
    (etc)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pod2man/">pod2man</a></b>(1), <b><a href="/docs/linux/man/1-perlpod/">perlpod</a></b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
