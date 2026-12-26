---

title: "dh_update_autotools_config(1)"
name: "dh_update_autotools_config"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_update_autotools_config/"
description: "dh_update_autotools_config – Update autotools config files"
---

<p>dh_update_autotools_config – Update autotools config files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_update_autotools_config [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_update_autotools_config</b> replaces all occurrences of <b>config.sub</b> and <b>config.guess</b> in the source tree by the up-to-date versions found in the autotools-dev package. The original files are backed up and restored by <b>dh_clean</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p>
