---
title: "pci(4)"
name: "pci"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pci/"
description: "pci – generic PCI bus driver"
---

<p><code>pci</code> – generic PCI bus driver</p> <h2>SYNOPSIS</h2>
<p>To compile the PCI bus driver into the kernel, place the following line in your kernel configuration file:</p><p>device pci</p><p>To compile in support for Single Root I/O Virtualization (SR-IOV):</p><p>options PCI_IOV</p><p>To compile in support for native PCI-express HotPlug:</p><p>options PCI_HP</p><h2>DESCRIPTION</h2>
<p>The <code>pci</code> driver provides support for PCI devices in the kernel and limited access to PCI devices for userland.</p>
<p>The <code>pci</code> driver provides a /dev/pci character device that can be used by userland programs to read and write PCI configuration registers. Programs can also use this device to get a list of all PCI devices, or all PCI devices that match various patterns.</p>
<p>Since the <code>pci</code> driver provides a write interface for PCI configuration registers, system administrators should exercise caution when granting access to the <code>pci</code> device. If used improperly, this driver can allow userland applications to crash a machine or cause data loss.</p>
<p>The <code>pci</code> driver implements the PCI bus in the kernel. It enumerates any devices on the PCI bus and gives PCI client drivers the chance to attach to them. It assigns resources to children, when the BIOS does not. It takes care of routing interrupts when necessary. It reprobes the unattached PCI children when PCI client drivers are dynamically loaded at runtime. The <code>pci</code> driver also includes support for PCI-PCI bridges, various platform-specific Host-PCI bridges, and basic support for PCI VGA adapters.</p> <h2>IOCTLS</h2>
<p>The following <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) calls are supported by the <code>pci</code> driver. They are defined in the header file <code>&lt;sys/pciio.h&gt;</code>.</p>
<dl> 
<dt>PCIOCGETCONF</dt> 
<dd>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) takes a <var>pci_conf_io</var> structure. It allows the user to retrieve information on all PCI devices in the system, or on PCI devices matching patterns supplied by the user. The call may set <var>errno</var> to any value specified in either copyin(9) or copyout(9). The <var>pci_conf_io</var> structure consists of a number of fields: <dl> 
<dt>pat_buf_len</dt> 
<dd>The length, in bytes, of the buffer filled with user-supplied patterns.</dd> 
<dt>num_patterns</dt> 
<dd>The number of user-supplied patterns.</dd> 
<dt>patterns</dt> 
<dd>Pointer to a buffer filled with user-supplied patterns. <var>patterns</var> is a pointer to <var>num_patterns</var> <var>pci_match_conf</var> structures. The <var>pci_match_conf</var> structure consists of the following elements: <dl> 
<dt>pc_sel</dt> 
<dd>PCI domain, bus, slot and function.</dd> 
<dt>pd_name</dt> 
<dd>PCI device driver name.</dd> 
<dt>pd_unit</dt> 
<dd>PCI device driver unit number.</dd> 
<dt>pc_vendor</dt> 
<dd>PCI vendor ID.</dd> 
<dt>pc_device</dt> 
<dd>PCI device ID.</dd> 
<dt>pc_class</dt> 
<dd>PCI device class.</dd> 
<dt>flags</dt> 
<dd>The flags describe which of the fields the kernel should match against. A device must match all specified fields in order to be returned. The match flags are enumerated in the <var>pci_getconf_flags</var> structure. Hopefully the flag values are obvious enough that they do not need to described in detail.</dd> </dl> </dd> 
<dt>match_buf_len</dt> 
<dd>Length of the <var>matches</var> buffer allocated by the user to hold the results of the <code>PCIOCGETCONF</code> query.</dd> 
<dt>num_matches</dt> 
<dd>Number of matches returned by the kernel.</dd> 
<dt>matches</dt> 
<dd>Buffer containing matching devices returned by the kernel. The items in this buffer are of type <var>pci_conf</var>, which consists of the following items: <dl> 
<dt>pc_sel</dt> 
<dd>PCI domain, bus, slot and function.</dd> 
<dt>pc_hdr</dt> 
<dd>PCI header type.</dd> 
<dt>pc_subvendor</dt> 
<dd>PCI subvendor ID.</dd> 
<dt>pc_subdevice</dt> 
<dd>PCI subdevice ID.</dd> 
<dt>pc_vendor</dt> 
<dd>PCI vendor ID.</dd> 
<dt>pc_device</dt> 
<dd>PCI device ID.</dd> 
<dt>pc_class</dt> 
<dd>PCI device class.</dd> 
<dt>pc_subclass</dt> 
<dd>PCI device subclass.</dd> 
<dt>pc_progif</dt> 
<dd>PCI device programming interface.</dd> 
<dt>pc_revid</dt> 
<dd>PCI revision ID.</dd> 
<dt>pd_name</dt> 
<dd>Driver name.</dd> 
<dt>pd_unit</dt> 
<dd>Driver unit number.</dd> </dl> </dd> 
<dt>offset</dt> 
<dd>The offset is passed in by the user to tell the kernel where it should start traversing the device list. The value passed out by the kernel points to the record immediately after the last one returned. The user may pass the value returned by the kernel in subsequent calls to the <code>PCIOCGETCONF</code> ioctl. If the user does not intend to use the offset, it must be set to zero.</dd> 
<dt>generation</dt> 
<dd>PCI configuration generation. This value only needs to be set if the offset is set. The kernel will compare the current generation number of its internal device list to the generation passed in by the user to determine whether its device list has changed since the user last called the <code>PCIOCGETCONF</code> ioctl. If the device list has changed, a status of <var>PCI_GETCONF_LIST_CHANGED</var> will be passed back.</dd> 
<dt>status</dt> 
<dd>The status tells the user the disposition of his request for a device list. The possible status values are: <dl> 
<dt>PCI_GETCONF_LAST_DEVICE</dt> 
<dd>This means that there are no more devices in the PCI device list matching the specified criteria after the ones returned in the <var>matches</var> buffer.</dd> 
<dt>PCI_GETCONF_LIST_CHANGED</dt> 
<dd>This status tells the user that the PCI device list has changed since his last call to the <code>PCIOCGETCONF</code> ioctl and he must reset the <var>offset</var> and <var>generation</var> to zero to start over at the beginning of the list.</dd> 
<dt>PCI_GETCONF_MORE_DEVS</dt> 
<dd>This tells the user that his buffer was not large enough to hold all of the remaining devices in the device list that match his criteria.</dd> 
<dt>PCI_GETCONF_ERROR</dt> 
<dd>This indicates a general error while servicing the user's request. If the <var>pat_buf_len</var> is not equal to <var>num_patterns</var> times <code>sizeof</code>(<var>struct pci_match_conf</var>), <var>errno</var> will be set to <code>EINVAL</code>.</dd> </dl> </dd> </dl> </dd> 
<dt>PCIOCREAD</dt> 
<dd>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) reads the PCI configuration registers specified by the passed-in <var>pci_io</var> structure. The <var>pci_io</var> structure consists of the following fields: <dl> 
<dt>pi_sel</dt> 
<dd>A <var>pcisel</var> structure which specifies the domain, bus, slot and function the user would like to query. If the specific bus is not found, errno will be set to ENODEV and -1 returned from the ioctl.</dd> 
<dt>pi_reg</dt> 
<dd>The PCI configuration registers the user would like to access.</dd> 
<dt>pi_width</dt> 
<dd>The width, in bytes, of the data the user would like to read. This value may be either 1, 2, or 4. 3-byte reads and reads larger than 4 bytes are not supported. If an invalid width is passed, errno will be set to EINVAL.</dd> 
<dt>pi_data</dt> 
<dd>The data returned by the kernel.</dd> </dl> </dd> 
<dt>PCIOCWRITE</dt> 
<dd>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) allows users to write to the PCI configuration registers specified in the passed-in <var>pci_io</var> structure. The <var>pci_io</var> structure is described above. The limitations on data width described for reading registers, above, also apply to writing PCI configuration registers.</dd> 
<dt>PCIOCATTACHED</dt> 
<dd>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) allows users to query if a driver is attached to the PCI device specified in the passed-in <var>pci_io</var> structure. The <var>pci_io</var> structure is described above, however, the <var>pi_reg</var> and <var>pi_width</var> fields are not used. The status of the device is stored in the <var>pi_data</var> field. A value of 0 indicates no driver is attached, while a value larger than 0 indicates that a driver is attached.</dd> 
<dt>PCIOCBARMMAP</dt> 
<dd>This <a href="/docs/linux/man/2-ioctl/">ioctl</a>(2) command allows userspace processes to <a href="/docs/linux/man/2-mmap/">mmap</a>(2) the memory-mapped PCI BAR into its address space. The input parameters and results are passed in the <var>pci_bar_mmap</var> structure, which has the following fields: <dl> 
<dt><var>uint64_t	pbm_map_base</var></dt> 
<dd>Reports the established mapping base to the caller. If <var>PCIIO_BAR_MMAP_FIXED</var> flag was specified, then this field must be filled before the call with the desired address for the mapping.</dd> 
<dt><var>uint64_t pbm_map_length</var></dt> 
<dd>Reports the mapped length of the BAR, in bytes. Its .Vt uint64_t value is always multiple of machine pages.</dd> 
<dt><var>int64_t pbm_bar_length</var></dt> 
<dd>Reports length of the bar as exposed by the device.</dd> 
<dt><var>int pbm_bar_off</var></dt> 
<dd>Reports offset from the mapped base to the start of the first register in the bar.</dd> 
<dt><var>struct pcisel pbm_sel</var></dt> 
<dd>Should be filled before the call. Describes the device to operate on.</dd> 
<dt><var>int pbm_reg</var></dt> 
<dd>The BAR index to mmap.</dd> 
<dt><var>int pbm_flags</var></dt> 
<dd>Flags which augments the operation. See below.</dd> 
<dt><var>int pbm_memattr</var></dt> 
<dd>The caching attribute for the mapping. Typical values are <code>VM_MEMATTR_UNCACHEABLE</code> for control registers BARs, and <code>VM_MEMATTR_WRITE_COMBINING</code> for frame buffers. Regular memory-like BAR should be mapped with <code>VM_MEMATTR_DEFAULT</code> attribute.</dd> </dl> <p>Currently defined flags are:</p> <dl> 
<dt>PCIIO_BAR_MMAP_FIXED</dt> 
<dd>The resulted mappings should be established at the address specified by the <var>pbm_map_base</var> member, otherwise fail.</dd> 
<dt>PCIIO_BAR_MMAP_EXCL</dt> 
<dd>Must be used together with If the specified base contains already established mappings, the operation fails instead of implicitly unmapping them.</dd> 
<dt>PCIIO_BAR_MMAP_RW</dt> 
<dd>The requested mapping allows both reading and writing. Without the flag, read-only mapping is established. Note that it is common for the device registers to have side-effects even on reads.</dd> 
<dt>PCIIO_BAR_MMAP_ACTIVATE</dt> 
<dd>(Unimplemented) If the BAR is not activated, activate it in the course of mapping. Currently attempt to mmap an inactive BAR results in error.</dd> </dl> </dd>
</dl> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel, or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5). The current value of these tunables can be examined at runtime via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) nodes of the same name. Unless otherwise specified, each of these tunables is a boolean that can be enabled by setting the tunable to a non-zero value.</p>
<dl> 
<dt><var>hw.pci.clear_bars</var> (Defaults to 0)</dt> 
<dd>Ignore any firmware-assigned memory and I/O port resources. This forces the PCI bus driver to allocate resource ranges for memory and I/O port resources from scratch.</dd> 
<dt><var>hw.pci.clear_buses</var> (Defaults to 0)</dt> 
<dd>Ignore any firmware-assigned bus number registers in PCI-PCI bridges. This forces the PCI bus driver and PCI-PCI bridge driver to allocate bus numbers for secondary buses behind PCI-PCI bridges.</dd> 
<dt><var>hw.pci.clear_pcib</var> (Defaults to 0)</dt> 
<dd>Ignore any firmware-assigned memory and I/O port resource windows in PCI-PCI bridges. This forces the PCI-PCI bridge driver to allocate memory and I/O port resources for resource windows from scratch. <p>By default the PCI-PCI bridge driver will allocate windows that contain the firmware-assigned resources devices behind the bridge. In addition, the PCI-PCI bridge driver will suballocate from existing window regions when possible to satisfy a resource request. As a result, both <var>hw.pci.clear_bars</var> and <var>hw.pci.clear_pcib</var> must be enabled to fully ignore firmware-supplied resource assignments.</p> </dd> 
<dt><var>hw.pci.default_vgapci_unit</var> (Defaults to -1)</dt> 
<dd>By default, the first PCI VGA adapter encountered by the system is assumed to be the boot display device. This tunable can be set to choose a specific VGA adapter by specifying the unit number of the associated <var>vgapci</var><var>X</var> device.</dd> 
<dt><var>hw.pci.do_power_nodriver</var> (Defaults to 0)</dt> 
<dd>Place devices into a low power state (D3) when a suitable device driver is not found. Can be set to one of the following values: <dl> 
<dt>3</dt> 
<dd>Powers down all PCI devices without a device driver.</dd> 
<dt>2</dt> 
<dd>Powers down most devices without a device driver. PCI devices with the display, memory, and base peripheral device classes are not powered down.</dd> 
<dt>1</dt> 
<dd>Similar to a setting of 2 except that storage controllers are also not powered down.</dd> 
<dt>0</dt> 
<dd>All devices are left fully powered.</dd> </dl> <p>A PCI device must support power management to be powered down. Placing a device into a low power state may not reduce power consumption.</p> </dd> 
<dt><var>hw.pci.do_power_resume</var> (Defaults to 1)</dt> 
<dd>Place PCI devices into the fully powered state when resuming either the system or an individual device. Setting this to zero is discouraged as the system will not attempt to power up non-powered PCI devices after a suspend.</dd> 
<dt><var>hw.pci.do_power_suspend</var> (Defaults to 1)</dt> 
<dd>Place PCI devices into a low power state when suspending either the system or individual devices. Normally the D3 state is used as the low power state, but firmware may override the desired power state during a system suspend.</dd> 
<dt><var>hw.pci.enable_ari</var> (Defaults to 1)</dt> 
<dd>Enable support for PCI-express Alternative RID Interpretation. This is often used in conjunction with SR-IOV.</dd> 
<dt><var>hw.pci.enable_io_modes</var> (Defaults to 1)</dt> 
<dd>Enable memory or I/O port decoding in a PCI device's command register if it has firmware-assigned memory or I/O port resources. The firmware (BIOS) in some systems does not enable memory or I/O port decoding for some devices even when it has assigned resources to the device. This enables decoding for such resources during bus probe.</dd> 
<dt><var>hw.pci.enable_msi</var> (Defaults to 1)</dt> 
<dd>Enable support for Message Signalled Interrupts (MSI). MSI interrupts can be disabled by setting this tunable to 0.</dd> 
<dt><var>hw.pci.enable_msix</var> (Defaults to 1)</dt> 
<dd>Enable support for extended Message Signalled Interrupts (MSI-X). MSI-X interrupts can be disabled by setting this tunable to 0.</dd> 
<dt><var>hw.pci.enable_pcie_hp</var> (Defaults to 1)</dt> 
<dd>Enable support for native PCI-express HotPlug.</dd> 
<dt><var>hw.pci.honor_msi_blacklist</var> (Defaults to 1)</dt> 
<dd>MSI and MSI-X interrupts are disabled for certain chipsets known to have broken MSI and MSI-X implementations when this tunable is set. It can be set to zero to permit use of MSI and MSI-X interrupts if the chipset match is a false positive.</dd> 
<dt><var>hw.pci.iov_max_config</var> (Defaults to 1MB)</dt> 
<dd>The maximum amount of memory permitted for the configuration parameters used when creating Virtual Functions via SR-IOV. This tunable can also be changed at runtime via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</dd> 
<dt><var>hw.pci.realloc_bars</var> (Defaults to 0)</dt> 
<dd>Attempt to allocate a new resource range during the initial device scan for any memory or I/O port resources with firmware-assigned ranges that conflict with another active resource.</dd> 
<dt><var>hw.pci.usb_early_takeover</var> (Defaults to 1 on amd64 and i386)</dt> 
<dd>Disable legacy device emulation of USB devices during the initial device scan. Set this tunable to zero to use USB devices via legacy emulation when using a custom kernel without USB controller drivers.</dd> 
<dt><var>hw.pci&lt;D&gt;.&lt;B&gt;.&lt;S&gt;.INT&lt;P&gt;.irq</var></dt> 
<dd>These tunables can be used to override the interrupt routing for legacy PCI INTx interrupts. Unlike other tunables in this list, these do not have corresponding sysctl nodes. The tunable name includes the address of the PCI device as well as the pin of the desired INTx IRQ to override: <dl> 
<dt>&lt;D&gt;</dt> 
<dd>The domain (or segment) of the PCI device in decimal.</dd> 
<dt>&lt;B&gt;</dt> 
<dd>The bus address of the PCI device in decimal.</dd> 
<dt>&lt;S&gt;</dt> 
<dd>The slot of the PCI device in decimal.</dd> 
<dt>&lt;P&gt;</dt> 
<dd>The interrupt pin of the PCI slot to override. One of ‘<code>A</code>’, ‘<code>B</code>’, ‘<code>C</code>’, or ‘<code>D</code>’.</dd> </dl> <p>The value of the tunable is the raw IRQ value to use for the INTx interrupt pin identified by the tunable name. Mapping of IRQ values to platform interrupt sources is machine dependent.</p> </dd>
</dl> <h2>DEVICE WIRING</h2>
<p>You can wire the device unit at a given location with device.hints. Entries of the form <var>hints.&lt;name&gt;.&lt;unit&gt;.at=&quot;pci&lt;B&gt;:&lt;S&gt;:&lt;F&gt;&quot;</var> or <var>hints.&lt;name&gt;.&lt;unit&gt;.at=&quot;pci&lt;D&gt;:&lt;B&gt;:&lt;S&gt;:&lt;F&gt;&quot;</var> will force the driver <var>name</var> to probe and attach at unit <var>unit</var> for any PCI device found to match the specification, where:</p>
<dl> 
<dt>&lt;D&gt;</dt> 
<dd>The domain (or segment) of the PCI device in decimal. Defaults to 0 if unspecified</dd> 
<dt>&lt;B&gt;</dt> 
<dd>The bus address of the PCI device in decimal.</dd> 
<dt>&lt;S&gt;</dt> 
<dd>The slot of the PCI device in decimal.</dd> 
<dt>&lt;F&gt;</dt> 
<dd>The function of the PCI device in decimal.</dd>
</dl>
<p>The code to do the matching requires an exact string match. Do not specify the angle brackets (&lt; &gt;) in the hints file. Wiring multiple devices to the same <var>name</var> and <var>unit</var> produces undefined results.</p> <h3>Examples</h3>
<p>Given the following lines in /boot/device.hints: <code>hint.nvme.3.at=&quot;pci6:0:0&quot;</code> <code>hint.igb.8.at=&quot;pci14:0:0&quot;</code> If there is a device that supports igb(4) at PCI bus 14 slot 0 function 0, then it will be assigned igb8 for probe and attach. Likewise, if there is an nvme(4) card at PCI bus 6 slot 0 function 0, then it will be assigned nvme3 for probe and attach. If another type of card is in either of these locations, the name and unit of that card will be the default names and will be unaffected by these hints. If other igb or nvme cards are located elsewhere, they will be assigned their unit numbers sequentially, skipping the unit numbers that have 'at' hints.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/pci</dt> 
<dd>Character device for the <code>pci</code> driver.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pciconf(8)</p> <h2>HISTORY</h2>
<p>The <code>pci</code> driver (not the kernel's PCI support code) first appeared in FreeBSD 2.2, and was written by Stefan Esser and Garrett Wollman. Support for device listing and matching was re-implemented by Kenneth Merry, and first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>Kenneth Merry &lt;<a href="mailto:ken@FreeBSD.org">ken@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>It is not possible for users to specify an accurate offset into the device list without calling the <code>PCIOCGETCONF</code> at least once, since they have no way of knowing the current generation number otherwise. This probably is not a serious problem, though, since users can easily narrow their search by specifying a pattern or patterns for the kernel to match against.</p>
