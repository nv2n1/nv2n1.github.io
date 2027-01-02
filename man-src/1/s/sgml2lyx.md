---
title: "sgml2lyx(1)"
name: "sgml2lyx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgml2lyx/"
description: "sgml2lyx – create LyX output from a LinuxDoc DTD SGML source file"
---

<p>e.</p><h2>NAME</h2>
<p>sgml2lyx - create LyX output from a LinuxDoc DTD SGML source file</p> <h2>SYNOPSIS</h2>
<pre><code>sgml2lyx [generic-option...] file[.sgml]</code></pre><h2>DESCRIPTION</h2>
<p><b>sgml2lyx</b> is an old and obsoleted form of the lyx converter command of LinuxDoc-Tools (its name may be misleading, as it is not a tool for any SGML DTD, only supports the SGML LinuxDoc DTD). It is recommended to switch the new form <b>linuxdoc -B lyx</b> now. It converts a LinuxDoc DTD SGML source file to LyX output. Output will appear in <i>file.lyx</i> where <i>file</i> is the name of the SGML source file.</p>
<p>The attribute/value pair &quot;output=lyx&quot; is set for conditionals.</p> <h2>OPTIONS</h2>
<p><b>sgm2lyx</b> accepts all the generic options described in <b>linuxdoc</b>(1).</p>
<dl> 
<dt>file</dt> 
<dd>The SGML source file, named either <i>file</i> or <i>file.sgml</i></dd>
</dl> <h2>FILES</h2>
<p>Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Originally written by Frank Pavageau &lt;frank@via.ecp.fr&gt; and Cees de Groot &lt;cg@cdegroot.com&gt; as sgml2lyx and maintained by Taketoshi Sano &lt;sano@debian.org&gt; for Linuxdoc-Tools. Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>linuxdoc</b>(1), <b>sgml2html</b>(1), <b>sgml2info</b>(1), <b>sgml2latex</b>(1), <b>sgml2rtf</b>(1), <b>sgml2txt</b>(1), <b>sgmlcheck</b>(1).</p>
