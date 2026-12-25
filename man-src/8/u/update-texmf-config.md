---
title: "update-texmf-config(8)"
name: "update-texmf-config"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-texmf-config/"
description: "update-texmf-config – script used in maintainer scripts to trigger tex-common actions"
---

<p>update-texmf-config – script used in maintainer scripts to trigger tex-common actions</p> <h2>SYNOPSIS</h2>
<pre><code>update-texmf-config [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>update-texmf-config</b> command. This manual page was written for the Debian GNU/Linux distribution because the original script was designed for Debian packaging system.</p>
<p><b>update-texmf-config</b> is a shell script that is called from maintainer scripts shipping new map files, hyphenation patterns, or any other TeX input file.</p>
<p>The script simply activates the respective trigger, namely texmf-map for font map files, texmf-hyphen for hyphenation patterns, and texmf-format for format updates. All the necessary action will then be carried out by the tex-common package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>map</b></dt> 
<dd>Activate the texmf-map trigger.</dd> 
<dt><b>hyphen</b></dt> 
<dd>Activate the texmf-hyphen trigger.</dd> 
<dt><b>format</b></dt> 
<dd>Activate the texmf-format trigger.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Further information can be found in /usr/share/doc/tex-common/README.Debian.{txt,pdf.html}</p> <h2>AUTHOR</h2>
<p>This manual page was written by Norbert Preining &lt;preining@logic.at&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
