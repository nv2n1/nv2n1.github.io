---

title: "inspect(1)"
name: "inspect"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inspect/"
description: "inspect – Boost code inspection tool"
---

<p>inspect – Boost code inspection tool</p> <h2>SYNOPSIS</h2>
<pre><code>inspect [-cvs] [-text] [-brief] [options...]</code></pre><h2>DESCRIPTION</h2>
<p>It is not uncommon for various common errors or guideline violations to creep into the Boost libraries. The <b>inspect</b> program detects and reports several common problems. It can be used to scan a proposed Boost submission to identify various failures.</p>
<p>The program is run in the directory to be scanned for errors. Sub-directories are also included in the scan.</p>
<p>If the first program argument is -cvs, only files and directories in the CVS tree of the current directory are scanned. Otherwise all files and sub-directories are included in the scan.</p>
<dl> 
 
<dd>Options:</dd>
</dl>
<p><b>-license</b></p>
<p><b>-copyright</b></p>
<p><b>-crlf</b></p>
<p><b>-link</b></p>
<p><b>-path_name</b></p>
<p><b>-tab</b></p>
<p><b>-ascii</b></p>
<p><b>-minmax</b></p>
<p><b>-unnamed</b></p>
<dl> 
 
<dd>The default is to have all checks on; otherwise options specify desired checks.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>inspect</b> is maintained in HTML; see /usr/share/doc/libboostX.Y-doc/HTML/tools/inspect/index.html</p>
