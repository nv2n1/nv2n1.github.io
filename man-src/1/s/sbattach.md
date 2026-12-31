---

title: "sbattach(1)"
name: "sbattach"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbattach/"
description: "sbattach – UEFI secure boot detached signature tool"
---

<p>sbattach – UEFI secure boot detached signature tool</p> <h2>SYNOPSIS</h2>
<pre><code>sbattach --attach &lt;sigfile&gt; &lt;efi-boot-image&gt;
sbattach --detach &lt;sigfile&gt; [--remove] &lt;efi-boot-image&gt;
sbattach --remove &lt;efi-boot-image&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Attach or detach a signature file to/from a boot image</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--attach</b> &lt;sigfile&gt;</dt> 
<dd>set &lt;sigfile&gt; as the boot image's signature table</dd> 
<dt><b>--detach</b> &lt;sigfile&gt;</dt> 
<dd>copy the boot image's signature table to &lt;sigfile&gt;</dd> 
<dt><b>--remove</b></dt> 
<dd>remove the boot image's signature table from the original file</dd> 
<dt><b>--signum</b></dt> 
<dd>signature to operate on (defaults to first)</dd>
</dl>
