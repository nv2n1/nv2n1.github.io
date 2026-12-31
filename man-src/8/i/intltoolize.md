---
title: "intltoolize(8)"
name: "intltoolize"
section: "8"
letter: "i"
url: "/docs/linux/man/8-intltoolize/"
description: "intltoolize – copy intltool related files to software package"
---

<p>intltoolize – copy intltool related files to software package</p>
 <h2>SYNOPSIS</h2>
<pre><code>intltoolize [option]...</code></pre><h2>DESCRIPTION</h2>
<p>This prepares a package to use intltool by linking or copying various files needed by intltool into place for use when building. Note that you must change your working directory to the top level directory of the package before running <b>intltoolize.</b></p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--automake</b></dt> 
<dd>Work silently and assume that <i>automake</i> is being used in software.</dd> 
<dt><b>-c</b></dt> 
 
<dt><b>--copy</b></dt> 
<dd>Copy files rather than creating symbolic links to them.</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable verbose shell tracing.</dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>Print commands only, instead of executing them.</dd> 
<dt><b>-f</b></dt> 
 
<dt><b>--force</b></dt> 
<dd>Replace existing files if they exist.</dd> 
<dt><b>--help</b></dt> 
<dd>Show usage and basic help information.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.   </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to http://bugs.launchpad.net/intltool</p>
 <h2>AUTHOR</h2>
<p>Darin Adler &lt;darin@bentspoon.com&gt; <br/> Kenneth Christiansen &lt;kenneth@gnu.org&gt; <br/> Maciej Stachowiak &lt;mjs@eazel.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intltool-prepare/">intltool-prepare</a></b>(8), <b><a href="/docs/linux/man/8-intltool-extract/">intltool-extract</a></b>(8), <b><a href="/docs/linux/man/8-intltool-merge/">intltool-merge</a></b>(8), <b><a href="/docs/linux/man/8-intltool-update/">intltool-update</a></b>(8)</p>
