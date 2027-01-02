---
title: "deepin-generate-mo(1)"
name: "deepin-generate-mo"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deepin-generate-mo/"
description: "deepin-generate-mo – generate mo file from po file using deepin ini config file"
---

<p>deepin-generate-mo – generate mo file from po file using deepin ini config file</p> <h2>SYNOPSIS</h2>
<pre><code>deepin-generate-mo [-h --copy] inifile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>deepin-generate-mo</b> command as provided by <b>deepin-gettext-tools</b> package.</p>
<p><b>deepin-generate-mo</b> is a utility that generate gettext MO files from gettext PO files using instructions from certain ini config file.</p>
<p>Such workflow is adopted by most Deepin software.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For latest descriptions as provided by the tool, invoke the tool with <i>-h</i> option.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help messages and exit.</dd> 
<dt><b>--copy</b></dt> 
<dd>Also execute commands similar to &quot;sudo cp *.mo /usr/share/locale&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>deepin-update-pot</b>(1), <b>deepin-desktop-ts-convert</b>(1), <b>deepin-policy-ts-convert</b>(1).</p>
<p>The programs are further documented in the <i>README.md</i> as provided with this debian package under <i>/usr/share/doc/deepin-gettext-tools/</i> directory.</p> <h2>AUTHOR</h2>
<p><b>deepin-gettext-tools</b> is written by Deepin Technology Co., Ltd.</p>
<p>This manual page was written by <a href="mailto:073plan@gmail.com">Boyuan Yang</a> for the Debian Project (but may be used by others).</p>
