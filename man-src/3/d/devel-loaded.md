---
title: "Devel::Loaded(3)"
name: "devel-loaded"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-loaded/"
description: "Devel::Loaded – Post-execution dump of loaded modules"
---

<p>Devel::Loaded – Post-execution dump of loaded modules</p> <h2>SYNOPSIS</h2>
<pre><code>    perl -MDevel::Loaded programname 2&gt;/dev/null</code></pre><h2>DESCRIPTION</h2>
<p>The Devel::Loaded module installs an at-exit handler to generate a dump of all the module files used by a Perl program. If used in conjunction with a <i>perl -c</i>, you find those files loaded in at compile time with &quot;use&quot;. If you are willing to wait until after the program runs, you can get them all.</p> <h2>EXAMPLES</h2>
<p>This is compile-time only:</p>

<pre>    $ perl -MDevel::Loaded perldoc 2&gt;/dev/null
    /usr/local/devperl/lib/5.00554/Exporter.pm
    /usr/local/devperl/lib/5.00554/strict.pm
    /usr/local/devperl/lib/5.00554/vars.pm
    /usr/local/devperl/lib/5.00554/i686-linux/Config.pm
    /usr/local/devperl/lib/5.00554/Getopt/Std.pm
</pre>
<p>This will also catch run-time loads:</p>

<pre>    #!/usr/bin/perl
    use Devel::Loaded;
    ...
</pre> <h2>SEE ALSO</h2>
<p>The <i>plxload</i> and the <i>pmload</i> programs, which use this technique.</p>
<p>Neil Bowers has written a review &lt;http://neilb.org/reviews/dependencies.html&gt; of Perl modules for getting dependency information (26 of them at the time of writing).</p> <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
