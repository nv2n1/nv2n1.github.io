---

title: "zdiff(1)"
name: "zdiff"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zdiff/"
description: "zcmp, zdiff – compare compressed files"
---

<p>zcmp, zdiff – compare compressed files</p> <h2>SYNOPSIS</h2>
<pre><code>zcmp [ cmp_options ] file1 [ file2 ]
  
  zdiff [ diff_options ] file1 [ file2 ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>zcmp</b> and <b>zdiff</b> commands are used to invoke the <b>cmp</b> or the <b>diff</b> program on files compressed via <b>gzip</b>. All options specified are passed directly to <b>cmp</b> or <b>diff</b>. If only <i>file1</i> is specified, it is compared to the uncompressed contents of <i>file1</i><b>.gz</b><i>.</i> If two files are specified, their contents (uncompressed if necessary) are fed to <b>cmp</b> or <b>diff</b>. The input files are not modified. The exit status from <b>cmp</b> or <b>diff</b> is preserved.</p> <h2>SEE ALSO</h2>
<p>cmp(1), <a href="/docs/linux/man/1-diff/">diff</a>(1), <a href="/docs/linux/man/1-zmore/">zmore</a>(1), <a href="/docs/linux/man/1-zgrep/">zgrep</a>(1), <a href="/docs/linux/man/1-znew/">znew</a>(1), <a href="/docs/linux/man/1-zforce/">zforce</a>(1), <a href="/docs/linux/man/1-gzip/">gzip</a>(1), <a href="/docs/linux/man/1-gzexe/">gzexe</a>(1)</p> <h2>BUGS</h2>
<p>Messages from the <b>cmp</b> or <b>diff</b> programs may refer to file names such as &quot;-&quot; instead of to the file names specified.</p>
