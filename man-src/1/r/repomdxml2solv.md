---

title: "repomdxml2solv(1)"
name: "repomdxml2solv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repomdxml2solv/"
description: "repomdxml2solv – convert a repomd.xml file into a solv file"
---

<p>repomdxml2solv – convert a repomd.xml file into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>repomdxml2solv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The repomd.xml file is the index file of a rpm-md repository, containing references to all data file with checksums. The repomdxml2solv tool reads the repomd.xml file from stdin and writes the parsed data as solv file to standard output. The data is stored as meta attributes in the result.</p>
<p><b>-q</b> <i>WHAT</i></p>
<p>Data query mode: instead of writing a solv file, select the <i>WHAT</i> element in the input data and write it to standard output. Examples for <i>WHAT</i> are <b>type</b> to get a list of all types, and <b>primary:location</b> to get the location of the element with type <b>primary</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rpmmd2solv/">rpmmd2solv</a>(1), <a href="/docs/linux/man/1-mergesolv/">mergesolv</a>(1), <a href="/docs/linux/man/8-createrepo/">createrepo</a>(8)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
