---
title: "efibootdump(8)"
name: "efibootdump"
section: "8"
letter: "e"
url: "/docs/linux/man/8-efibootdump/"
description: "efibootdump – dump a boot entries from a variable or a file"
---

<p>efibootdump – dump a boot entries from a variable or a file</p> <h2>SYNOPSIS</h2>
<pre><code>efibootdump [-?|--help] [--usage]
[-f &lt;file1&gt; [... -f &lt;fileN&gt;]]
[[-g {guid}] &lt;name0&gt; [... [&lt;nameN&gt;]]]</code></pre><h2>DESCRIPTION</h2>
<p><b>efibootdump</b> is a userspace application used to display individual UEFI boot options, from a file or a UEFI variable. This allows e.g. saved files from efivarfs to be displayed, as well as variables on the running machine.</p>
 <h2>OPTIONS</h2>
<p>The following is a list of options accepted by efibootmgr:</p>
<dl> 
<dt><b>-g | --guid</b> <i>{guid}</i></dt> 
<dd>Any variables specified by name have the specified GUID.</dd> 
<dt><b>-f | --file</b> <i>&lt;file&gt;</i></dt> 
<dd>Read a single boot variable from the specified file.</dd> 
<dt><i>&lt;nameN&gt;</i></dt> 
<dd>Display the specified variable on the local machine. If no GUID is specified, EFI Global Variable is the default.</dd>
</dl> <h2>BUGS</h2>
<p>Please direct any bugs, features, patches, etc. to the Red Hat bootloader team at https://github.com/rhboot/efibootmgr .</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-efibootmgr/">efibootmgr</a>(8)</p>
