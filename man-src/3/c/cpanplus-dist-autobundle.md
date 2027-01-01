---
title: "CPANPLUS::Dist::Autobundle(3)"
name: "cpanplus-dist-autobundle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-dist-autobundle/"
description: "CPANPLUS::Dist::Autobundle – distribution class for installation snapshots"
---

<p>CPANPLUS::Dist::Autobundle – distribution class for installation snapshots</p> <h2>SYNOPSIS</h2>
<pre><code>    $modobj = $cb-&gt;parse_module( module =&gt; 'file://path/to/Snapshot_XXYY.pm' );
    $modobj-&gt;install;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;CPANPLUS::Dist::Autobundle&quot; is a distribution class for installing installation snapshots as created by &quot;CPANPLUS&quot;' &quot;autobundle&quot; command.</p>
<p>All modules as mentioned in the snapshot will be installed on your system.</p>
