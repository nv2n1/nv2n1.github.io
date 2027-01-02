---
title: "above(3)"
name: "above"
section: "3"
letter: "a"
url: "/docs/linux/man/3-above/"
description: "above – auto \"use lib\" when a module is in the tree of the PWD"
---

<p>above – auto &quot;use lib&quot; when a module is in the tree of the PWD</p> <h2>SYNOPSIS</h2>
<pre><code>use above "My::Module";</code></pre><h2>DESCRIPTION</h2>
<p>Used by the command-line wrappers for Command modules which are developer tools.</p>
<p>Do NOT use this in modules, or user applications.</p>
<p>Uses a module as though the cwd and each of its parent directories were at the beginnig of @INC. If found in that path, the parent directory is kept as though by &quot;use lib&quot;.</p>
<p>Set ABOVE_DISCOVERY_ACROSS_FILESYSTEM shell variable to true value to crawl past device boundaries.</p> <h2>EXAMPLES</h2>
<p># given /home/me/perlsrc/My/Module.pm</p>
<p># in /home/me/perlsrc/My/Module/Some/Path/</p>
<p># in myapp.pl: use above &quot;My::Module&quot;;</p>
<p># does this ..if run anywhere under /home/me/perlsrc: use lib '/home/me/perlsrc/' use My::Module;</p> <h2>AUTHOR</h2>
<p>Scott Smith Nathaniel Nutter</p>
