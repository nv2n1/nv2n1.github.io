---
title: "dh_numpy3(1)"
name: "dh_numpy3"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_numpy3/"
description: "dh_numpy3 – adds Numpy depends to python:Depends substvar"
---

<p>dh_numpy3 – adds Numpy depends to python:Depends substvar</p> <h2>SYNOPSIS</h2>
<pre><code>dh_numpy3 [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>dh_numpy3 adds information about the correct versioned depends on python3-numpy to python3:Depends substvar.</p>
<p>This is needed because some Python extensions require strict versioned depends on python3-numpy, and using this helper script is the easiest and most consistent way to get them.</p>
<p>The helper script uses the information stored in /usr/share/numpy3/versions, and the architecture type of the package, to generate the Depends information; for a detailed description of how the dependencies are generated, please refer to /usr/share/doc/python3-numpy/README.DebianMaints .</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/7-debhelper/">debhelper</a></i>(7)</p>
<p>This program is not a part of debhelper (and it's provided by python-numpy).</p>
