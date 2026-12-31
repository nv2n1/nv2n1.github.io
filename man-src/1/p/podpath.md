---

title: "podpath(1)"
name: "podpath"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podpath/"
description: "podpath – print the path to the Pod"
---

<p>podpath – print the path to the Pod</p> <h2>DESCRIPTION</h2>
<p>podpath prints the path to the Pod. podpath calls stdpods underneath if the Pod name includes 'perl'. Otherwise, it searches down @INC, printing the '.pod' filename if there is a separate Pod file, otherwise printing the 'pm' filename. This accommodates systems where the Pod lives in a separate file from the module file.</p> <h2>EXAMPLES</h2>
<pre>    $ podpath Cwd
    /usr/local/devperl/lib/5.00554/Cwd.pm
</pre>
<p>It works with alternate installations, too:</p>

<pre>    $ devperl -S podpath perlfunc
    /usr/local/devperl/lib/5.00554/pod/perlfunc.pod
    $ oldperl -S podpath IO::Handle
    /usr/lib/perl5/i386-linux/5.00404/IO/Handle.pm
    $ filsperl -S podpath Thread
    /usr/local/filsperl/lib/5.00554/i686-linux-thread/Thread.pm
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stdpods/">stdpods</a></b>(1), <b><a href="/docs/linux/man/1-pmpath/">pmpath</a></b>(1), <b><a href="/docs/linux/man/1-perlmodlib/">perlmodlib</a></b>(1).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
