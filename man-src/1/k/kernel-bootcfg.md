---
title: "kernel-bootcfg(1)"
name: "kernel-bootcfg"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-bootcfg/"
description: "kernel-bootcfg – Show and manage uefi boot entries."
---

<p>kernel-bootcfg – Show and manage uefi boot entries.</p> <h2>DESCRIPTION</h2>
<p>usage: kernel-bootcfg [-h] [-l LEVEL] [--vars FILE] [--show] [-v]</p>
<dl> 
<dt>[--add-uki FILE] [--update-uki FILE] [--remove-uki FILE]</dt> 
<dd>[--cmdline CMDLINE] [--boot-ok] [--update-csv] [--add-uri URI] [--remove-entry NNNN] [--once] [--boot-order POS] [--dry-run] [--title TITLE] [--shim FILE] [--print-loader] [--print-stub-info] [--print-stub-image]</dd>
</dl>
<p>Show and manage uefi boot entries.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-l</b>, <b>--loglevel</b> LEVEL</dt> 
<dd>set loglevel to LEVEL</dd> 
<dt><b>--vars</b> FILE</dt> 
<dd>read edk2 vars from FILE</dd> 
<dt><b>--show</b></dt> 
<dd>print boot configuration</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print more details</dd>
</dl> <h3>update unified kernel image (UKI) boot entries:</h3>
<dl> 
<dt><b>--add-uki</b> FILE</dt> 
<dd>add boot entry for UKI image FILE</dd> 
<dt><b>--update-uki</b> FILE</dt> 
<dd>update boot entry for UKI image FILE</dd> 
<dt><b>--remove-uki</b> FILE</dt> 
<dd>remove boot entry for UKI image FILE</dd> 
<dt><b>--cmdline</b> CMDLINE</dt> 
<dd>override UKIs cmdline when adding boot entry (ignored when Secure Boot is enabled)</dd> 
<dt><b>--boot-ok</b>, <b>--boot-successful</b></dt> 
<dd>boot is successful, add BootCurrent to BootOrder.</dd> 
<dt><b>--update-csv</b></dt> 
<dd>update BOOT.CSV</dd>
</dl> <h3>update other boot entries:</h3>
<dl> 
<dt><b>--add-uri</b> URI</dt> 
<dd>add boot entry to netboot URI</dd> 
<dt><b>--remove-entry</b> NNNN</dt> 
<dd>add remove entry NNNN</dd>
</dl> <h3>options for boot entry updates:</h3>
<dl> 
<dt><b>--once</b>, <b>--boot-next</b></dt> 
<dd>boot added/updated entry once (using BootNext)</dd> 
<dt><b>--boot-order</b> POS</dt> 
<dd>place added/updated entry at POS in BootOrder (0 is first)</dd> 
<dt><b>--dry-run</b></dt> 
<dd>do not actually update the configuration</dd> 
<dt><b>--title</b> TITLE</dt> 
<dd>label the entry with TITLE</dd> 
<dt><b>--shim</b> FILE</dt> 
<dd>use shim binary FILE</dd>
</dl> <h3>print system information:</h3>
<dl> 
<dt><b>--print-loader</b></dt> 
<dd>print boot loader name</dd> 
<dt><b>--print-stub-info</b></dt> 
<dd>print efi stub info</dd> 
<dt><b>--print-stub-image</b></dt> 
<dd>print efi stub image</dd>
</dl> <h2>AUTHOR</h2>
<p>Gerd Hoffmann &lt;kraxel@redhat.com&gt;</p>
