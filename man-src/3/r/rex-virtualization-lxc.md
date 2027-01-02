---
title: "Rex::Virtualization::Lxc(3)"
name: "rex-virtualization-lxc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-virtualization-lxc/"
description: "Rex::Virtualization::Lxc – Linux Containers Virtualization Module"
---

<p>Rex::Virtualization::Lxc – Linux Containers Virtualization Module</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage Linux Containers.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Virtualization;
 set virtualization =&gt; "Lxc";
 use Data::Dumper;
 print Dumper vm list =&gt; "all";
 print Dumper vm list =&gt; "active",
   fancy =&gt; 1,
   format =&gt; 'name,ram';
 print Dumper vm list =&gt; "all",
 fancy =&gt; 1;</code></pre>
