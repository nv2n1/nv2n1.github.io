---

title: "comps2solv(1)"
name: "comps2solv"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comps2solv/"
description: "comps2solv – convert rpm-md comps.xml file into a solv file"
---

<p>comps2solv – convert rpm-md comps.xml file into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>comps2solv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The comps.xml file is Fedora’s way to implement package groups. The comps2solv tool reads the comps xml file from stdin and writes the parsed data as solv file to standard output. The parser will create <b>group:</b> and <b>category:</b> pseudo packages for each comps entry.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mergesolv/">mergesolv</a>(1), <a href="/docs/linux/man/8-createrepo/">createrepo</a>(8)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
