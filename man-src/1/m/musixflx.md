---

title: "musixflx(1)"
name: "musixflx"
section: "1"
letter: "m"
url: "/docs/linux/man/1-musixflx/"
description: "musixflx – process mx1 files (the second pass of 3-pass MusiXTeX typesetting)"
---

<p>musixflx – process mx1 files (the second pass of 3-pass MusiXTeX typesetting)</p>
 <h2>SYNOPSIS</h2>
<p>[ texlua ] musixflx[.lua] jobname [ .mx1 | .tex ] [ debugmode ]</p><p>where debugmode can be d output debugging information to the screen m output line numbers to the screen f output debugging information to jobname.mxl (not mx1) s output computed lines to the screen</p><h2>DESCRIPTION</h2>
<p>Musixflx processes mx1 files (the second pass of 3-pass MusiXTeX typesetting)</p>
<p>To allow for ease of use with a batch file, <b> musixflx.lua</b> can be fed with either <i> jobname.mx1</i>, <i> jobname.tex</i>, or just <i> jobname</i>, any of which open <i> jobname.mx1</i> and create <i> jobname.mx2</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-musixtex/">musixtex</a></b>(1) <br/> musixdoc.pdf</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; for the Debian GNU/Linux system (but may be used by others). Corrections to the synopsis were pointed out by Peter Breitenlohner &lt;peb@mppmu.mpg.de&gt; and implemented by Bob Tennent &lt;rdt@cs.queensu.ca&gt;.</p>
