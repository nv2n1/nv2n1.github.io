---

title: "cpansign(1)"
name: "cpansign"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpansign/"
description: "cpansign – CPAN signature management utility"
---

<p>cpansign</p> <h2>VERSION</h2>
<p>version 0.96</p> <h2>SYNOPSIS</h2>
<pre><code>    % cpansign              # verify an existing SIGNATURE, or
                            # make a new one if none exists
    % cpansign file.par     # verify or sign a PAR file
    % cpansign sign         # make signature; overwrites existing one
    % cpansign -s           # same thing
    % cpansign verify       # verify a signature
    % cpansign -v           # same thing
    % cpansign -v --skip    # ignore files in MANIFEST.SKIP
    % cpansign help         # display this documentation
    % cpansign -h           # same thing</code></pre><h2>DESCRIPTION</h2>
<p>This utility lets you create and verify SIGNATURE files.</p> <h2>NAME</h2>
<p>cpansign - CPAN signature management utility</p> <h2>SEE ALSO</h2>
<p>Module::Signature</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p> <h2>LICENSE</h2>
<p>This work is under the <b>CC0 1.0 Universal</b> license.</p>
<p>To the extent possible under law, 唐鳳 has waived all copyright and related or neighboring rights to Module-Signature.</p>
<p>This work is published from Taiwan.</p>
<p>&lt;http://creativecommons.org/publicdomain/zero/1.0&gt;</p> <h2>AUTHOR</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by waved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
