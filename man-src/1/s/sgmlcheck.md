---
title: "sgmlcheck(1)"
name: "sgmlcheck"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgmlcheck/"
description: "sgmlcheck – check the syntax of an LinuxDoc DTD sgml source file"
---

<p>sgmlcheck – check the syntax of an LinuxDoc DTD sgml source file</p> <h2>SYNOPSIS</h2>
<pre><code>sgmlcheck file[.sgml]</code></pre><h2>DESCRIPTION</h2>
<p><b>sgmlcheck</b> is an old and obsoleted form of the SGML source checker command of LinuxDoc-Tools (its name may be misleading, as it is not a tool for any SGML DTD, only supports the SGML LinuxDoc DTD). It is recommended to switch the new form <b>linuxdoc -B check</b> now. It runs an SGML parse on the specified document source. Any errors are reported to standard output. No formatted version of the source is produced.</p>
<p>Note that <b>sgmlcheck</b> preprocesses the LinuxDoc DTD SGML source, doing the conditionalization described by any &lt;#if&gt;&lt;/#if&gt; and &lt;#unless&gt;&lt;/#unless&gt; tags. Document sources containing these tags will confuse a standalone SGML parser.</p> <h2>OPTIONS</h2>
<p>None. The generic options described in <b>linuxdoc</b>(1) are accepted, but have no effect (except for -D).</p> <h2>FILES</h2>
<p>Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Originally written by Cees de Groot &lt;cg@cdegroot.com&gt; as sgmlcheck for SGML-Tools v1 and maintained by Taketoshi Sano &lt;sano@debian.org&gt; for Linuxdoc-Tools. Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>linuxdoc</b>(1), <b>sgml2html</b>(1), <b>sgml2info</b>(1), <b>sgml2latex</b>(1), <b>sgml2rtf</b>(1), <b>sgml2txt</b>(1).</p>
