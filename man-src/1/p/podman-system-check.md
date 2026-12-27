---
title: "podman-system-check(1)"
name: "podman-system-check"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-system-check/"
description: "podman-system-check – Perform consistency checks on image and container storage"
---

<p>podman-system-check – Perform consistency checks on image and container storage</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman system check [options]</code></pre><h2>DESCRIPTION</h2>
<p>Perform consistency checks on image and container storage, reporting images and containers which have identified issues.</p>
 <h2>OPTIONS</h2> <h3><b>--force</b>, <b>-f</b></h3>
<p>When attempting to remove damaged images, also remove containers which depend on those images. By default, damaged images which are being used by containers are left alone.</p>

<p>Containers which depend on damaged images do so regardless of which engine created them, but because podman only &quot;knows&quot; how to shut down containers that it started, the effect on still-running containers which were started by other engines is difficult to predict.</p>
 <h3><b>--max</b>, <b>-m</b>=<i>duration</i></h3>
<p>When considering layers which are not used by any images or containers, assume that any layers which are more than <i>duration</i> old are the results of canceled attempts to pull images, and should be treated as though they are damaged.</p>
 <h3><b>--quick</b>, <b>-q</b></h3>
<p>Skip checks which are known to be time-consuming. This will prevent some types of errors from being detected.</p>

<p>The exact checks performed by this option are subject to change.</p>
 <h3><b>--repair</b>, <b>-r</b></h3>
<p>Remove any images which are determined to have been damaged in some way, unless they are in use by containers. Use <b>--force</b> to remove containers which depend on damaged images, and those damaged images, as well.</p>
 <h2>EXAMPLE</h2>
<p>A reasonably quick check:</p>

<pre>podman system check --quick --repair --force
</pre>

<p>A more thorough check:</p>

<pre>podman system check --repair --max=1h --force
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-system(1)</b></p>
 <h2>HISTORY</h2>
<p>April 2024</p>
