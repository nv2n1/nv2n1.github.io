---
title: "dr_permutate(1)"
name: "dr_permutate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dr_permutate/"
description: "dr_permutate – print randomly permutated arguments or stdin"
---

<p>dr_permutate – print randomly permutated arguments or stdin</p> <h2>SYNOPSIS</h2>
<pre><code>dr_permutate arguments dr_permutate</code></pre><h2>DESCRIPTION</h2>
<p>When called with arguments, <b>dr_permutate</b> returns its arguments in randomly permutated order, space separated. When called without any arguments, <b>dr_permuate</b> expects a line-oriented file on stdin. It returns the contents of this file, with lines randomly permutated.</p> <h2>EXAMPLE</h2>
<p>Running</p>

<pre> $ dr_permutate foo bar baz
</pre>
<p>could return</p>

<pre> bar foo baz
</pre>
<p>. Running</p>

<pre> $ cat &lt;&lt;EOF | dr_permutate
 foo
 bar
 baz
</pre>
<p>could return</p>

<pre> bar
 foo
 baz
</pre>
<p>.</p> <h2>HISTORY</h2>
<p>This script was initially written on 2001-05-06.</p> <h2>BUGS</h2>
<p>When called without any arguments, stdin is read in core entirely.</p>
<p>The GNU coreutils utility <b><a href="/docs/linux/man/1-shuf/">shuf</a></b>(1) implements the same functionality in a better way, you're probably better off using that.</p> <h2>SEE ALSO</h2>
<p>http://packages.debian.org/randomize-lines</p>
<p><b>unsort</b>(1), by Wessel Dankers.</p> <h2>COPYRIGHT</h2>
<p>Copyright: (c) 2001 Joost van Baal</p>
<p>This script is in the public domain.</p> <h2>AUTHOR</h2>
<p>Joost van Baal &lt;joostvb@mdcc.cx&gt;</p>
