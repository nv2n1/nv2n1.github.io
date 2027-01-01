---
title: "hwinfo(8)"
name: "hwinfo"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hwinfo/"
description: "hwinfo – probe for hardware"
---

<p>hwinfo – probe for hardware</p> <h2>SYNOPSIS</h2>
<pre><code>hwinfo [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>hwinfo</b> is used to probe for the hardware present in the system. It can be used to generate a system overview log which can be later used for support.</p> <h2>OPTIONS</h2>
<p>Note that running <b>hwinfo</b> without any options is roughly equivalent to 'hwinfo --all --log=-'.</p>
<dl> 
<dt><b>--&lt;</b><b><i>HARDWARE_ITEM</i></b><b>&gt;</b></dt> 
<dd>This option can be given more than once. Probe for a particular <i>HARDWARE_ITEM</i>. Available hardware items are: <p>all, arch, bios, block, bluetooth, braille, bridge, camera, cdrom, chipcard, cpu, disk, dsl, dvb, fingerprint, floppy, framebuffer, gfxcard, hub, ide, isapnp, isdn, joystick, keyboard, memory, mmc-ctrl, modem, monitor, mouse, netcard, network, partition, pci, pcmcia, pcmcia-ctrl, pppoe, printer, redasd, reallyall, scanner, scsi, smp, sound, storage-ctrl, sys, tape, tv, uml, usb, usb-ctrl, vbe, wlan, xen, zip</p> <p>Note that if this option is missing, no hardware probing will be done!</p> </dd> 
<dt><b>--short</b></dt> 
<dd>Show only a summary. Use this option in addition to a hardware probing option.</dd> 
<dt><b>--listmd</b></dt> 
<dd>Normally hwinfo does not report RAID devices. Add this option to see them.</dd> 
<dt><b>--only </b><i>DEVNAME</i></dt> 
<dd>This option can be given more than once. If you add this option only entries in the device list matching <i>DEVNAME</i> will be shown. Note that you also have to specify --&lt;<i>HARDWARE_ITEM</i>&gt; to trigger any device probing.</dd> 
<dt><b>--save-config </b><i>SPEC</i></dt> 
<dd>Store config for a particular device below /var/lib/hardware. <i>SPEC</i> can be a device name, an UDI, or 'all'. This option must be given in addition to a hardware probing option.</dd> 
<dt><b>--show-config </b><i>UDI</i></dt> 
<dd>Show saved config data for a particular device.</dd> 
<dt><b>--map</b></dt> 
<dd>If disk names have changed (e.g. after a kernel update) this prints a list of disk name mappings. Note that you must have used --save-config at some point before for this can work.</dd> 
<dt><b>--debug </b><i>N</i></dt> 
<dd>Set debug level to <i>N</i>. The debug info is shown only in the log file. If you specify a log file, the debug level is implicitly set to a reasonable value (N is a bitmask of individual flags).</dd> 
<dt><b>--verbose</b></dt> 
<dd>Increase verbosity. Only together with --map.</dd> 
<dt><b>--log </b><i>FILE</i></dt> 
<dd>Write log info to <i>FILE</i>. Don't forget to also specify --&lt;<i>HARDWARE_ITEM</i>&gt; to trigger any device probing.</dd> 
<dt><b>--dump-db </b><i>N</i></dt> 
<dd>Dump hardware data base. <i>N</i> is either 0 for the external data base in /var/lib/hardware, or 1 for the internal data base.</dd> 
<dt><b>--version</b></dt> 
<dd>Print libhd version.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>hwprobe</b> can hold a comma-separated list of probing flags preceded by '+' or '-' to be turned on or off. To get a complete list of supported flags, run 'hwinfo -all' (note: not '--all') and look at the top of the output.</p>
<p>hwinfo also looks at /proc/cmdline for a <b>hwprobe</b> option.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>- show all disks</dt> 
<dd>hwinfo --disk</dd> 
<dt>- just an overview</dt> 
<dd>hwinfo --short --block</dd> 
<dt>- show a particular disk</dt> 
<dd>hwinfo --disk --only /dev/sdb</dd> 
<dt>- save disk config state</dt> 
<dd>hwinfo --disk --save-config=all</dd> 
<dt>- try 4 graphics card ports for monitor data (default: 3)</dt> 
<dd>hwprobe=bios.ddc.ports=4 hwinfo --monitor</dd> 
<dt>- monitor detection runs the Video BIOS to get the monitor data; dump a complete BIOS code execution trace to the log</dt> 
<dd>hwprobe=bios.ddc.ports=1,x86emu=trace:dump:trace.only=0:dump.only=0 hwinfo --monitor --log=foo</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/var/lib/hardware/hd.ids</b></dt> 
<dd>External hardware data base (in readable text form). Try the --dump-db option to see the format.</dd> 
<dt><b>/var/lib/hardware/udi</b></dt> 
<dd>Directory where persistent config data are stored (see --save-config option).</dd>
</dl> <h2>BUGS</h2>
<p>Not all hardware can be detected.</p> <h2>SEE ALSO</h2>
<p>More documentation in /usr/share/doc/packages/hwinfo. <br/> Source repository: git://git.opensuse.org/projects/hwinfo.git.</p>
