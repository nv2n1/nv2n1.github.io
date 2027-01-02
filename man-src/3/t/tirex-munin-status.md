---
title: "Tirex::Munin::Status(3)"
name: "tirex-munin-status"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tirex-munin-status/"
description: "Tirex::Munin::Status – Parent class for Tirex munin classes using status"
---

<p>Tirex::Munin::Status – Parent class for Tirex munin classes using status</p> <h2>SYNOPSIS</h2>
<pre><code>my $m = Tirex::Munin::Status::SomeSubclass-&gt;new(...) $m-&gt;init();</code></pre><h2>DESCRIPTION</h2>
<p>Parent class for Tirex munin classes using status.</p> <h2>METHODS</h2> <h3>$m-&gt;<b>init_config()</b></h3>
<p>Initialize data source from status in shared memory.</p>
