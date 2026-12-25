---
title: "setpci(8)"
name: "setpci"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setpci/"
description: "setpci – configure PCI devices"
---

<p>setpci – configure PCI devices</p> <h2>SYNOPSIS</h2>
<pre><code>setpci [options] devices
  operations...</code></pre><h2>DESCRIPTION</h2>
<p><b>setpci</b> is a utility for querying and configuring PCI devices.</p>
<p>All numbers are entered in hexadecimal notation.</p>
<p>Root privileges are necessary for almost all operations, excluding reads of the standard header of the configuration space on some operating systems. Please see <b><a href="/docs/linux/man/8-lspci/">lspci</a>(8)</b> for details on access rights.</p>
 <h2>OPTIONS</h2> <h3>General options</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>Tells <i>setpci</i> to be verbose and display detailed information about configuration space accesses.</dd> 
<dt><b>-f</b></dt> 
<dd>Tells <i>setpci</i> not to complain when there's nothing to do (when no devices are selected). This option is intended for use in widely-distributed configuration scripts where it's uncertain whether the device in question is present in the machine or not.</dd> 
<dt><b>-D</b></dt> 
<dd>`Demo mode' -- don't write anything to the configuration registers. It's useful to try <b>setpci -vD</b> to verify that your complex sequence of <b>setpci</b> operations does what you think it should do.</dd> 
<dt><b>-r</b></dt> 
<dd>Avoids bus scan if each operation selects a specific device (uses the <b>-s</b> selector with specific domain, bus, slot, and function). This is faster, but if the device does not exist, it fails instead of matching an empty set of devices.</dd> 
<dt><b>--version</b></dt> 
<dd>Show <i>setpci</i> version. This option should be used stand-alone.</dd> 
<dt><b>--help</b></dt> 
<dd>Show detailed help on available options. This option should be used stand-alone.</dd> 
<dt><b>--dumpregs</b></dt> 
<dd>Show a list of all known PCI registers and capabilities. This option should be used stand-alone.  </dd>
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
<dt><b>-G</b></dt> 
<dd>Increase debug level of the library.  </dd>
</dl> <h2>DEVICE SELECTION</h2>
<p>Before each sequence of operations you need to select which devices you wish that operation to affect.</p>
<dl> 
<dt><b>-s [[[[&lt;domain&gt;]:]&lt;bus&gt;]:][&lt;slot&gt;][.[&lt;func&gt;]]</b></dt> 
<dd>Consider only devices in the specified domain (in case your machine has several host bridges, they can either share a common bus number space or each of them can address a PCI domain of its own; domains are numbered from 0 to ffff), bus (0 to ff), slot (0 to 1f) and function (0 to 7). Each component of the device address can be omitted or set to &quot;*&quot;, both meaning &quot;any value&quot;. All numbers are hexadecimal. E.g., &quot;0:&quot; means all devices on bus 0, &quot;0&quot; means all functions of device 0 on any bus, &quot;0.3&quot; selects third function of device 0 on all buses and &quot;.4&quot; matches only the fourth function of each device.</dd> 
<dt><b>-d [&lt;vendor&gt;]:[&lt;device&gt;][:&lt;class&gt;[:&lt;prog-if&gt;]]</b></dt> 
<dd>Select devices with specified vendor, device, class ID, and programming interface. The IDs are given in hexadecimal and may be omitted or given as &quot;*&quot;, both meaning &quot;any value&quot;. The class ID can contain &quot;x&quot; characters which stand for &quot;any digit&quot;.</dd>
</dl>
<p>When <b>-s</b> and <b>-d</b> are combined, only devices that match both criteria are selected. When the same option is used multiple times, the rightmost one overrides the others and a warning is produced.</p>
 <h2>OPERATIONS</h2>
<p>There are two kinds of operations: reads and writes. To read a register, just specify its name. Writes have the form <i>name</i>=<i>value</i>,<i>value</i>... where each <i>value</i> is either a hexadecimal number or an expression of type <i>data</i>:<i>mask</i> where both <i>data</i> and <i>mask</i> are hexadecimal numbers. In the latter case, only the bits corresponding to binary ones in the <i>mask</i> are changed (technically, this is a read-modify-write operation).</p>

<p>There are several ways to identify a register:</p>
<ul> <li>Tell its address in hexadecimal.</li> <li>Spell its name. Setpci knows the names of all registers in the standard configuration headers. Use `<b>setpci --dumpregs</b>' to get the complete list. See PCI bus specifications for the precise meaning of these registers or consult <b>header.h</b> or <b>/usr/include/pci/pci.h</b> for a brief sketch.</li> <li>If the register is a part of a PCI capability, you can specify the name of the capability to get the address of its first register. See the names starting with `CAP_' or `ECAP_' in the <b>--dumpregs</b> output.</li> <li>If the name of the capability is not known to <b>setpci</b>, you can refer to it by its number in the form CAP<b>id</b> or ECAP<b>id</b>, where <b>id</b> is the numeric identifier of the capability in hexadecimal.</li> <li>Each of the previous formats can be followed by <b>+offset</b> to add an offset (a hex number) to the address. This feature can be useful for addressing of registers living within a capability, or to modify parts of standard registers.</li> <li>To choose how many bytes (1, 2, or 4) should be transferred, you should append a width specifier <b>.B</b>, <b>.W</b>, or <b>.L</b>. The width can be omitted if you are referring to a register by its name and the width of the register is well known.</li> <li>Finally, if a capability exists multiple times you can choose which one to target using <b>@number</b>. Indexing starts at 0.  </li>
</ul>
<p>All names of registers and width specifiers are case-insensitive.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>COMMAND</dt> 
<dd>asks for the word-sized command register.</dd> 
<dt>4.w</dt> 
<dd>is a numeric address of the same register.</dd> 
<dt>COMMAND.l</dt> 
<dd>asks for a 32-bit word starting at the location of the command register, i.e., the command and status registers together.</dd> 
<dt>VENDOR_ID+1.b</dt> 
<dd>specifies the upper byte of the vendor ID register (remember, PCI is little-endian).</dd> 
<dt>CAP_PM+2.w</dt> 
<dd>corresponds to the second word of the power management capability.</dd> 
<dt>ECAP108.l</dt> 
<dd>asks for the first 32-bit word of the extended capability with ID 0x108.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b><a href="/docs/linux/man/7-pcilib/">pcilib</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>The PCI Utilities are maintained by Martin Mares &lt;mj@ucw.cz&gt;.</p>
