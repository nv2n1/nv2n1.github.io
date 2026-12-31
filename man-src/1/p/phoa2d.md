---

title: "phoa2d(1)"
name: "phoa2d"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phoa2d/"
description: "phoa2d, phod2a – gcin's Bopomofo tools"
---

<p>phoa2d, phod2a – gcin's Bopomofo tools</p> <h2>SYNOPSIS</h2>
<pre><code>phoa2d
phod2a</code></pre><h2>DESCRIPTION</h2>
<p><b>phoa2d</b> converts $HOME/.gcin/pho.tab.src to $HOME/.gcin/pho.tab, which is used by Bopomofo and Tsin input methods.</p>
<p><b>phod2a</b> converts $HOME/.gcin/pho.tab to $HOME/.gcin/pho.tab.src, which may be edited by users.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>GCIN_NO_RELOAD</dt> 
<dd>Tell gcin server do not reload data after execution of phoa2d.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcin/">gcin</a></b>(1).</p> <h2>AUTHOR</h2>
<p>phoa2d and phod2a were written by Edward Der-Hua Liu &lt;cp76@csie.nctu.edu.tw&gt;.</p>
