---
title: "ExtUtils::Miniperl(3)"
name: "extutils-miniperl"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-miniperl/"
description: "ExtUtils::Miniperl – write the C code for miniperlmain.c and perlmain.c"
---

<p>ExtUtils::Miniperl – write the C code for miniperlmain.c and perlmain.c</p> <h2>SYNOPSIS</h2>
<pre><code>    use ExtUtils::Miniperl;
    writemain(@directories);
    # or
    writemain($fh, @directories);
    # or
    writemain(\$filename, @directories);</code></pre><h2>DESCRIPTION</h2>
<p>writemain() takes an argument list of zero or more directories containing archive libraries that relate to perl modules and should be linked into a new perl binary. It writes a corresponding <i>miniperlmain.c</i> or <i>perlmain.c</i> file that is a plain C file containing all the bootstrap code to make the modules associated with the libraries available from within perl. If the first argument to writemain() is a reference to a scalar it is used as the filename to open for output. Any other reference is used as the filehandle to write to. Otherwise output defaults to &quot;STDOUT&quot;.</p>
<p>The typical usage is from within perl's own Makefile (to build <i>perlmain.c</i>) or from <i>regen/miniperlmain.pl</i> (to build miniperlmain.c). So under normal circumstances you won't have to deal with this module directly.</p> <h2>SEE ALSO</h2>
<p>ExtUtils::MakeMaker</p>
