---
title: "lspci(8)"
name: "lspci"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lspci/"
description: "lspci – list all PCI devices"
---

<p>lspci – list all PCI devices</p> <h2>SYNOPSIS</h2>
<pre><code>lspci [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>lspci</b> is a utility for displaying information about PCI buses in the system and devices connected to them.</p>
<p>By default, it shows a brief list of devices. Use the options described below to request either a more verbose output or output intended for parsing by other programs.</p>
<p>If you are going to report bugs in PCI device drivers or in <i>lspci</i> itself, please include output of &quot;lspci -vvx&quot; or even better &quot;lspci -vvxxx&quot; (however, see below for possible caveats).</p>
<p>Some parts of the output, especially in the highly verbose modes, are probably intelligible only to experienced PCI hackers. For exact definitions of the fields, please consult either the PCI specifications or the <b>header.h</b> and <b>/usr/include/linux/pci.h</b> include files.</p>
<p>Access to some parts of the PCI configuration space is restricted to root on many operating systems, so the features of <i>lspci</i> available to normal users are limited. However, <i>lspci</i> tries its best to display as much as available and mark all other information with <i>&lt;access denied&gt;</i> text.</p>
 <h2>OPTIONS</h2> <h3>Basic display modes</h3>
<dl> 
<dt><b>-m</b></dt> 
<dd>Dump PCI device data in a backward-compatible machine readable form. See below for details.</dd> 
<dt><b>-mm</b></dt> 
<dd>Dump PCI device data in a machine readable form for easy parsing by scripts. See below for details.</dd> 
<dt><b>-t</b></dt> 
<dd>Show a tree-like diagram containing all buses, bridges, devices and connections between them.  </dd>
</dl> <h3>Display options</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>Be verbose and display detailed information about all devices.</dd> 
<dt><b>-vv</b></dt> 
<dd>Be very verbose and display more details. This level includes everything deemed useful.</dd> 
<dt><b>-vvv</b></dt> 
<dd>Be even more verbose and display everything we are able to parse, even if it doesn't look interesting at all (e.g., undefined memory regions).</dd> 
<dt><b>-k</b></dt> 
<dd>Show kernel drivers handling each device and also kernel modules capable of handling it. Turned on by default when <b>-v</b> is given in the normal mode of output. (Currently works only on Linux with kernel 2.6 or newer.)</dd> 
<dt><b>-x</b></dt> 
<dd>Show hexadecimal dump of the standard part of the configuration space (the first 64 bytes or 128 bytes for CardBus bridges).</dd> 
<dt><b>-xxx</b></dt> 
<dd>Show hexadecimal dump of the whole PCI configuration space. It is available only to root as several PCI devices <b>crash</b> when you try to read some parts of the config space (this behavior probably doesn't violate the PCI standard, but it's at least very stupid). However, such devices are rare, so you needn't worry much.</dd> 
<dt><b>-xxxx</b></dt> 
<dd>Show hexadecimal dump of the extended (4096-byte) PCI configuration space available on PCI-X 2.0 and PCI Express buses.</dd> 
<dt><b>-b</b></dt> 
<dd>Bus-centric view. Show all IRQ numbers and addresses as seen by the cards on the PCI bus instead of as seen by the kernel.</dd> 
<dt><b>-D</b></dt> 
<dd>Always show PCI domain numbers. By default, lspci suppresses them on machines which have only domain 0.</dd> 
<dt><b>-P</b></dt> 
<dd>Identify PCI devices by path through each bridge, instead of by bus number.</dd> 
<dt><b>-PP</b></dt> 
<dd>Identify PCI devices by path through each bridge, showing the bus number as well as the device number.  </dd>
</dl> <h3>Options to control resolving IDs to names</h3>
<dl> 
<dt><b>-n</b></dt> 
<dd>Show PCI vendor and device codes as numbers instead of looking them up in the PCI ID list.</dd> 
<dt><b>-nn</b></dt> 
<dd>Show PCI vendor and device codes as both numbers and names.</dd> 
<dt><b>-q</b></dt> 
<dd>Use DNS to query the central PCI ID database if a device is not found in the local <b>pci.ids</b> file. If the DNS query succeeds, the result is cached in <b>$XDG_CACHE_HOME/pci-ids</b> and it is recognized in subsequent runs even if <b>-q</b> is not given any more. Please use this switch inside automated scripts only with caution to avoid overloading the database servers.</dd> 
<dt><b>-qq</b></dt> 
<dd>Same as <b>-q</b>, but the local cache is reset.</dd> 
<dt><b>-Q</b></dt> 
<dd>Query the central database even for entries which are recognized locally. Use this if you suspect that the displayed entry is wrong.  </dd>
</dl> <h3>Options for selection of devices</h3>
<dl> 
<dt><b>-s [[[[&lt;domain&gt;]:]&lt;bus&gt;]:][&lt;device&gt;][.[&lt;func&gt;]]</b></dt> 
<dd>Show only devices in the specified domain (in case your machine has several host bridges, they can either share a common bus number space or each of them can address a PCI domain of its own; domains are numbered from 0 to ffff), bus (0 to ff), device (0 to 1f) and function (0 to 7). Each component of the device address can be omitted or set to &quot;*&quot;, both meaning &quot;any value&quot;. All numbers are hexadecimal. E.g., &quot;0:&quot; means all devices on bus 0, &quot;0&quot; means all functions of device 0 on any bus, &quot;0.3&quot; selects third function of device 0 on all buses and &quot;.4&quot; shows only the fourth function of each device.</dd> 
<dt><b>-d [&lt;vendor&gt;]:[&lt;device&gt;][:&lt;class&gt;[:&lt;prog-if&gt;]]</b></dt> 
<dd>Show only devices with specified vendor, device, class ID, and programming interface. The IDs are given in hexadecimal and may be omitted or given as &quot;*&quot;, both meaning &quot;any value&quot;. The class ID can contain &quot;x&quot; characters which stand for &quot;any digit&quot;.</dd>
</dl>
<p>When <b>-s</b> and <b>-d</b> are combined, only devices that match both criteria are selected. When the same option is used multiple times, the rightmost one overrides the others and a warning is produced.</p>
 <h3>Other options</h3>
<dl> 
<dt><b>-i &lt;file&gt;</b></dt> 
<dd>Use <b>&lt;file&gt;</b> as the PCI ID list instead of /usr/share/misc/pci.ids.</dd> 
<dt><b>-p &lt;file&gt;</b></dt> 
<dd>Use <b>&lt;file&gt;</b> as the map of PCI IDs handled by kernel modules. By default, lspci uses /lib/modules/<i>kernel_version</i>/modules.pcimap. Applies only to Linux systems with recent enough module tools.</dd> 
<dt><b>-M</b></dt> 
<dd>Invoke bus mapping mode which performs a thorough scan of all PCI devices, including those behind misconfigured bridges, etc. This option gives meaningful results only with a direct hardware access mode, which usually requires root privileges. By default, the bus mapper scans domain. You can use the <b>-s</b> option to select a different domain.</dd> 
<dt><b>--version</b></dt> 
<dd>Shows <i>lspci</i> version. This option should be used stand-alone.  </dd>
</dl> <h3>PCI access options</h3>
<p>The PCI utilities use the PCI library to talk to PCI devices (see <b><a href="/docs/linux/man/7-pcilib/">pcilib</a></b>(7) for details). You can use the following options to influence its behavior:</p>
<dl> 
<dt><b>-A &lt;method&gt;</b></dt> 
<dd>The library supports a variety of methods to access the PCI hardware. By default, it uses the first access method available, but you can use this option to override this decision. See <b>-A help</b> for a list of available methods and their descriptions.</dd> 
<dt><b>-O &lt;param&gt;=&lt;value&gt;</b></dt> 
<dd>The behavior of the library is controlled by several named parameters. This option sets the value of any of the parameters. Use <b>-O help</b> for a list of known parameters and their default values.</dd> 
<dt><b>-H1</b></dt> 
<dd>Use direct hardware access via Intel configuration mechanism 1. (This is a shorthand for <b>-A intel-conf1</b>.)</dd> 
<dt><b>-H2</b></dt> 
<dd>Use direct hardware access via Intel configuration mechanism 2. (This is a shorthand for <b>-A intel-conf2</b>.)</dd> 
<dt><b>-F &lt;file&gt;</b></dt> 
<dd>Instead of accessing real hardware, read the list of devices and values of their configuration registers from the given file produced by an earlier run of lspci -x. If <i>file</i> is a single dash (<b>-</b>), read the contents from stdin.</dd>
<dd>This is very useful for analysis of user-supplied bug reports, because you can display the hardware configuration in any way you want without disturbing the user with requests for more dumps.</dd></dl>
<dl> 
<dt><b>-G</b></dt> 
<dd>Increase debug level of the library.  </dd>
</dl> <h2>MACHINE READABLE OUTPUT</h2>
<p>If you intend to process the output of lspci automatically, please use one of the machine-readable output formats (<b>-m</b>, <b>-vm</b>, <b>-vmm</b>) described in this section. All other formats are likely to change between versions of lspci.</p>

<p>All numbers are always printed in hexadecimal. If you want to process numeric IDs instead of names, please add the <b>-n</b> switch.</p>
 <h3>Simple format (-m)</h3>
<p>In the simple format, each device is described on a single line, which is formatted as parameters suitable for passing to a shell script, i.e., values separated by whitespaces, quoted and escaped if necessary. Some of the arguments are positional: slot, class, vendor name, device name, subsystem vendor name and subsystem name (the last two are empty if the device has no subsystem); the remaining arguments are option-like:</p>

<dl> 
<dt><b>-r</b><i>rev</i></dt> 
<dd>Revision number.  </dd> 
<dt><b>-p</b><i>progif</i></dt> 
<dd>Programming interface.  </dd>
</dl>
<p>The relative order of positional arguments and options is undefined. New options can be added in future versions, but they will always have a single argument not separated from the option by any spaces, so they can be easily ignored if not recognized.</p>
 <h3>Verbose format (-vmm)</h3>
<p>The verbose output is a sequence of records separated by blank lines. Each record describes a single device by a sequence of lines, each line containing a single `<i>tag</i>: <i>value</i>' pair. The <i>tag</i> and the <i>value</i> are separated by a single tab character. Neither the records nor the lines within a record are in any particular order. Tags are case-sensitive.</p>

<p>The following tags are defined:</p>

<dl> 
<dt><b>Slot</b></dt> 
<dd>The name of the slot where the device resides ([<i>domain</i>:]<i>bus</i>:<i>device</i>.<i>function</i>). This tag is always the first in a record.  </dd> 
<dt><b>Class</b></dt> 
<dd>Name of the class.  </dd> 
<dt><b>Vendor</b></dt> 
<dd>Name of the vendor.  </dd> 
<dt><b>Device</b></dt> 
<dd>Name of the device.  </dd> 
<dt><b>SVendor</b></dt> 
<dd>Name of the subsystem vendor (optional).  </dd> 
<dt><b>SDevice</b></dt> 
<dd>Name of the subsystem (optional).  </dd> 
<dt><b>PhySlot</b></dt> 
<dd>The physical slot where the device resides (optional, Linux only).  </dd> 
<dt><b>Rev</b></dt> 
<dd>Revision number (optional).  </dd> 
<dt><b>ProgIf</b></dt> 
<dd>Programming interface (optional).  </dd> 
<dt><b>Driver</b></dt> 
<dd>Kernel driver currently handling the device (optional, Linux only).  </dd> 
<dt><b>Module</b></dt> 
<dd>Kernel module reporting that it is capable of handling the device (optional, Linux only). Multiple lines with this tag can occur.  </dd> 
<dt><b>NUMANode</b></dt> 
<dd>NUMA node this device is connected to (optional, Linux only).  </dd> 
<dt><b>IOMMUGroup</b></dt> 
<dd>IOMMU group that this device is part of (optional, Linux only).  </dd>
</dl>
<p>New tags can be added in future versions, so you should silently ignore any tags you don't recognize.</p>
 <h3>Backward-compatible verbose format (-vm)</h3>
<p>In this mode, lspci tries to be perfectly compatible with its old versions. It's almost the same as the regular verbose format, but the <b>Device</b> tag is used for both the slot and the device name, so it occurs twice in a single record. Please avoid using this format in any new code.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/share/misc/pci.ids</b></dt> 
<dd>A list of all known PCI IDs (vendors, devices, classes and subclasses). Maintained at https://pci-ids.ucw.cz/, use the <b>update-pciids</b> utility to download the most recent version.</dd> 
<dt><b>/usr/share/misc/pci.ids.gz</b></dt> 
<dd>If lspci is compiled with support for compression, this file is tried before pci.ids.</dd> 
<dt><b>$XDG_CACHE_HOME/pci-ids</b></dt> 
<dd>All IDs found in the DNS query mode are cached in this file.  </dd>
</dl> <h2>BUGS</h2>
<p>Sometimes, lspci is not able to decode the configuration registers completely. This usually happens when not enough documentation was available to the authors. In such cases, it at least prints the <b>&lt;?&gt;</b> mark to signal that there is potentially something more to say. If you know the details, patches will be of course welcome.</p>
<p>Access to the extended configuration space is currently supported only by the <b>linux_sysfs</b> back-end.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setpci/">setpci</a></b>(8), <b><a href="/docs/linux/man/5-pci-ids/">pci.ids</a></b>(5), <b><a href="/docs/linux/man/8-update-pciids/">update-pciids</a></b>(8), <b><a href="/docs/linux/man/7-pcilib/">pcilib</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>The PCI Utilities are maintained by Martin Mares &lt;mj@ucw.cz&gt;.</p>
