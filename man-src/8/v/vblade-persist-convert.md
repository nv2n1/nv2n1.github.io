---
title: "vblade-persist-convert(8)"
name: "vblade-persist-convert"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vblade-persist-convert/"
description: "vblade-persist-convert – convert vblade-persist export configurations"
---

<p>vblade-persist-convert – convert vblade-persist export configurations</p> <h2>SYNOPSIS</h2>
<p>Usage:</p><pre><code>    vblade-persist-convert [&lt;vblade-directory&gt; [ &lt;runit-directory&gt;]]</code></pre><p>Beware: The order is "destination", "source", assuming the first is the one that’s overridden more often, for e.g. a pre-flight check.</p><h2>OPTIONS</h2>
<p>The &lt;runit-directory&gt; defaults to /var/lib/vblade-persist/vblades/, the &lt;vblade-directory&gt; to /etc/vblade.conf.d/.</p> <h2>DESCRIPTION</h2>
<p>This program eases transition of vblade exports from the runit sniplets provided by vblade-persist(1) to the configuration files managed by vblade(8). The subdirectory names in &lt;runit-directory&gt;, consisting of shelf and slot name, are re-used as configuration file name, prefixed with &quot;vblade.persist.&quot;. No configuration item should get lost.</p> <h2>AUTHOR</h2>
<p>This manpage was written for the Debian project by Christoph Biedl <i></i> &lt;debian.axhn@manchmal.in-ulm.de&gt; but may be used by others.</p>
