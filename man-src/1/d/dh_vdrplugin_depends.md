---
title: "dh_vdrplugin_depends(1)"
name: "dh_vdrplugin_depends"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_vdrplugin_depends/"
description: "dh_vdrplugin_depends – calculates vdr dependencies"
---

<p>dh_vdrplugin_depends – calculates vdr dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>dh_vdrplugin_depends [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_vdrplugin_depends is a debhelper program that is responsible for generating the ${vdr:Depends} substvars substitution for a vdr plugin package.</p>
<p>Each vdr-plugin is required to have a ${vdr:Depends} substvar listed in its Depends line in debian/control.</p> <h2>EXAMPLES</h2>
<p>dh_vdrplugin_depends is usually called indirectly in a rules file via the dh command.</p>

<pre>        %:
                dh --with vdrplugin $@
</pre>
<p>It can also be called directly, prior to calling dh_gencontrol.</p> <h2>CONFORMS TO</h2>
<p>Debian policy, version 3.8.1</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is not a part of debhelper.</p> <h2>AUTHOR</h2>
<p>Tobias Grimm &lt;tobias.grimm@e-tobi.net&gt;</p>
