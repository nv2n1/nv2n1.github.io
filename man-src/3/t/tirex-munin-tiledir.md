---
title: "Tirex::Munin::Tiledir(3)"
name: "tirex-munin-tiledir"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-munin-tiledir/"
description: "Tirex::Munin::Tiledir – Parent class for Tirex munin classes using tiledir stats"
---

<p>Tirex::Munin::Tiledir – Parent class for Tirex munin classes using tiledir stats</p> <h2>SYNOPSIS</h2>
<pre><code>my $m = Tirex::Munin::Tiledir::SomeSubclass-&gt;new(...) $m-&gt;init();</code></pre><h2>DESCRIPTION</h2>
<p>Parent class for Tirex munin classes using tiledir statistics.</p> <h2>METHODS</h2> <h3>$m-&gt;init_data([ statsfile =&gt; '...' ])</h3>
<p>Initialize data source from stats file. If no stats file is given, 'stats_dir' from the config is used.</p>
