---

title: "lshw(1)"
name: "lshw"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lshw/"
description: "lshw – list hardware"
---

<p>lshw – list hardware</p> <h2>SYNOPSIS</h2>
<p>lshw [ -version ]</p><p>lshw [ -help ]</p><p>lshw [ -X ]</p><p>lshw [ [ -html ] [ -short ] [ -xml ] [ -json ] [ -businfo ] ] [ -dump filename ] [ -class class... ] [ -disable test... ] [ -enable test... ] [ -sanitize ] [ -numeric ] [ -quiet ] [ -notime ]</p><h2>DESCRIPTION</h2>
<p><b>lshw</b> is a small tool to extract detailed information on the hardware configuration of the machine. It can report exact memory configuration, firmware version, mainboard configuration, CPU version and speed, cache configuration, bus speed, etc. on DMI-capable x86 or IA-64 systems and on some PowerPC machines (PowerMac G4 is known to work).</p>
<p>It currently supports DMI (x86 and IA-64 only), OpenFirmware device tree (PowerPC only), PCI/AGP, CPUID (x86), IDE/ATA/ATAPI, PCMCIA (only tested on x86), SCSI and USB.</p>
<dl> 
<dt><b>-version</b></dt> 
<dd>Displays the version of <b>lshw</b> and exits.</dd> 
<dt><b>-help</b></dt> 
<dd>Displays the available command line options and quits.</dd> 
<dt><b>-X</b></dt> 
<dd>Launch the X11 GUI (if available).</dd> 
<dt><b>-html</b></dt> 
<dd>Outputs the device tree as an HTML page.</dd> 
<dt><b>-xml</b></dt> 
<dd>Outputs the device tree as an XML tree.</dd> 
<dt><b>-json</b></dt> 
<dd>Outputs the device tree as a JSON object (JavaScript Object Notation).</dd> 
<dt><b>-short</b></dt> 
<dd>Outputs the device tree showing hardware paths, very much like the output of HP-UX's <b>ioscan</b>.</dd> 
<dt><b>-businfo</b></dt> 
<dd>Outputs the device list showing bus information, detailing SCSI, USB, IDE and PCI addresses.</dd> 
<dt><b>-dump </b><i>filename</i><b></b></dt> 
<dd>Display output and dump collected information into a file (SQLite database).</dd> 
<dt><b>-class </b><i>class</i><b></b></dt> 
<dd>Only show the given class of hardware. <i>class</i> can be found using <b>lshw -short</b> or <b>lshw -businfo</b>.</dd> 
<dt><b>-C </b><i>class</i><b></b></dt> 
<dd>Alias for <b>-class</b> <i>class</i>.</dd> 
<dt><b>-enable </b><i>test</i><b></b></dt> 
 
<dt><b>-disable </b><i>test</i><b></b></dt> 
<dd>Enables or disables a test. <i>test</i> can be <b>dmi</b> (for DMI/SMBIOS extensions), <b>device-tree</b> (for OpenFirmware device tree), <b>spd</b> (for memory Serial Presence Detect), <b>memory</b> (for memory-size guessing heuristics), <b>cpuinfo</b> (for kernel-reported CPU detection), <b>cpuid</b> (for CPU detection), <b>pci</b> (for PCI/AGP access), <b>isapnp</b> (for ISA PnP extensions), <b>pcmcia</b> (for PCMCIA/PCCARD), <b>ide</b> (for IDE/ATAPI), <b>usb</b> (for USB devices),<b>scsi</b> (for SCSI) or <b>network</b> (for network interfaces detection).</dd> 
<dt><b>-quiet</b></dt> 
<dd>Don't display status.</dd> 
<dt><b>-sanitize</b></dt> 
<dd>Remove potentially sensitive information from output (IP addresses, serial numbers, etc.).</dd> 
<dt><b>-numeric</b></dt> 
<dd>Also display numeric IDs (for PCI and USB devices).</dd> 
<dt><b>-notime</b></dt> 
<dd>Exclude volatile attributes (timestamps) from output.</dd>
</dl> <h2>BUGS</h2>
<p><b>lshw</b> currently does not detect Firewire(IEEE1394) devices.</p>
<p>Not all architectures supported by GNU/Linux are fully supported (e.g. CPU detection).</p>
<p>&quot;Virtual&quot; SCSI interfaces used for SCSI emulation over IDE are not reported correctly yet.</p> <h2>NOTES</h2>
<p><b>lshw</b> must be run as super user or it will only report partial information.</p> <h2>FILES</h2>
<dl> 
<dt><b>/usr/local/share/pci.ids</b></dt> 
 
<dt><b>/usr/share/pci.ids</b></dt> 
 
<dt><b>/etc/pci.ids</b></dt> 
 
<dt><b>/usr/share/hwdata/pci.ids</b></dt> 
<dd>A list of all known PCI ID's (vendors, devices, classes and subclasses). If compiled with zlib support, lshw will look for <i>pci.ids.gz</i> first, then for <i>pci.ids</i>.</dd> 
<dt><b>/proc/bus/pci/*</b></dt> 
<dd>Used to access the configuration of installed PCI buses and devices.</dd> 
<dt><b>/proc/ide/*</b></dt> 
<dd>Used to access the configuration of installed IDE buses and devices.</dd> 
<dt><b>/proc/scsi/*, /dev/sg*</b></dt> 
<dd>Used to access the configuration of installed SCSI devices.</dd> 
<dt><b>/dev/cpu/*/cpuid</b></dt> 
<dd>Used on x86 platforms to access CPU-specific configuration.</dd> 
<dt><b>/proc/device-tree/*</b></dt> 
<dd>Used on PowerPC platforms to access OpenFirmware configuration.</dd> 
<dt><b>/proc/bus/usb/*</b></dt> 
<dd>Used to access the configuration of installed USB buses and devices.</dd> 
<dt><b>/sys/*</b></dt> 
<dd>Used on 2.6 kernels to access hardware/driver configuration information.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>lshw -short</b></dt> 
<dd>Lists hardware in a compact format.</dd> 
<dt><b>lshw -class disk -class storage</b></dt> 
<dd>Lists all disks and storage controllers in the system.</dd> 
<dt><b>lshw -html -class network</b></dt> 
<dd>Lists all network interfaces in HTML.</dd> 
<dt><b>lshw -disable dmi</b></dt> 
<dd>Don't use DMI to detect hardware.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>/proc/*</i>, <b>linuxinfo</b>(1), <b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b><a href="/docs/linux/man/8-lsusb/">lsusb</a></b>(8)</p> <h2>COPYING</h2>
<p><b>lshw</b> is distributed under the GNU GENERAL PUBLIC LICENSE (GPL) version 2.</p> <h2>AUTHOR</h2>
<p><b>lshw</b> is maintained by Lyonel Vincent &lt;lyonel@ezix.org&gt;.</p> <h2>OTHER INFO</h2>
<p>The webpage for <b>lshw</b> is at <br/> &lt;URL:http://lshw.ezix.org/&gt;</p>
