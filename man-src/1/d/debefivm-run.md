---
title: "debefivm-run(1)"
name: "debefivm-run"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debefivm-run/"
description: "debefivm-run – Run a virtual machine from an EFI-bootable raw disk image"
---

<p>debefivm-run – Run a virtual machine from an EFI-bootable raw disk image</p> <h2>SYNOPSIS</h2>
<pre><code>-debefivm-run [-a] architecture] [-i image] [-s sshport] [-- qemu options]</code></pre><h2>DESCRIPTION</h2>
<p><b>debefivm-run</b> is essentially a thing wrapper around <b>qemu</b> for running a virtual machine from an UEFI bootable raw disk image. Such an image may be created using <b>debefivm-create</b> or with another image creator, but its use is limited to architectures supporting EFI booting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b> <i>architecture</i>, <b>--architecture</b>=<i>architecture</i></dt> 
<dd>Override the Debian architecture of the provided image. If the image uses architecture-specific type UUIDs for the root partition, the architecture can be detected. Otherwise, the host's architecture is assumed. The images created by <b>debefivm-create</b> employ these UUIDs. The value is used to determine the correct emulator binary as well as suitable EFI firmware.</dd> 
<dt><b>--efi-vars</b>=<i>variablefile</i></dt> 
<dd>EFI variables can be changed and retained across reboots of a virtual machine if a separate variable file is supplied. The passed file is created from a template if absent. If absent, a read-only variable store will be supplied to the virtual machine.</dd> 
<dt><b>-i</b> <i>image</i>, <b>--image</b>=<i>image</i></dt> 
<dd>This option specifies the location of the virtual machine image file. By default <i>vm.img</i> in the working directory is used.</dd> 
<dt><b>--netopt</b>=<i>option</i></dt> 
<dd><b>debefivm-run</b> sets up a user mode network by default. It therefore passes a <b>-netdev</b> option to <b>qemu</b>. Using this option, you can customize the value of that <b>-netdev</b> option. For instance, you can set up additional port forwards by passing e.g. &quot;--netopt hostfwd=:127.0.0.1:8080-:80&quot;. It can be used multiple times.</dd> 
<dt><b>--skip</b>=<i>task</i></dt> 
<dd>Skip a particular task or feature. The option may be specified multiple times or list multiple tasks to be skipped by separating them with a comma. By default, no tasks are skipped. The following tasks may be skipped.</dd>
</dl> <dl> 
<dt><b>network</b></dt> 
<dd>Do not configure a network card. Use this if you want to configure network on your own. This should also be passed in addition to passing &quot;-nic none&quot; when you want to disable networking.</dd> 
<dt><b>rngdev</b></dt> 
<dd>Do not pass a random number generator device.</dd>
</dl> 
<dl> 
<dt><b>--transport</b>=<i>transport</i></dt> 
<dd>When <b>debefivm-run</b> adds devices to <b>qemu</b>, it has to select a transport and it most often guesses <b>pci</b>. When specifying a different machine such as <b>-machine microvm</b>, a different transport such as <b>device</b> may be needed.</dd> 
<dt><b>-s</b> <i>sshport</i>, <b>--sshport</b>=<i>sshport</i></dt> 
<dd>If given, <b>qemu</b> is configured to pass connections to <i>127.0.0.1:sshport</i> to port 22 of the virtual machine. You can connect to your virtual machine without updating your known hosts like this:  <pre>    ssh -o NoHostAuthenticationForLocalhost=yes -p $sshport root@127.0.0.1
    </pre> <p>The option is a shorthand for &quot;--netopt hostfwd=tcp:127.0.0.1:sshport-:22&quot;.</p> </dd> 
<dt><b>--</b> <i>qemu options</i></dt> 
<dd>All options beyond a double dash are passed to <b>qemu</b>. This can be used to configure additional hardware components. One possible use of this method is passing <b>-snapshot</b> to avoid modifying the virtual machine image.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>        debefivm-create(1) debvm-run(1) qemu(1)
</pre>
