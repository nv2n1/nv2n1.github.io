---

title: "mono-cil-strip(1)"
name: "mono-cil-strip"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mono-cil-strip/"
description: "Mono CIL strip"
---

<p>Mono CIL strip</p> <h2>SYNOPSIS</h2>
<pre><code>mono-cil-strip [options] assembly [output-assembly]</code></pre><h2>DESCRIPTION</h2>
<p>mono-cil-strip is a tool which takes an assembly, and empty its method bodies. This is useful to reduce an assembly size when an assembly has already been compiled using Mono's Ahead Of Time compiler (AOT), where the CIL code is no longer necessary, but the metadata still is.</p> <h2>OPTIONS</h2>
<p>The following options are available:</p>
<dl> 
<dt><i>-q</i></dt> 
<dd>Only output errors.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008 Novell, Inc (http://www.novell.com)</p> <h2>MAILING LISTS</h2>
<p>Mailing lists are listed at http://www.mono-project.com/community/help/mailing-lists/</p> <h2>LICENSE</h2>
<p>mono-cil-strip is licensed under the MIT/X11 license. Please read the accompayning MIT.X11 file for details.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-monolinker/">monolinker</a></b>(1), <b><a href="/docs/linux/man/1-mkbundle/">mkbundle</a></b>(1), <b><a href="/docs/linux/man/1-mono/">mono</a></b>(1), <b><a href="/docs/linux/man/1-mcs/">mcs</a></b>(1)</p>
