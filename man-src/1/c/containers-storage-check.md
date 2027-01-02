---
title: "containers-storage-check(1)"
name: "containers-storage-check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-check/"
description: "containers-storage-check – Check for and remove damaged layers/images/containers"
---

<p>containers-storage-check – Check for and remove damaged layers/images/containers</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage check [-q] [-r [-f]]</code></pre><h2>DESCRIPTION</h2>
<p>Checks layers, images, and containers for identifiable damage.</p>
 <h2>OPTIONS</h2>
<p><b>-f</b></p>

<p>When repairing damage, also remove damaged containers. No effect unless <i>-r</i> is used.</p>

<p><b>-r</b></p>

<p>Attempt to repair damage by removing damaged images and layers. If not specified, damage is reported but not acted upon.</p>

<p><b>-q</b></p>

<p>Perform only checks which are not expected to be time-consuming. This currently skips verifying that a layer which was initialized using a diff can reproduce that diff if asked to.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage check -r -f
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage(1)</p>
