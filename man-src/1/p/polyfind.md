---
title: "polyfind(1)"
name: "polyfind"
section: "1"
letter: "p"
url: "/docs/linux/man/1-polyfind/"
description: "polyrun, polyfind – Find polygen grammars and run polygen"
---

<p>polyrun, polyfind – Find polygen grammars and run polygen</p> <h2>SYNOPSIS</h2>
<pre><code>polyrun [options] grammar
polyfind grammar</code></pre><h2>DESCRIPTION</h2>
<p><b>polyrun</b> runs <b>polygen</b> expanding the given grammar name into its full path, so that <b>polygen</b> can find it.</p>
<p>Grammars (which can be specified with partial paths, such as <i>debian/flame</i>) are searched in the current directory first, then in a subdirectory of <i>/usr/share/polygen</i> according to the current locale settings, then recursively under <i>/usr/share/polygen</i> and all its subdirectories. Grammars can be specified with or without the <i>.grm</i> extension.</p>
<p><b>polyfind</b> just looks for the full pathname of the given grammar and prints it on standard output.</p> <h2>OPTIONS</h2>
<p><b>polyrun</b> is a wrapper to <b>polygen</b>, and the options are passed to <b>polygen</b> as-is.</p>
<p><b>polyfind</b> only takes the grammar name as argument.</p> <h2>SEE ALSO</h2>
<p>polygen(1), polygen-data(6)</p> <h2>AUTHOR</h2>
<p><b>polyrun</b>/<b>polyfind</b> and this manpage are written and maintained by enrico@enricozini.org.</p>
