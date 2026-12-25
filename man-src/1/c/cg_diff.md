---

title: "cg_diff(1)"
name: "cg_diff"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cg_diff/"
description: "cg_diff – (deprecated) diffs two Cachegrind output files"
---

<p>cg_diff – (deprecated) diffs two Cachegrind output files</p> <h2>SYNOPSIS</h2>
<pre><code>cg_diff [options] cachegrind-out-file1
    cachegrind-out-file2</code></pre><h2>DESCRIPTION</h2>
<p><b>cg_diff</b> diffs two Cachegrind output files into a single Cachegrind output file. It is deprecated because <b>cg_annotate</b> can now do much the same thing, but better.</p> <h2>OPTIONS</h2>
<p><b>-h --help </b></p>
<p>Show the help message.</p>
<p><b>--version </b></p>
<p>Show the version number.</p>
<p><b>--mod-filename=&lt;expr&gt; [default: none]</b></p>
<p>Specifies an <b>s/old/new/</b> search-and-replace expression that is applied to all filenames.</p>
<p><b>--mod-funcname=&lt;expr&gt; [default: none]</b></p>
<p>Like <b>--mod-filename</b>, but for filenames.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cg_annotate/">cg_annotate</a>(1), <a href="/docs/linux/man/1-valgrind/">valgrind</a>(1), $INSTALL/share/doc/valgrind/html/index.html or http://www.valgrind.org/docs/manual/index.html.</p> <h2>AUTHOR</h2>
<p>Nicholas Nethercote.</p>
