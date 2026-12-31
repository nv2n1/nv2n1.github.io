---

title: "podgrep(1)"
name: "podgrep"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podgrep/"
description: "podgrep – grep in pod sections only"
---

<p>podgrep – grep in pod sections only</p> <h2>SYNOPSIS</h2>
<pre><code>podgrep [-i] [-p] [-f] [-h] pattern [ files ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This program searches each paragraph in a pod document and prints each paragraph that matches the supplied pattern. This pod may be mixed with program code, such as in a module.</p>
<p>Options are:</p>
<dl> 
<dt>-i</dt> 
<dd>means case insensitive match</dd> 
<dt>-p</dt> 
<dd>means page output though the user's pager. The pager will be primed with an argument to search for the string. This highlights the result.</dd> 
<dt>-f</dt> 
<dd>means format output though the <i>pod2text</i> program.</dd> 
<dt>-h</dt> 
<dd>means check for matches in pod &quot;=head&quot; and &quot;=item&quot; headers alone, and to keep printing podagraphs until the next header is found.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    $ podgrep mail `pmpath CGI`
    (prints out podagraphs from the CGI.pm manpage that mention mail)
    $ podgrep -i destructor `sitepods`
    (prints out podagraphs that mention destructors in the 
     site-installed pods)
    $ podgrep -i 'type.?glob' `stdpods`
    (prints out podagraphs that mention typeglob in the
     standard pods)
    $ podgrep -hpfi &quot;lock&quot; `faqpods`
    (prints out all podagraphs with &quot;lock&quot; in the headers
    case-insensitively, then formats these with pod2text, then
    shows them in the pager with matches high-lighted)
    $ podgrep -fh seek `podpath perlfunc`
    (prints out and formats podagraphs from the standard perlfunc manpage
    whose headers or items contain &quot;seek&quot;.)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-faqpods/">faqpods</a></b>(1), <b><a href="/docs/linux/man/1-pfcat/">pfcat</a></b>(1), <b><a href="/docs/linux/man/1-pmpath/">pmpath</a></b>(1), <b><a href="/docs/linux/man/1-pod2text/">pod2text</a></b>(1), <b><a href="/docs/linux/man/1-podpath/">podpath</a></b>(1), <b><a href="/docs/linux/man/1-sitepods/">sitepods</a></b>(1), <b><a href="/docs/linux/man/1-stdpods/">stdpods</a></b>(1), and <b>tcgrep</b>(1).</p> <h2>NOTE</h2>
<p>For a pager, the author likes these environment settings (in the login startup, of course):</p>

<pre>    $ENV{PAGER} = &quot;less&quot;;
    $ENV{LESS}  = &quot;MQeicsnf&quot;;
</pre> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
