---
title: "deepin-policy-ts-convert(1)"
name: "deepin-policy-ts-convert"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deepin-policy-ts-convert/"
description: "deepin-policy-ts-convert – convert between policykit XML file and ts file to ease translation"
---

<p>deepin-policy-ts-convert – convert between policykit XML file and ts file to ease translation</p> <h2>SYNOPSIS</h2>
<pre><code>deepin-policy-ts-convert init policyFile outputTsDir
deepin-policy-ts-convert policy2ts policyFile outputTsDir
deepin-policy-ts-convert ts2policy policyFile tsDir outputPolicyFile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>deepin-policy-ts-convert</b> command as provided by <b>deepin-gettext-tools</b> package.</p>
<p><b>deepin-policy-ts-convert</b> is a utility that helps developers convert translatable strings in PolicyKit XML files into ts files to ease translation work. Translated ts files can be merged back to original file too with the help of this utility.</p>
<p>Such workflow is adopted by most Deepin software.</p> <h2>USAGE</h2>
<p>Using this tool is similar to using <b>deepin-desktop-ts-convert</b>(1) as shown in the SYNOPSIS section.</p> <h2>SEE ALSO</h2>
<p><b>deepin-update-pot</b>(1), <b>deepin-generate-mo</b>(1), <b>deepin-desktop-ts-convert</b>(1),</p>
<p>The programs are further documented in the <i>README.md</i> as provided with this debian package under <i>/usr/share/doc/deepin-gettext-tools/</i> directory.</p> <h2>AUTHOR</h2>
<p><b>deepin-gettext-tools</b> is written by Deepin Technology Co., Ltd.</p>
<p>This manual page was written by <a href="mailto:073plan@gmail.com">Boyuan Yang</a> for the Debian Project (but may be used by others).</p>
