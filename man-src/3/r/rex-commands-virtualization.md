---
title: "Rex::Commands::Virtualization(3)"
name: "rex-commands-virtualization"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rex-commands-virtualization/"
description: "Rex::Commands::Virtualization – Virtualization module"
---

<p>Rex::Commands::Virtualization – Virtualization module</p> <h2>DESCRIPTION</h2>
<p>With this module you can manage your virtualization.</p>
<p>Version &lt;= 1.0: All these functions will not be reported.</p>
<p>All these functions are not idempotent.</p> <h2>SYNOPSIS</h2>
<pre><code> use Rex::Commands::Virtualization;
 set virtualization =&gt; "LibVirt";
 set virtualization =&gt; "VBox";
 use Data::Dumper;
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
 print Dumper vm hypervisor =&gt; "capabilities";</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>vm($action =&gt; $name, %option)</h3>
<p>This module only exports the <i>vm</i> function. You can manage everything with this function.</p> <h2>EXAMPLES</h2> <h3>Creating a Virtual Machine</h3>
<p>Create a (VirtualBox) VM named &quot;vm01&quot; with 512 MB ram and 1 cpu. One harddrive, 10 GB in size being a file on disk. With a cdrom as an iso image and a natted network. The bootorder is set to &quot;dvd&quot;.</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    storage    =&gt; [
      {
        file  =&gt; &quot;/mnt/data/vbox/vm01.img&quot;,
        size  =&gt; &quot;10G&quot;,
      },
      {
        file =&gt; &quot;/mnt/iso/debian6.iso&quot;,
      }
    ],
    memory =&gt; 512,
    type =&gt; &quot;Linux26&quot;,
    cpus =&gt; 1,
    boot =&gt; &quot;dvd&quot;;
</pre>
<p>Create a (KVM) VM named &quot;vm01&quot; with 512 MB ram and 1 cpu. One harddrive, 10 GB in size being a file on disk. With a cdrom as an iso image and a bridged network on the bridge virbr0. The Bootorder is set to &quot;cdrom&quot;.</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    boot =&gt; &quot;cdrom&quot;,
    storage    =&gt; [
      {
        size  =&gt; &quot;10G&quot;,
        file  =&gt; &quot;/mnt/data/libvirt/images/vm01.img&quot;,
      },
      {
        file    =&gt; &quot;/mnt/data/iso/debian-6.0.2.1-amd64-netinst.iso&quot;,
      },
    ];
</pre>
<p>This is the same as above, but with all options in use.</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    memory  =&gt; 512*1024,
    cpus    =&gt; 1,
    arch    =&gt; &quot;x86_64&quot;,
    boot    =&gt; &quot;cdrom&quot;,
    clock   =&gt; &quot;utc&quot;,
    emulator =&gt; &quot;/usr/bin/qemu-system-x86_64&quot;,
    on_poweroff =&gt; &quot;destroy&quot;,
    on_reboot  =&gt; &quot;restart&quot;,
    on_crash   =&gt; &quot;restart&quot;,
    storage    =&gt; [
      {  type  =&gt; &quot;file&quot;,
        size  =&gt; &quot;10G&quot;,
        device =&gt; &quot;disk&quot;,
        driver_type =&gt; &quot;qcow2&quot;,      # supports all formats qemu-img supports.
        file  =&gt; &quot;/mnt/data/libvirt/images/vm01.img&quot;,
        dev   =&gt; &quot;vda&quot;,
        bus   =&gt; &quot;virtio&quot;,
        address =&gt; {
          type    =&gt; &quot;pci&quot;,
          domain  =&gt; &quot;0x0000&quot;,
          bus    =&gt; &quot;0x00&quot;,
          slot    =&gt; &quot;0x05&quot;,
          function =&gt; &quot;0x0&quot;,
        },
      },
      {  type    =&gt; &quot;file&quot;,
        device  =&gt; &quot;cdrom&quot;,
        file    =&gt; &quot;/mnt/data/iso/debian-6.0.2.1-amd64-netinst.iso&quot;,
        dev    =&gt; &quot;hdc&quot;,
        bus    =&gt; &quot;ide&quot;,
        readonly =&gt; 1,
        address  =&gt; {
          type     =&gt; &quot;drive&quot;,
          controller =&gt; 0,
          bus      =&gt; 1,
          unit     =&gt; 0,
        },
      },
    ],
    network =&gt; [
      {  type   =&gt; &quot;bridge&quot;,
        bridge  =&gt; &quot;virbr0&quot;,
        model  =&gt; &quot;virtio&quot;,
        address =&gt; {
          type    =&gt; &quot;pci&quot;,
          domain  =&gt; &quot;0x0000&quot;,
          bus    =&gt; &quot;0x00&quot;,
          slot    =&gt; &quot;0x03&quot;,
          function =&gt; &quot;0x0&quot;,
        },
      },
    ],
    serial_devices =&gt; [
      {
        type =&gt; 'tcp',
        host =&gt; '127.0.0.1',
        port =&gt; 12345,
      },
    ];
</pre>
<p>Create a (Xen/HVM) VM named &quot;vm01&quot; with 512 MB ram and 1 cpu. One harddrive, cloned from an existing one.</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    type  =&gt; &quot;hvm&quot;,
    storage    =&gt; [
      {
        file    =&gt; &quot;/mnt/data/libvirt/images/vm01.img&quot;,
        template =&gt; &quot;/mnt/data/libvirt/images/svn01.img&quot;,
      },
    ];
</pre>
<p>This is the same as above, but with all options in use.</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    memory =&gt; 512*1024,
    cpus  =&gt; 1,
    boot  =&gt; &quot;hd&quot;,
    clock  =&gt; &quot;utc&quot;,
    on_poweroff =&gt; &quot;destroy&quot;,
    on_reboot  =&gt; &quot;restart&quot;,
    on_crash   =&gt; &quot;restart&quot;,
    storage    =&gt; [
      {  type  =&gt; &quot;file&quot;,
        size  =&gt; &quot;10G&quot;,
        device =&gt; &quot;disk&quot;,
        file  =&gt; &quot;/mnt/data/libvirt/images/vm01.img&quot;,
        dev   =&gt; &quot;hda&quot;,
        bus   =&gt; &quot;ide&quot;,
        template =&gt; &quot;/mnt/data/libvirt/images/svn01.img&quot;,
      },
      {  type    =&gt; &quot;file&quot;,
        device  =&gt; &quot;cdrom&quot;,
        dev    =&gt; &quot;hdc&quot;,
        bus    =&gt; &quot;ide&quot;,
        readonly =&gt; 1,
      },
    ],
    network =&gt; [
      {  type   =&gt; &quot;bridge&quot;,
        bridge  =&gt; &quot;virbr0&quot;,
      },
    ],
    type =&gt; &quot;hvm&quot;;
</pre>
<p>Create a (Xen/PVM) VM named &quot;vm01&quot; with 512 MB ram and 1 cpu. With one root partition (10GB in size) and one swap parition (1GB in size).</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    type  =&gt; &quot;pvm&quot;,
    storage    =&gt; [
      {
        file   =&gt; &quot;/mnt/data/libvirt/images/domains/vm01/disk.img&quot;,
        dev    =&gt; &quot;xvda2&quot;,
        is_root =&gt; 1,
      },
      {
        file  =&gt; &quot;/mnt/data/libvirt/images/domains/vm01/swap.img&quot;,
        dev   =&gt; &quot;xvda1&quot;,
      },
    ];
</pre>
<p>This is the same as above, but with all options in use.</p>

<pre> vm create =&gt; &quot;vm01&quot;,
    type  =&gt; &quot;pvm&quot;,
    memory =&gt; 512*1024,
    cpus  =&gt; 1,
    clock  =&gt; &quot;utc&quot;,
    on_poweroff =&gt; &quot;destroy&quot;,
    on_reboot  =&gt; &quot;restart&quot;,
    on_crash   =&gt; &quot;restart&quot;,
    os       =&gt; {
      type  =&gt; &quot;linux&quot;,
      kernel =&gt; &quot;/boot/vmlinuz-2.6.32-5-xen-amd64&quot;,
      initrd =&gt; &quot;/boot/initrd.img-2.6.32-5-xen-amd64&quot;,
      cmdline =&gt; &quot;root=/dev/xvda2 ro&quot;,
    },
    storage    =&gt; [
      {  type  =&gt; &quot;file&quot;,
        size  =&gt; &quot;10G&quot;,
        device =&gt; &quot;disk&quot;,
        file  =&gt; &quot;/mnt/data/libvirt/images/domains/vm01/disk.img&quot;,
        dev   =&gt; &quot;xvda2&quot;,
        bus   =&gt; &quot;xen&quot;,
        aio   =&gt; 1, # if you want to use aio
      },
      {  type  =&gt; &quot;file&quot;,
        size  =&gt; &quot;4G&quot;,
        device =&gt; &quot;disk&quot;,
        file  =&gt; &quot;/mnt/data/libvirt/images/domains/vm01/swap.img&quot;,
        dev   =&gt; &quot;xvda1&quot;,
        bus   =&gt; &quot;xen&quot;,
        aio   =&gt; 1, # if you want to use aio
      },
    ],
    network =&gt; [
      {  type   =&gt; &quot;bridge&quot;,
        bridge  =&gt; &quot;virbr0&quot;,
      },
    ];
</pre> <h3>Start/Stop/Destroy</h3>
<p>Start a stopped vm</p>

<pre> vm start =&gt; &quot;name&quot;;
</pre>
<p>Stop a running vm (send shutdown signal)</p>

<pre> vm shutdown =&gt; &quot;name&quot;;
</pre>
<p>Hard Stop a running vm</p>

<pre> vm destroy =&gt; &quot;name&quot;;
</pre> <h3>Delete</h3>
<pre> vm delete =&gt; &quot;name&quot;;
</pre> <h3>Modifying a VM</h3>
<p>Currently you can only modify the memory.</p>

<pre> vm option =&gt; &quot;name&quot;,
      max_memory =&gt; 1024*1024, # in bytes
      memory    =&gt; 512*1024;
</pre> <h3>Request information of a vm</h3>
<pre> vm info =&gt; &quot;name&quot;;
</pre> <h3>Request info from the underlying hypervisor</h3>
<pre> vm hypervisor =&gt; &quot;capabilities&quot;;
</pre>
