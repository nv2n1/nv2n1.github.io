---
title: "vifn(1)"
name: "vifn"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vifn/"
description: "vifn – edit by function name rather than file name, uses vi"
---

<p>vifn – edit by function name rather than file name, uses vi</p> <h2>SYNOPSIS</h2>
<pre><code>vifn [filename/]function-name [...]</code></pre><h2>DESCRIPTION</h2>
<p><i>vifn</i> is a crude script which uses output from <i>pmccabe</i>(1) to allow editing by function name rather than file name. When duplicate function names exist in more than one file, <i>vifn</i> cycles through each one. Use <b>filename/</b> when multiple files contain identically-named functions and you know the one you want.</p> <h2>BUGS</h2>
<p><i>vifn</i> uses the file &quot;pmccabe.out&quot; in the current directory, or creates it if not found by running <i>pmccabe</i> on files in the current directory. Maybe this isn't really a bug, but it could be better.</p>
<p><i>vifn</i> does not use the $EDITOR environment variable only because there are editors which misunderstand <i>vi</i>'s <b>+line</b> convention for starting the editor positioned at a specific line.</p>
 <h2>AUTHOR</h2>
<p>Paul Bame</p>
 <h2>SEE ALSO</h2>
<p><i>pmccabe</i>(1)</p>
