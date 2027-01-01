---
title: "xl-pci-configuration(5)"
name: "xl-pci-configuration"
section: "5"
letter: "x"
url: "/docs/linux/man/5-xl-pci-configuration/"
description: "xl-pci-configuration – XL PCI Configuration Syntax"
---

<p>xl-pci-configuration – XL PCI Configuration Syntax</p> <h2>SYNTAX</h2>
<p>This document specifies the format for <b>BDF</b> and <b>PCI_SPEC_STRING</b> which are used by the <b>xl.cfg</b>(5) pci configuration option, and related <b><a href="/docs/linux/man/1-xl/">xl</a></b>(1) commands.</p>
<p>A <b>BDF</b> has the following form:</p>

<pre>    [DDDD:]BB:SS.F
</pre>
<p><b>DDDD</b> is the domain number, <b>BB</b> is the bus number, <b>SS</b> is the device (or slot) number, and <b>F</b> is the function number. This is the same scheme as used in the output of <b>lspci</b>(1) for the device in question. By default <b>lspci</b>(1) will omit the domain (<b>DDDD</b>) if it is zero and hence a zero value for domain may also be omitted when specifying a <b>BDF</b>.</p>
<p>Each <b>PCI_SPEC_STRING</b> has the one of the forms:</p>

<pre>    [&lt;bdf&gt;[@&lt;vslot&gt;,][&lt;key&gt;=&lt;value&gt;,]*
    [&lt;key&gt;=&lt;value&gt;,]*
</pre>
<p>For example, these strings are equivalent:</p>

<pre>    36:00.0@20,seize=1
    36:00.0,vslot=20,seize=1
    bdf=36:00.0,vslot=20,seize=1
</pre>
<p>More formally, the string is a series of comma-separated keyword/value pairs, flags and positional parameters. Parameters which are not bare keywords and which do not contain &quot;=&quot; symbols are assigned to the positional parameters, in the order specified below. The positional parameters may also be specified by name.</p>
<p>Each parameter may be specified at most once, either as a positional parameter or a named parameter. Default values apply if the parameter is not specified, or if it is specified with an empty value (whether positionally or explicitly).</p>
<p><b>NOTE</b>: In context of <b>xl pci-detach</b> (see <b><a href="/docs/linux/man/1-xl/">xl</a></b>(1)), parameters other than <b>bdf</b> or <b>name</b> will be ignored.</p> <h2>Positional Parameters</h2>
<dl> 
<dt><b>bdf</b>=<i>BDF</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>This identifies the PCI device from the host perspective. <p>In the context of a <b>PCI_SPEC_STRING</b> you may specify the function (<b>F</b>) as <b>*</b> to indicate all functions of a multi-function device.</p> </dd> 
<dt>Default Value</dt> 
<dd>None. This parameter is mandatory in its positional form. As a non-positional parameter it is also mandatory unless a <b>name</b> parameter is present, in which case <b>bdf</b> must not be present since the <b>name</b> will be used to find the <b>bdf</b> in the list of assignable devices. See <b><a href="/docs/linux/man/1-xl/">xl</a></b>(1) for more information on naming assignable devices.</dd>
</dl> 
<dl> 
<dt><b>vslot</b>=<i>NUMBER</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies the virtual slot (device) number where the guest will see this device. For example, running <b>lspci</b>(1) in a Linux guest where <b>vslot</b> was specified as 8 would identify the device as &quot;00:08.0&quot;. Virtual domain and bus numbers are always 0. <p><b>NOTE:</b> This parameter is always parsed as a hexadecimal value.</p> </dd> 
<dt>Default Value</dt> 
<dd>None. This parameter is not mandatory. An available <b>vslot</b> will be selected if this parameter is not specified.</dd>
</dl>  <h2>Other Parameters and Flags</h2>
<dl> 
<dt><b>permissive</b>=<i>BOOLEAN</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>By default pciback only allows PV guests to write &quot;known safe&quot; values into PCI configuration space, likewise QEMU (both qemu-xen and qemu-xen-traditional) imposes the same constraint on HVM guests. However, many devices require writes to other areas of the configuration space in order to operate properly. This option tells the backend (pciback or QEMU) to allow all writes to the PCI configuration space of this device by this domain. <p><b>This option should be enabled with caution:</b> it gives the guest much more control over the device, which may have security or stability implications. It is recommended to only enable this option for trusted VMs under administrator's control.</p> </dd> 
<dt>Default Value</dt> 
<dd>0</dd>
</dl> 
<dl> 
<dt><b>msitranslate</b>=<i>BOOLEAN</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Specifies that MSI-INTx translation should be turned on for the PCI device. When enabled, MSI-INTx translation will always enable MSI on the PCI device regardless of whether the guest uses INTx or MSI.</dd> 
<dt>Default Value</dt> 
<dd>Some device drivers, such as NVIDIA's, detect an inconsistency and do not function when this option is enabled. Therefore the default is false (0).</dd>
</dl> 
<dl> 
<dt><b>seize</b>=<i>BOOLEAN</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>Tells <b><a href="/docs/linux/man/1-xl/">xl</a></b>(1) to automatically attempt to make the device assignable to guests if that has not already been done by the <b>pci-assignable-add</b> command. <p><b>WARNING:</b> If you set this option, xl will gladly re-assign a critical system device, such as a network or a disk controller being used by dom0 without confirmation. Please use with care.</p> </dd> 
<dt>Default Value</dt> 
<dd>0</dd>
</dl> 
<dl> 
<dt><b>power_mgmt</b>=<i>BOOLEAN</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd><b>(HVM only)</b> Specifies that the VM should be able to program the D0-D3hot power management states for the PCI device.</dd> 
<dt>Default Value</dt> 
<dd>0</dd>
</dl> 
<dl> 
<dt><b>rdm_policy</b>=<i>STRING</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd><b>(HVM/x86 only)</b> This is the same as the policy setting inside the <b>rdm</b> option in <b>xl.cfg</b>(5) but just specific to a given device. <p><b>NOTE</b>: This overrides the global <b>rdm</b> option.</p> </dd> 
<dt>Default Value</dt> 
<dd>&quot;strict&quot;</dd>
</dl> 
<dl> 
<dt><b>name</b>=<i>STRING</i></dt> 

</dl> <dl> 
<dt>Description</dt> 
<dd>This is the name given when the <b>BDF</b> was made assignable. See <b><a href="/docs/linux/man/1-xl/">xl</a></b>(1) for more information on naming assignable devices.</dd> 
<dt>Default Value</dt> 
<dd>None. This parameter must not be present if a <b>bdf</b> parameter is present. If a <b>bdf</b> parameter is not present then <b>name</b> is mandatory as it is required to look up the <b>BDF</b> in the list of assignable devices.</dd>
</dl>
