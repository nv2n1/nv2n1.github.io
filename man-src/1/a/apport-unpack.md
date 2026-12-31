---

title: "apport-unpack(1)"
name: "apport-unpack"
section: "1"
letter: "a"
url: "/docs/linux/man/1-apport-unpack/"
description: "apport-unpack – extract the fields of a problem report to separate files"
---

<p>apport-unpack – extract the fields of a problem report to separate files</p>
 <h2>SYNOPSIS</h2>
<pre><code>apport-unpack report target-directory</code></pre><h2>DESCRIPTION</h2>
<p>A problem report, as produced by <b>apport</b> is a single file with a set of key/value pairs in the RFC822 syntax. This tool disassembles a report such that the value of each entry is written into a separate file, with the key as file name. This is particularly useful for large binary data like the core dump.</p>
<p><i>report</i> is either a path to an existing apport crash report, or '-' to read from stdin.</p>
<p>The <i>target-directory</i> must either be nonexisting or empty.</p>
 <h2>AUTHOR</h2>
<p><b>apport</b> and the accompanying tools are developed by Martin Pitt &lt;martin.pitt@ubuntu.com&gt;.</p>
