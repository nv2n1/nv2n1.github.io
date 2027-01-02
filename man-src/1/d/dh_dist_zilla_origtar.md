---
title: "dh_dist_zilla_origtar(1)"
name: "dh_dist_zilla_origtar"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_dist_zilla_origtar/"
description: "dh_dist_zilla_origtar – debhelper add-on to generate an upstream tar ball"
---

<p>dh_dist_zilla_origtar – debhelper add-on to generate an upstream tar ball</p> <h2>DESCRIPTION</h2>
<p>dh_dist_zilla_origtar is the backend for the dh-dist-zilla's &quot;dh get-orig-source&quot; target to generate minimal upstream tar-balls suitable for use with dh-dist-zilla.</p>
<p>It runs &quot;dzil clean&quot; by default before creating the tar ball.</p> <h2>OPTIONS</h2>
<p>&quot;--pristine-tar&quot;: Also commit generated upstream tar ball to pristine-tar branch using pristine-tar.</p>
<p>&quot;--no-clean&quot;: Don't run &quot;dzil clean&quot; before creating the tar ball.</p>
<p>Options before &quot;--&quot; are used by debhelper. Options after &quot;--&quot; are passed on to &quot;tar&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dh/">dh</a></b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>dh-dist-zilla</b>(7)</p> <h2>AUTHOR</h2>
<p>Axel Beckert &lt;abe@debian.org&gt;</p>
