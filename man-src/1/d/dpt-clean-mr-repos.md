---
title: "dpt-clean-mr-repos(1)"
name: "dpt-clean-mr-repos"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-clean-mr-repos/"
description: "dpt-clean-mr-repos – remove local repos which are gone from salsa.debian.org"
---

<p>dpt-clean-mr-repos – remove local repos which are gone from salsa.debian.org</p> <h2>SYNOPSIS</h2>
<pre><code>dpt clean-mr-repos [--force] [--help]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt clean-mr-repos</b> checks which repos are locally in the <i>DPT_PACKAGES</i> directory that do no longer exist in <i>.mrconfig.packages</i>, i.e. which are no longer on salsa.debian.org in the group with active packages. The script needs <b>dpt salsa mrconfig</b> to be run beforehand as this creates <i>.mrconfig.packages</i>. Removal of obsolete repos happens only with <i>--force</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help.</dd> 
<dt><b>--force</b></dt> 
<dd>Actually remove the local repositories. Without <i>--force</i> they are just listed.</dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>dpt clean-mr-repos</b> uses the &quot;DPT_PACKAGES&quot; environment variable.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>    Copyright 2017, Florian Schlichting &lt;fsfs@debian.org&gt;
              2018, Damyan Ivanov &lt;dmn@debian.org&gt;
              2018-2024, gregor herrmann &lt;gregoa@debian.org&gt;
    License: Artistic or GPL-1+
</pre>
