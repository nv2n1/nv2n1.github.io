---

title: "diffpp(1)"
name: "diffpp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-diffpp/"
description: "diffpp – pretty-print diff outputs with GNU enscript"
---

<p>diffpp – pretty-print diff outputs with GNU enscript</p>
 <h2>SYNOPSIS</h2>
<pre><code>diffpp currentfile &lt; diff-file</code></pre><h2>DESCRIPTION</h2>
<p><b>Diffpp</b> converts <b><a href="/docs/linux/man/1-diff/">diff</a>(1)</b>-program's output files to a format suitable to be printed with GNU <b><a href="/docs/linux/man/1-enscript/">enscript</a>(1)</b>. Program annotates the changes with enscript's special escapes so enscript can highlight the modified portions of the file. All changed and added lines are printed with gray-background, deleted lines are marked with minus (`-') characters; <b>diffpp</b> prints one minus character for each deleted line.</p>
 <h2>EXAMPLES</h2>
<p>The easiest way to use <b>diffpp</b> is to use it as an input filter for enscript. If an input filter is specified for enscript it is used to pre-process the incoming data-stream. Filtering does not alter any header strings or file-timestamps which might be printed on enscript headers; only the incoming data is modified.</p>

<dl> 
<dt><b>enscript -G2re --filter='rcsdiff %s | diffpp %s' *.c *.h</b></dt> 
<dd>Print the changes between current source files and their latest RCS-versions.</dd> 
<dt><b>enscript -G2re --filter='diff %s~ %s | diffpp %s' *.c *.h</b></dt> 
<dd>Print changes between source files and the corresponding backup-files.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-diff/">diff</a>(1), <a href="/docs/linux/man/1-enscript/">enscript</a>(1)</p>
 <h2>AUTHOR</h2>
<p>Markku Rossi &lt;mtr@iki.fi&gt; &lt;http://www.iki.fi/~mtr/&gt;</p>
