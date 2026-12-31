---

title: "pmcat(1)"
name: "pmcat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmcat/"
description: "pmcat – page through a module file"
---

<p>pmcat – page through a module file</p> <h2>DESCRIPTION</h2>
<p>Given a module name, figure out the path name and send that to the user's pager.</p>

<pre>    $ pmcat CGI
</pre>
<p>This works also on alternate installed versions of Perl:</p>

<pre>    $ oldperl -S pmcat strict
    $ filsperl -S pmcat Threads
</pre>
<p>This command is mostly here for people too lazy to type</p>

<pre>    $ more `pmpath CGI`
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmpath/">pmpath</a></b>(1)</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
