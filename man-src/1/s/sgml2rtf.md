---
title: "sgml2rtf(1)"
name: "sgml2rtf"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgml2rtf/"
description: "sgml2rtf – create RTF output from a LinuxDoc DTD SGML source file"
---

<p>sgml2rtf – create RTF output from a LinuxDoc DTD SGML source file</p> <h2>SYNOPSIS</h2>
<pre><code>sgml2rtf [generic_option...] [--twosplit] file[.sgml]</code></pre><h2>DESCRIPTION</h2>
<p><b>sgml2rtf</b> is an old and obsoleted form of the rtf converter command of LinuxDoc-Tools (its name may be misleading, as it is not a tool for any SGML DTD, only supports the SGML LinuxDoc DTD). It is recommended to switch the new form <b>linuxdoc -B rtf</b> now. It converts a LinuxDoc DTD SGML source file to RTF, the Rich Text Tormat used by the Microsoft Windows help system. Output will appear in the top level file <i>file.rtf</i> and <i>file-n.rtf</i> for each section, where <i>file</i> is the name of the SGML source file. The RTF output is tailored for compilation by the Windows Help Compiler (hc31.exe).</p>
<p>The attribute/value pair &quot;output=rtf&quot; is set for conditionals.</p> <h2>OPTIONS</h2>
<p><b>sgml2rtf</b> accepts all the generic options described in <b>linuxdoc</b>(1),<b>and:</b></p>
<dl> 
<dt>--twosplit, -2</dt> 
<dd>Splits files both at n. sections and n.m. subsections</dd> 
<dt>file</dt> 
<dd>The SGML source file, named either <i>file</i> or <i>file.sgml</i></dd>
</dl> <h2>FILES</h2>
<p>Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Originally written by Steve Tynor &lt;tynor@atlanta.twr.com&gt;, and Cees de Groot &lt;cg@pobox.com&gt; for sgml-tools (v1) and maintained by Taketoshi Sano &lt;sano@debian.org&gt; for Linuxdoc-Tools. Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>linuxdoc</b>(1), <b>sgml2html</b>(1), <b>sgml2info</b>(1), <b>sgml2latex</b>(1), <b>sgml2lyx</b>(1), <b>sgml2txt</b>(1), <b>sgmlcheck</b>(1).</p>
