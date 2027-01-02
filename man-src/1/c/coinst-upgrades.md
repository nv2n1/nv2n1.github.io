---
title: "coinst-upgrades(1)"
name: "coinst-upgrades"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coinst-upgrades/"
description: "coinst-upgrades – finding upgrade issues between to versions of a Debian distribution"
---

<p>coinst-upgrades – finding upgrade issues between to versions of a Debian distribution</p>
 <h2>SYNOPSIS</h2>
<pre><code>coinst-upgrades [options] -o file control-file1 control-file2</code></pre><h2>DESCRIPTION</h2>
<p><b>coinst-upgrades</b> takes as input two Debian control files corresponding to two versions of a Debian repository and output a report listing all packages that coult be installed together in the initial version of the repository (specified by <i>control-file1</i>) and that can no longer be installed together in the final version of the repository (specified by <i>control-file2</i>), and explaining why they can no longer be installed together.</p>
<p>If the control files are compressed, they will be automatically uncompressed by the tool.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--break</b><i> sets</i></dt> 
<dd>Specify that some packages does not have to be compatible any longer and that the corresponding issue should be omitted from the report. The argument <i>sets</i> is a comma-separated list of sets of packages. Each set is either a list of binary package names separated by a vertical bar symbol |, or a wildcard _ standing for any package. We explain this option through examples. You can write <b>--break</b><i> libjpeg62-dev</i> to state that package <i>libjpeg62-dev</i> does not have to remain installable. But it is usually better to indicate that the package should remain installable but that it is fine if it is no longer installable with some other packages: <b>--break</b> <i>libjpeg62-dev,_</i>. You can be even more precise and specify that two given packages can become incompatible, but that any other incompatibility should be reported: <b>--break</b> <i>parallel,moreutils</i>. Finally, you can use the vertical bar symbol to factorize several sets of packages: <b>--break</b> <i>'unoconv,python-uno|docvert-libreoffice'</i> means that package <i>unoconv</i> does not have to remain installable together with <i>python-uno</i> nor <i>docvert-libreoffice</i>.  </dd> 
<dt><b>--debug</b><i> name</i></dt> 
<dd>Activate debug option <i>name</i>. Use <b>--debug help</b> to list available debug options.  </dd> 
<dt><b>-help</b>, <b>--help</b></dt> 
<dd>Print a usage message briefly summarizing the command-line options.  </dd> 
<dt><b>-o</b><i> file</i></dt> 
<dd>Write the report to this file.  </dd> 
<dt><b>--popcon</b><i> file</i></dt> 
<dd>Use popcon data from this file to order issues.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Coinst-upgrades has been written by Jérôme Vouillon.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dot/">dot</a></b>(1) <br/> The tool Web page: &lt;<b>http://coinst.irill.org/upgrades</b>&gt;.</p>
