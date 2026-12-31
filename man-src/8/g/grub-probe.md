---
title: "grub-probe(8)"
name: "grub-probe"
section: "8"
letter: "g"
url: "/docs/linux/man/8-grub-probe/"
description: "grub-probe – probe device information for GRUB"
---

<p>grub-probe – probe device information for GRUB</p> <h2>SYNOPSIS</h2>
<pre><code>grub-probe [OPTION...] [OPTION]... [PATH|DEVICE]</code></pre><h2>DESCRIPTION</h2>
<p>Probe device information for a given path (or device, if the <b>-d</b> option is given).</p>
<dl> 
<dt><b>-0</b></dt> 
<dd>separate items in output using ASCII NUL characters</dd> 
<dt><b>-d</b>, <b>--device</b></dt> 
<dd>given argument is a system device, not a path</dd> 
<dt><b>-m</b>, <b>--device-map</b>=<i>FILE</i></dt> 
<dd>use FILE as the device map [default=/boot/grub/device.map]</dd> 
<dt><b>-t</b>, <b>--target</b>=<i>TARGET</i></dt> 
<dd>print TARGET available targets: abstraction, arc_hints, baremetal_hints, bios_hints, compatibility_hint, cryptodisk_uuid, device, disk, drive, efi_hints, fs, fs_label, fs_uuid, gpt_parttype, hints_string, ieee1275_hints, msdos_parttype, partmap, partuuid, zero_check [default=fs]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print verbose messages (pass twice to enable debug printing).</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-grub@gnu.org&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grub-fstest/">grub-fstest</a></b>(1)</p>
<p>The full documentation for <b>grub-probe</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>grub-probe</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info grub-probe</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
