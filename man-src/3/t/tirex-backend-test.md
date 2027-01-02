---
title: "Tirex::Backend::Test(3)"
name: "tirex-backend-test"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-backend-test/"
description: "Tirex::Backend::Test – Test backend for Tirex"
---

<p>Tirex::Backend::Test – Test backend for Tirex</p> <h2>DESCRIPTION</h2>
<p>This backend creates a checkerboard test pattern for testing the Tirex tile rendering system. It will be called from tirex-backend-manager if you configure it in /etc/tirex/renderer/test.conf.</p>
<p>It has no renderer specific configuration option. There is one renderer specific configuration option for maps called &quot;sleep&quot;. It gives the time in seconds the renderer should sleep before notifying the tirex-master to simulate a longer rendering time.</p> <h2>METHODS</h2> <h3>$backend-&gt;<b>init()</b></h3>
<p>This method initializes things specific to this backend.</p> <h3>$backend-&gt;check_map_config($map)</h3> <h3>$backend-&gt;<b>create_metatile()</b></h3>
<p>Create a metatile.</p>
<p>The metatile will have a checkerboard pattern with the tile numbers and zoom level in each tile and an additional red border around the whole metatile.</p>
