---
title: "debefivm-ukify(1)"
name: "debefivm-ukify"
section: "1"
letter: "d"
url: "/docs/linux/man/1-debefivm-ukify/"
description: "debefivm-ukify – Create Unified Kernel Images for UEFI systems in a similar way to systemd's ukify"
---

<p>debefivm-ukify – Create Unified Kernel Images for UEFI systems in a similar way to systemd's ukify</p> <h2>SYNOPSIS</h2>
<pre><code>debefivm-ukify build --linux=vmlinuz --output=uki.efi [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>debefivm-ukify</b> is a reimplementation of parts of <b>systemd-ukify</b> and mainly meant for backports. Please prefer <b>systemd</b>'s implementation. It only supports the <b>build</b> subcommand, does not implement any functionality related to secure boot and lacks configuration file support. Other than that, it can be used to assemble a linux kernel image, an initrd and an EFI stub image from <b>systemd</b> into an EFI-bootable Unified Kernel Image.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--deb-arch</b>=<i>debian_architecture</i></dt> 
<dd>Set the architecture of the supplied and produced artifacts using Debian's architecture nomenclature. See <b>--efi-arch</b> for another supplying it using the EFI nomenclature instead. This option is not available on the <b>systemd</b> implementation.</dd> 
<dt><b>--devicetree</b>=<i>devicetree_blob</i></dt> 
<dd>Add a device tree file as a dtb section to the generated UKI. There can be at most one device tree.</dd> 
<dt><b>--cmdline</b>=<i>kernel_cmdline</i></dt> 
<dd>Supply extra arguments to be appended to the Linux kernel command line during boot. Can be given given at most once. If the value starts with an <b>@</b>, it is treated as a filename whose contents will be added.</dd> 
<dt><b>--efi-arch</b>=<i>efi_architecture</i></dt> 
<dd>Set the architecture of the supplied and produced artifacts using EFI's architecture nomenclature. See <b>--deb-arch</b> for another supplying it using the Debian nomenclature instead.</dd> 
<dt><b>--initrd</b>=<i>initrd</i></dt> 
<dd>Supply an initrd image to be embedded. There can be at most one initrd.</dd> 
<dt><b>--linux</b>=<i>vmlinuz</i></dt> 
<dd>Supply a Linux kernel image to be embedded. This option must be given exactly once.</dd> 
<dt><b>--os-release</b>=<i>release_information</i></dt> 
<dd>Set the os-release description of in the UKI. Can be given given at most once. If the value starts with an <b>@</b>, it is treated as a filename whose contents will be added.</dd> 
<dt><b>--output</b>=&lt;uki.efi&gt;</dt> 
<dd>Set the name of the resulting UKI image. This option must be given exactly once and the target file must not exist already.</dd> 
<dt><b>--section</b>=&lt;name:value&gt;</dt> 
<dd>Add an arbitrary ELF section to the resulting UKI. If the value starts with an <b>@</b>, it is treated as a filename whose contents will be added. Most image components actually are such ELF sections. For instance <b>--os-release</b>, adds a section named <b>osrel</b>.</dd> 
<dt><b>--stub</b>=<i>efi_stub</i></dt> 
<dd>Supply the location of <b>systemd</b>'s EFI stub image. Unlike the <b>systemd</b> implementation, this option accepts a directory containing stubs named by architecture. By default, stubs will be looked up in <b>/usr/lib/systemd/boot/efi</b>.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print diagnostic information during image conversion. This option is not available on the <b>systemd</b> implementation.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>    ukify(1)
</pre>
