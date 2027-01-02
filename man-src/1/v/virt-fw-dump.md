---
title: "virt-fw-dump(1)"
name: "virt-fw-dump"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-fw-dump/"
description: "virt-fw-dump – Dump EFI firmware volumes and EFI variable stores."
---

<p>virt-fw-dump – Dump EFI firmware volumes and EFI variable stores.</p> <h2>DESCRIPTION</h2>
<p>The virt-fw-dump utility prints the structure and content of edk2 firmware volumes to stdout.</p>
<p>usage: virt-fw-dump [-h] [-i FILE] [--all] [--volumes] [--modules] [--meta]</p>
<dl> 
 
<dd>[--volume-hashes]</dd>
</dl>
<p>Dump EFI firmware volumes and EFI variable stores.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--input</b> FILE</dt> 
<dd>dump firmware volume FILE</dd> 
<dt><b>--all</b></dt> 
<dd>print everything (default)</dd> 
<dt><b>--volumes</b></dt> 
<dd>print firmware volumes</dd> 
<dt><b>--modules</b></dt> 
<dd>print included modules</dd> 
<dt><b>--meta</b>, <b>--ovmf-meta</b></dt> 
<dd>decode ovmf metadata (in reset vector)</dd> 
<dt><b>--volume-hashes</b></dt> 
<dd>print volume hashes</dd>
</dl> <h2>EXAMPLES</h2>
<p>virt-fw-dump --input /usr/share/edk2/ovmf/OVMF_CODE.fd</p> <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
