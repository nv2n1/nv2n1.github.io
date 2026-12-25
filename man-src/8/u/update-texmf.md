---
title: "update-texmf(8)"
name: "update-texmf"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-texmf/"
description: "update-texmf – shell script to generate /etc/texmf/texmf.cnf"
---

<p>update-texmf – shell script to generate /etc/texmf/texmf.cnf</p> <h2>SYNOPSIS</h2>
<pre><code>update-texmf [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>update-texmf</b> command. This manual page was written for the Debian GNU/Linux distribution because the original script was designed for Debian packaging system.</p>
<p><b>update-texmf</b> is a shell script to generate /etc/texmf/web2c/texmf.cnf from files in /etc/texmf/texmf.d/*.cnf</p>
<p>A user who wants to customize /etc/texmf/web2c/texmf.cnf should add, for example, 22mymacro.cnf in /etc/texmf/texmf.d/ and run 'update-texmf'.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show verbose messages.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Show debugging information, and don't delete temporary files. Implies --verbose.</dd> 
<dt><b>-o</b>, <b>--output</b> <i>FILE</i></dt> 
<dd>Generate output in FILE instead of /etc/texmf/web2c/texmf.cnf.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Further information can be found in /usr/share/doc/tex-common/README.Debian.{txt,pdf,html}</p> <h2>AUTHOR</h2>
<p>This manual page was written by Atsuhito Kohda &lt;kohda@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
