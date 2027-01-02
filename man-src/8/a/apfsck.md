---
title: "apfsck(8)"
name: "apfsck"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apfsck/"
description: "apfsck – check an APFS filesystem"
---

<p>apfsck – check an APFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>apfsck [-cuvw] [-F tier2] device</code></pre><h2>DESCRIPTION</h2>
<p>Unless you are an APFS developer, you are probably not interested in this tool. It's only intended for testing, and it could potentially be dangerous if run on a maliciously crafted filesystem.</p>
<p><b>apfsck</b> is an experimental tool that checks an APFS filesystem for corruption. When an issue is found it is reported, but no repair is attempted. For that purpose, you should use the official tools provided by Apple.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Report if the filesystem shows signs of a recent crash.</dd> 
<dt><b>-u</b></dt> 
<dd>Report the presence of unknown/unsupported features.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the version number of <b>apfsck</b> and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Report unexplained inconsistencies that may or may not be corruption.</dd> 
<dt><b>-F</b><i> tier2</i></dt> 
<dd>Specify the tier 2 device for a fusion drive.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 if there was nothing to report, 1 otherwise.</p> <h2>REPORTING BUGS</h2>
<p>Please report bugs via email or, if preferred, file a github issue at https://github.com/eafer/apfsprogs/issues.</p> <h2>AUTHOR</h2>
<p>Written by Ernesto A. Fernández &lt;ernesto.mnd.fernandez@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mkapfs</b>(8)</p>
