---
title: "equivs-control(1)"
name: "equivs-control"
section: "1"
letter: "e"
url: "/docs/linux/man/1-equivs-control/"
description: "equivs-control – create a configuration file for equivs-build"
---

<p>equivs-control – create a configuration file for equivs-build</p> <h2>SYNOPSIS</h2>
<pre><code>equivs-control filename</code></pre><h2>DESCRIPTION</h2>
<p><b>equivs-control</b> copies a template control file as needed by the <b>equivs-build</b> command to the specified filename.</p>
<p>You then have to edit the created file to reflect your choices. The control file has the form used by regular control files in source packages. You can delete the unneeded fields in the generated file.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/equivs/template.ctl</i></dt> 
<dd>This is the template file that gets copied to the given filename.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Distribution is subject to the GNU public licence version 2.</p> <h2>AUTHOR</h2>
<p>Martin Bialasinski &lt;martinb@debian.org&gt;</p> <h2>SEE ALSO</h2>
<p><b>equivs-build</b>(1)</p>
