---

title: "rpms2solv(1)"
name: "rpms2solv"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpms2solv/"
description: "rpms2solv – convert one or more rpms into a solv file"
---

<p>rpms2solv – convert one or more rpms into a solv file</p> <h2>SYNOPSIS</h2>
<pre><code>rpms2solv [OPTIONS] RPM1.rpm ...</code></pre><h2>DESCRIPTION</h2>
<p>The rpms2solv tool converts the header data from one or more rpms into the solv file written to standard output.</p>
<p><b>-m</b> <i>MANIFESTFILE</i></p>
<p>Read the rpm file names from the specified <i>MANIFESTFILE</i>. You can use <b>-</b> to read the manifest from standard input.</p>
<p><b>-0</b></p>
<p>Use a null byte as line terminator for manifest files instead of a newline. This is useful if the file names can contain newlines. See also the <b>-print0</b> option in <b>find</b>.</p>
<p><b>-F</b></p>
<p>Do not put all files from the headers into the file list, but instead use the filtering also found in <b>createrepo</b>.</p>
<p><b>-k</b></p>
<p>Read pubkeys instead of rpms.</p>
<p><b>-K</b></p>
<p>Read pubkey keyrings instead of rpms.</p>
<p><b>-X</b></p>
<p>Autoexpand SUSE pattern and product provides into packages.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-rpmdb2solv/">rpmdb2solv</a>(1)</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
