---
title: "Carton::Doc::Exec(3)"
name: "carton-doc-exec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-carton-doc-exec/"
description: "Carton::Doc::Exec – execute your script in a carton local environment"
---

<p>Carton::Doc::Exec – execute your script in a carton local environment</p> <h2>SYNOPSIS</h2>
<pre><code>  carton exec perl myscript.pl</code></pre><h2>DESCRIPTION</h2>
<p>This command allows you to run your script in an isolated carton local environment, which means the perl 5 library path @INC are the only ones from perl's core library path, carton's library path (i.e. &quot;local/lib/perl5&quot;) and the current directory.</p>
<p>This is useful to make sure your scripts and application use the exact same versions of the modules in your library path, and are not using any of the modules you accidentally installed into your system perl or perlbrew's site library path.</p>
