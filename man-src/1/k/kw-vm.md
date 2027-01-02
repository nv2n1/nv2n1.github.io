---
title: "kw-vm(1)"
name: "kw-vm"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-vm/"
description: "kw-vm – Commands to work with QEMU VMs -"
---

<p>kw-vm - Commands to work with QEMU VMs -</p> <h2>SYNOPSIS</h2>
<pre><code>kw vm (-m | --mount) [--alert=(s | v | (sv | vs) | n)]
kw vm (-n | --umount) [--alert=(s | v | (sv | vs) | n)]
kw vm (-u | --up)</code></pre><h2>DESCRIPTION</h2>
<p>Developers that use QEMU Virtual Machine (VM) as their test system usually need to use compound commands to manage their work with the VM. With this idea in mind, kw provides a set of commands to wrap everyday tasks associated with QEMU machines under the <i>vm</i> option.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-m, --mount:</b></dt> 
<dd>This mounts the QEMU image in a specific directory, based on the data available in the <b>vm.config</b> file. Notice that the configuration file has the information about the source image and destination mount point.</dd>
</dl><p><b>Note:</b></p> <p><b>Only run this command after you turn off your VM</b>.</p><dl> 
<dt><b>-n, --umount:</b></dt> 
<dd>This unmounts the previously mounted QEMU image, based on the parameters available in the <b>vm.config</b> file.</dd> 
<dt><b>-u, --up:</b></dt> 
<dd>This starts the QEMU VM based on parameters in the <b>vm.config</b> file.</dd> 
<dt><b>--alert=(s | v | (sv | vs) | n):</b></dt> 

</dl> <dl> 
<dt><b>Defines the alert behaviour upon the command completion.</b></dt> 
<dd> <pre><b>s</b> enables sound notification.
<b>v</b> enables visual notification.
<b>sv</b> or <b>vs</b> enables both.
<b>n</b> (or any other option) disables notifications (this is the default).</pre>  </dd>
</dl>
