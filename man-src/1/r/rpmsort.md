---
title: "rpmsort(1)"
name: "rpmsort"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpmsort/"
description: "rpmsort – Sort input by RPM Package Manager (RPM) versioning"
---

<p>rpmsort – Sort input by RPM Package Manager (RPM) versioning</p> <h2>SYNOPSIS</h2>
<pre><code>rpmsort [ FILE ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>rpmsort</b>(1) sorts the content of the input files, and writes a sorted list to standard out - like <b><a href="/docs/linux/man/1-sort/">sort</a></b>(1), but aware of RPM versioning.</p> <h2>ARGUMENTS</h2>
<p><i>FILE</i></p>
<p>A text-file containing lines to sort. If <i>FILE</i> is omitted or <b>-</b> given, data is read from standard in and written to standard out.</p> <h2>OPTIONS</h2>
<p><b>rpmsort</b> has no options.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>echo -e 'rpm-4.18.0-3.fc38.x86_64\nrpm-4.18.0-1.fc38.x86_64' | rpmsort</b></p> <pre>rpm-4.18.0-1.fc38.x86_64
rpm-4.18.0-3.fc38.x86_64</pre> <h2>SEE ALSO</h2>
<p><b>rpm-version</b>(7)</p>
