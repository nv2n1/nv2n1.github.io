---
title: "Rex::Virtualization::LibVirt(3)"
name: "rex-virtualization-libvirt"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-virtualization-libvirt/"
description: "Rex::Virtualization::LibVirt – LibVirt Virtualization Module"
---

<p>Rex::Virtualization::LibVirt – LibVirt Virtualization Module</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage LibVirt.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Virtualization;
 set virtualization =&gt; "LibVirt";
 print Dumper vm list =&gt; "all";
 print Dumper vm list =&gt; "running";
 vm destroy =&gt; "vm01";
 vm delete =&gt; "vm01";
 vm start =&gt; "vm01";
 vm shutdown =&gt; "vm01";
 vm reboot =&gt; "vm01";
 vm option =&gt; "vm01",
       max_memory =&gt; 1024*1024,
       memory    =&gt; 512*1024;
 print Dumper vm info =&gt; "vm01";
 # creating a vm on a kvm host
 vm create =&gt; "vm01",
    storage    =&gt; [
      {
        file  =&gt; "/mnt/data/libvirt/images/vm01.img",
        dev   =&gt; "vda",
      }
    ];
 print Dumper vm hypervisor =&gt; "capabilities";</code></pre>
