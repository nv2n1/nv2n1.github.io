---
title: "Rex::Virtualization::Docker(3)"
name: "rex-virtualization-docker"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-virtualization-docker/"
description: "Rex::Virtualization::Docker – Docker Virtualization Module"
---

<p>Rex::Virtualization::Docker – Docker Virtualization Module</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage Docker.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Virtualization;
 set virtualization =&gt; "Docker";
 use Data::Dumper;
 print Dumper vm list =&gt; "all";
 print Dumper vm list =&gt; "running";
 print Dumper vm info =&gt; "vm01";
 vm destroy =&gt; "vm01";
 vm delete =&gt; "vm01";
 vm start =&gt; "vm01";
 vm shutdown =&gt; "vm01";
 vm reboot =&gt; "vm01";
 # creating a vm
 my $id = vm create =&gt; "vm01",
    image =&gt; "ubuntu",
    command =&gt; 'echo hello world',
    memory =&gt; 512,
    cpus =&gt; 1,
    links =&gt; ['mysql:db'],
    forward_port =&gt; [8080 =&gt; 80],
    share_folder =&gt; ["hostdir" =&gt; "vmdir"],</code></pre>
