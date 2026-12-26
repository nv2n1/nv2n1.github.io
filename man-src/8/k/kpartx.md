---
title: "kpartx(8)"
name: "kpartx"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kpartx/"
description: "kpartx – Create device maps from partition tables."
---

<p>kpartx – Create device maps from partition tables.</p> <h2>SYNOPSIS</h2>
<pre><code>kpartx [-a|-d|-u|-l]
    [-r] [-p] [-f] [-g] [-s|-n]
    [-v] wholedisk</code></pre><h2>DESCRIPTION</h2>
<p>This tool, derived from util-linux' partx, reads partition tables on specified device and create device maps over partitions segments detected. It is called from hotplug upon device maps creation and deletion.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Add partition mappings.</dd> 
<dt><b>-d</b></dt> 
<dd>Delete partition mappings.</dd> 
<dt><b>-u</b></dt> 
<dd>Update partition mappings.</dd> 
<dt><b>-l</b></dt> 
<dd>List partition mappings that would be added -a.</dd> 
<dt><b>-r</b></dt> 
<dd>Read-only partition mappings.</dd> 
<dt><b>-p</b></dt> 
<dd>Set device name-partition number delimiter.</dd> 
<dt><b>-f</b></dt> 
<dd>Force creation of mappings; overrides 'no_partitions' feature.</dd> 
<dt><b>-g</b></dt> 
<dd>Force GUID partition table (GPT).</dd> 
<dt><b>-s</b></dt> 
<dd>Sync mode (Default). Don't return until the partitions are created.</dd> 
<dt><b>-n</b></dt> 
<dd>Nosync mode. Return before the partitions are created.</dd> 
<dt><b>-v</b></dt> 
<dd>Operate verbosely.</dd>
</dl> <h2>EXAMPLE</h2>
<p>To mount all the partitions in a raw disk image:</p>
<dl> 
 
<dd>kpartx -av disk.img</dd>
</dl>
<p>This will output lines such as:</p>
<dl> 
 
<dd>add map loop1p1 (254:4): 0 409597 linear 7:1 3</dd>
</dl>
<p>The <i>loop1p1</i> is the name of a device file under <i>/dev/mapper</i> which you can use to access the partition, for example to fsck it:</p>
<dl> 
 
<dd>fsck /dev/mapper/loop1p1</dd>
</dl>
<p>When you're done, you need to remove the devices:</p>
<dl> 
 
<dd>kpartx -d disk.img</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-multipath/">multipath</a></b>(8) <b><a href="/docs/linux/man/8-multipathd/">multipathd</a></b>(8) <b>hotplug</b>(8)</p> <h2>AUTHORS</h2>
<p>This man page was assembled By Patrick Caulfield for the Debian project.</p>
<p><i>multipath-tools</i> was developed by Christophe Varoqui &lt;christophe.varoqui@opensvc.com&gt; and others.</p>
