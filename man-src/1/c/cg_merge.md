---

title: "cg_merge(1)"
name: "cg_merge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cg_merge/"
description: "cg_merge – (deprecated) merges multiple Cachegrind output files into one"
---

<p>cg_merge – (deprecated) merges multiple Cachegrind output files into one</p> <h2>SYNOPSIS</h2>
<pre><code>cg_merge [options]
    [cachegrind-out-files...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cg_merge</b> sums together multiple Cachegrind output files into a single Cachegrind output file. It is deprecated because <b>cg_annotate</b> can now do much the same thing, but better.</p> <h2>OPTIONS</h2>
<p><b>-o outfile</b></p>
<p>Write the output to to outfile instead of standard output.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cg_annotate/">cg_annotate</a>(1), <a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html.</p> <h2>AUTHOR</h2>
<p>Nicholas Nethercote.</p>
