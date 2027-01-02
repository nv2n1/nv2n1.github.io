---
title: "sgml2html(1)"
name: "sgml2html"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sgml2html/"
description: "sgml2html – create HTML output from a LinuxDoc DTD SGML source file"
---

<p>sgml2html – create HTML output from a LinuxDoc DTD SGML source file</p> <h2>SYNOPSIS</h2>
<pre><code>sgml2html [generic-option...] [--split 0|1|2 ] [--toc 0|1|2 ] [--dosnames] [--imagebuttons] file[.sgml]</code></pre><h2>DESCRIPTION</h2>
<p><b>sgml2html</b> is an old and obsoleted form of the html converter command of LinuxDoc-Tools (its name may be misleading, as it is not a tool for any SGML DTD, only supports the SGML LinuxDoc DTD). It is recommended to switch the new form <b>linuxdoc -B html</b> now. This converts a LinuxDoc DTD SGML source file to HTML output. Output will appear in the top level file <i>file.html</i> and <i>file-n.html</i> for each section, where <i>file</i> is the name of the SGML source file and <i>n</i> is the section name.</p>
<p>The attribute/value pair &quot;output=html&quot; is set for conditionals.</p> <h2>OPTIONS</h2>
<p><b>sgml2html accepts all the generic options described in</b> <b>linuxdoc</b>(1), and the following specific options:</p>
<dl> 
<dt>--split, -s</dt> 
<dd>What level to split source documents. 0 = don't split, 1 = split by major sections, 2 = split by subsections.</dd> 
<dt>--toc, -T</dt> 
<dd>What level to generate toc. <br/> 0 = don't generate toc at all, <br/> 1 = includes major sections(/chapters/parts), <br/> 2 = includes subsections.</dd> 
<dt>--dosnames, -h</dt> 
<dd>Use &quot;.htm&quot; rather than &quot;.html&quot; as the extension of</dd> 
<dt>--imagebuttons, -I</dt> 
<dd>Use the &quot;next&quot;, &quot;previous&quot;, and &quot;contents&quot; arrow image icons included in /usr/share/linuxdoc-tools as navigation buttons.</dd> 
<dt>--footer, -F</dt> 
<dd>Use the specified file as the footer in each resulted html file. Default footer is just plain  <pre> &lt;/BODY&gt;\n &lt;/HTML&gt;\n</pre> </dd> 
<dt>--header, -H</dt> 
<dd>Use the specified file as the top part of the header in each resulted html file. Note that this is not the full part of the header, i.e., the title and the links (next,previous,contents) in the default header are retained. Default is  <pre> &lt;!DOCTYPE HTML PUBLIC &quot;-//W3C//DTD HTML 3.2 Final//EN&quot;&gt;\n
 &lt;HTML&gt;\n &lt;HEAD&gt;\n</pre> </dd> 
<dt>file</dt> 
<dd>The SGML source file, named either <i>file</i> or <i>file.sgml</i>.</dd>
</dl> <h2>FILES</h2>
<p>Many files and executables in /usr/share/linuxdoc-tools and /usr/bin are used.</p> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p>Originally written by Greg Hankins &lt;greg.hankins@cc.gatech.edu&gt;, and Cees de Groot &lt;cg@cdegroot.com&gt; for SGML-Tools (v1) and maintained by Taketoshi Sano &lt;sano@debian.org&gt; for Linuxdoc-Tools. Currently maintained by Agustin Martin &lt;agustin6martin AT gmail com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>linuxdoc</b>(1), <b>sgml2info</b>(1), <b>sgml2latex</b>(1), <b>sgml2lyx</b>(1), <b>sgml2rtf</b>(1), <b>sgml2txt</b>(1), <b>sgmlcheck</b>(1).</p>
