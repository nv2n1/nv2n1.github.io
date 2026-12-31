---

title: "pmfunc(1)"
name: "pmfunc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmfunc/"
description: "pmfunc – cat out a function from a module"
---

<p>pmfunc – cat out a function from a module</p> <h2>DESCRIPTION</h2>
<p>Given a fully-qualified function, this program opens up the file and attempts to display the source for that function.</p> <h2>EXAMPLES</h2>
<pre>    $ pmfunc Cwd::_perl_getcwd
    sub _perl_getcwd
    {
        abs_path('.');
    }
</pre> <h2>RESTRICTIONS</h2>
<p>Only subroutines that are defined in the normal fashion are seen, since a simple pattern-match is what does the extraction. Those loaded other ways, such as via AUTOLOAD, typeglob aliasing, or in an &quot;eval&quot;, will all necessarily be missed.</p>
<p>This is mostly here for people who are too lazy to type</p>

<pre>    sed '/^sub getcwd/,/}/p' `pmpath Cwd`
or
    perl -ne 'print if /^sub\s+getcwd\b/ .. /}/' `pmpath Cwd`
</pre>   <h2>AUTHORS and COPYRIGHTS</h2>
<p>Copyright (C) 1999 Tom Christiansen.</p>
<p>Copyright (C) 2006-2014, 2018 Mark Leighton Fisher.</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and/or modify it under the terms of either: (a) the GNU General Public License as published by the Free Software Foundation; either version 1, or (at your option) any later version, or (b) the Perl &quot;Artistic License&quot;. (This is the Perl 5 licensing scheme.)</p>
<p>Please note this is a change from the original pmtools-1.00 (still available on CPAN), as pmtools-1.00 were licensed only under the Perl &quot;Artistic License&quot;.</p>
