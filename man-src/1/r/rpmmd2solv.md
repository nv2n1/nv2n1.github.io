---

title: "rpmmd2solv(1)"
name: "rpmmd2solv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmmd2solv/"
description: "rpmmd2solv – convert files in rpm-md format into a solv file"
---

<p>rpmmd2solv – convert files in rpm-md format into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>rpmmd2solv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The rpmmd2solv tool reads rpm-md xml data from stdin, and writes it as solv file to standard output. It understands the <b>primary</b>, <b>filelist</b>, <b>other</b>, and <b>susedata</b> format.</p>
<p><b>-X</b></p>
<p>Autoexpand SUSE pattern and product provides into packages.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-repomdxml2solv/">repomdxml2solv</a>(1), <a href="/docs/linux/man/1-mergesolv/">mergesolv</a>(1), <a href="/docs/linux/man/8-createrepo/">createrepo</a>(8)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
