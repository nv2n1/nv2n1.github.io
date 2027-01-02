---
title: "Munin::Master::Update(3)"
name: "munin-master-update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-update/"
description: "Munin::Master::Update – Contacts Munin Nodes, gathers data from their service data sources, and stores this information in RRD files."
---

<p>Munin::Master::Update – Contacts Munin Nodes, gathers data from their service data sources, and stores this information in RRD files.</p> <h2>SYNOPSIS</h2>
<pre><code> my $update = Munin::Master::Update-&gt;new();
 $update-&gt;run();</code></pre><h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre> my $update = Munin::Master::Update-&gt;new();
    </pre> <p>Constructor.</p> </dd> 
<dt><b>run</b></dt> 
<dd> <pre> $update-&gt;run();
    </pre> <p>This is where all the work gets done.</p> </dd>
</dl>
