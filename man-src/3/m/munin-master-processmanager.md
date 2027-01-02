---
title: "Munin::Master::ProcessManager(3)"
name: "munin-master-processmanager"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-master-processmanager/"
description: "Munin::Master::ProcessManager – Manager for parallel execution of Workers."
---

<p>Munin::Master::ProcessManager – Manager for parallel execution of Workers.</p> <h2>SYNOPSIS</h2>
<pre><code> use Munin::Master::ProcessManager;
 my $pm = Munin::Master::ProcessManager-&gt;new(sub {
     my ($res) = @_;
     # Do something with $res ...
 });
 $pm-&gt;add_workers(...);
 $pm-&gt;start_work();</code></pre><h2>DESCRIPTION</h2>
<p>FIX</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>FIX</dd> 
<dt><b>add_workers</b></dt> 
<dd>FIX</dd> 
<dt><b>start_work</b></dt> 
<dd>FIX</dd>
</dl>
