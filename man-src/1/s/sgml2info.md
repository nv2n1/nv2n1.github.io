---
title: "sgml2info(1)"
name: "sgml2info"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgml2info/"
description: "sgml2info – create GNU info output from a LinuxDoc DTD SGML source file"
---

<p>sgml2info – create GNU info output from a LinuxDoc DTD SGML source file</p> <h2>SYNOPSIS</h2>
<pre><code>sgml2info [generic-option...] file[.sgml]</code></pre><h2>DESCRIPTION</h2>
<p><b>sgml2info</b> is an old and obsoleted form of the info converter command of LinuxDoc-Tools (its name may be misleading, as it is not a tool for any SGML DTD, only supports the SGML LinuxDoc DTD). It is recommended to switch the new form <b>linuxdoc -B info</b> now. This converts a LinuxDoc DTD SGML source file to GNU info format. Output will appear in <i>file.info</i> where <i>file</i> is the name of the SGML source file.</p>
<p>The attribute/value pair &quot;output=info&quot; is set for conditionals.</p> <h2>OPTIONS</h2>
<p><b>sgml2info</b> accepts all the generic options described in <b>linuxdoc</b>(1).</p>
<dl> 
<dt>file</dt> 
<dd>specifies the SGML source file, named either <i>file</i> or <i>file.sgml</i></dd>
</dl> <h2>FILES</h2>
<p>Many files and executables in /usr/share/linuxdoc-tools are used.</p> <h2>AUTHOR</h2>
<p>Originally written by Christian Schwarz &lt;schwarz@monet.m.isar.de&gt;, Greg Hankins &lt;greg.hankins@cc.gatech.edu&gt;, Cees de Groot &lt;cg@cdegroot.com&gt; and maintained by Taketoshi Sano &lt;sano@debian.org&gt; for Linuxdoc-Tools. Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>linuxdoc</b>(1), <b>sgml2html</b>(1), <b>sgml2latex</b>(1), <b>sgml2lyx</b>(1), <b>sgml2rtf</b>(1), <b>sgml2txt</b>(1), <b>sgmlcheck</b>(1).</p>
