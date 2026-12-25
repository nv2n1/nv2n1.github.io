---
title: "pcilib(7)"
name: "pcilib"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pcilib/"
description: "pcilib – a library for accessing PCI devices"
---

<p>pcilib – a library for accessing PCI devices</p>
 <h2>DESCRIPTION</h2>
<p>The PCI library (also known as <i>pcilib</i> and <i>libpci</i>) is a portable library for accessing PCI devices and their configuration space.</p>
 <h2>ACCESS METHODS</h2>
<p>The library supports a variety of methods to access the configuration space on different operating systems. By default, the first matching method in this list is used, but you can specify override the decision (see the <b>-A</b> switch of <i>lspci</i>).</p>

<dl> 
<dt><b>linux-sysfs</b></dt> 
<dd>The <b>/sys</b> filesystem on Linux 2.6 and newer. The standard header of the config space is available to all users, the rest only to root. Supports extended configuration space, PCI domains, VPD (from Linux 2.6.26), physical slots (also since Linux 2.6.26) and information on attached kernel drivers.</dd> 
<dt><b>linux-proc</b></dt> 
<dd>The <b>/proc/bus/pci</b> interface supported by Linux 2.1 and newer. The standard header of the config space is available to all users, the rest only to root.</dd> 
<dt><b>intel-conf1</b></dt> 
<dd>Direct hardware access via Intel configuration mechanism 1. Available on i386 and compatibles on Linux, Solaris/x86, GNU Hurd, Windows, BeOS and Haiku. Requires root privileges.</dd> 
<dt><b>intel-conf2</b></dt> 
<dd>Direct hardware access via Intel configuration mechanism 2. Available on i386 and compatibles on Linux, Solaris/x86, GNU Hurd, Windows, BeOS and Haiku. Requires root privileges. Warning: This method is able to address only the first 16 devices on any bus and it seems to be very unreliable in many cases.</dd> 
<dt><b>mmio-conf1</b></dt> 
<dd>Direct hardware access via Intel configuration mechanism 1 via memory-mapped I/O. Mostly used on non-i386 platforms. Requires root privileges. Warning: This method needs to be properly configured via the <b>mmio-conf1.addrs</b> parameter.</dd> 
<dt><b>mmio-conf1-ext</b></dt> 
<dd>Direct hardware access via Extended PCIe Intel configuration mechanism 1 via memory-mapped I/O. Mostly used on non-i386 platforms. Requires root privileges. Warning: This method needs to be properly configured via the <b>mmio-conf1-ext.addrs</b> parameter.</dd> 
<dt><b>ecam</b></dt> 
<dd>Direct hardware access via PCIe ECAM (Enhanced Configuration Access Mechanism). Available on all PCIe-compliant hardware. Requires root privileges and access to physical memory (on Linux systems disabled CONFIG_STRICT_DEVMEM option). On ACPI compatible systems is ECAM mapping read from the MCFG table specified by the <b>ecam.acpimcfg</b> parameter. On EFI compatible systems, ACPI MCFG table can be located in physical memory via EFI system table specified by the <b>ecam.efisystab</b> parameter. On FreeBSD/NetBSD systems, physical address of ACPI MCFG table can be located by kenv or sysctl interface when the <b>ecam.bsd</b> parameter is not disabled. On x86 BIOS compatible systems, ACPI MCFG table can be located in physical memory by scanning x86 BIOS memory when the <b>ecam.x86bios</b> parameter is not disabled. Alternatively ECAM mappings can be specified by the <b>ecam.addrs</b> parameter which takes precedence over ACPI MCFG table. This option is required on systems without ACPI and also on systems without EFI or x86 BIOS.</dd> 
<dt><b>fbsd-device</b></dt> 
<dd>The <b>/dev/pci</b> device on FreeBSD. Requires root privileges.</dd> 
<dt><b>aix-device</b></dt> 
<dd>Access method used on AIX. Requires root privileges.</dd> 
<dt><b>nbsd-libpci</b></dt> 
<dd>The <b>/dev/pci0</b> device on NetBSD accessed using the local libpci library.</dd> 
<dt><b>obsd-device</b></dt> 
<dd>The <b>/dev/pci</b> device on OpenBSD. Requires root privileges.</dd> 
<dt><b>dump</b></dt> 
<dd>Read the contents of configuration registers from a file specified in the <b>dump.name</b> parameter. The format corresponds to the output of <i>lspci</i> <b>-x</b>.</dd> 
<dt><b>darwin</b></dt> 
<dd>Access method used on Mac OS X / Darwin. Must be run as root and the system must have been booted with debug=0x144.</dd> 
<dt><b>win32-cfgmgr32</b></dt> 
<dd>Device listing on Windows systems using the Windows Configuration Manager via cfgmgr32.dll system library. This method does not require any special Administrator rights or privileges. Configuration Manager provides only basic information about devices, assigned resources and device tree structure. There is no access to the PCI configuration space but libpci either tries to use other access method to access configuration space or it provides read-only virtual emulation based on information from Configuration Manager. Other access method can be chosen by the <b>win32.cfgmethod</b> parameter. By default the first working one is selected (if any). Starting with Windows 8 (NT 6.2) it is not possible to retrieve resources from 32-bit application or library on 64-bit system.</dd> 
<dt><b>win32-sysdbg</b></dt> 
<dd>Access to the PCI configuration space via NT SysDbg interface on Windows systems. Process needs to have Debug privilege, which local Administrators have by default. Not available on 64-bit systems and neither on recent 32-bit systems. Only devices from the first domain are accessible and only first 256 bytes of the PCI configuration space is accessible via this method.</dd> 
<dt><b>win32-kldbg</b></dt> 
<dd>Access to the PCI configuration space via Kernel Local Debugging Driver kldbgdrv.sys. This driver is not part of the Windows system but is part of the Microsoft WinDbg tool. It is required to have kldbgdrv.sys driver installed in the system32 directory or to have windbg.exe or kd.exe binary in PATH. windbg.exe or kd.exe binary contains embedded kldbgdrv.sys driver which libpci can automatically unpack and register. Because of embedded driver usage, it is required that architecture of windbg.exe or kd.exe binary matches the system architecture, and not the libpci application architecture. Therefore for running i386 libpci application on AMD64 system, it is required to have AMD64 version of kldbgdrv.sys driver in the native system32 directory or AMD64 version of windbg.exe or kd.exe binary in the PATH. i386 versions of these binaries would not work. win32-kldbg access method compiled for 32-bit applications supports both 32-bit and also 64-bit OS host systems, therefore i386 libpci application with win32-kldbg method can access PCI config space also on AMD64 host system. kldbgdrv.sys driver has some restrictions. Process needs to have Debug privilege and Windows system has to be booted with Debugging option. Debugging option can be enabled by calling (takes effect after next boot): <b>bcdedit /debug on</b></dd>
<dd>Download links for WinDbg 6.12.2.633 standalone installer from Microsoft Windows SDK for Windows 7 and .NET Framework 4: <br/> amd64: https://download.microsoft.com/download/A/6/A/A6AC035D-DA3F-4F0C-ADA4-37C8E5D34E3D/setup/WinSDKDebuggingTools_amd64/dbg_amd64.msi <br/> ia64: https://download.microsoft.com/download/A/6/A/A6AC035D-DA3F-4F0C-ADA4-37C8E5D34E3D/setup/WinSDKDebuggingTools_ia64/dbg_ia64.msi <br/> x86: https://download.microsoft.com/download/A/6/A/A6AC035D-DA3F-4F0C-ADA4-37C8E5D34E3D/setup/WinSDKDebuggingTools/dbg_x86.msi</dd> 
 
<dd>Archived download links of previous WinDbg versions: <br/> https://web.archive.org/web/20110221133326/https://www.microsoft.com/whdc/devtools/debugging/installx86.mspx <br/> https://web.archive.org/web/20110214012715/https://www.microsoft.com/whdc/devtools/debugging/install64bit.mspx</dd></dl>
<dl> 
<dt><b>aos-expansion</b></dt> 
<dd>Access method used on PowerPC Amiga running OS4+. Access is made through Expansion.library. It offers read and write access to configuration space.</dd> 
<dt><b>rt-thread-smart</b></dt> 
<dd>The <b>/proc/pci</b> filesystem provided by RT-Thread Smart OS. This method requires PCI support (with the procfs feature enabled) to be available in the driver subsystem, and the DFS v2-based procfs must be mounted in a rootfs-enabled environment. It provides access to the standard PCI configuration space, with limited information available.  </dd>
</dl> <h2>PARAMETERS</h2>
<p>The library is controlled by several parameters. They should have sensible default values, but in case you want to do something unusual (or even something weird), you can override them (see the <b>-O</b> switch of <i>lspci</i>).</p>
 <h3>Parameters of specific access methods</h3>
<dl> 
<dt><b>dump.name</b></dt> 
<dd>Name of the bus dump file to read from.</dd> 
<dt><b>fbsd.path</b></dt> 
<dd>Path to the FreeBSD PCI device.</dd> 
<dt><b>nbsd.path</b></dt> 
<dd>Path to the NetBSD PCI device.</dd> 
<dt><b>obsd.path</b></dt> 
<dd>Path to the OpenBSD PCI device.</dd> 
<dt><b>proc.path</b></dt> 
<dd>Path to the procfs bus tree.</dd> 
<dt><b>sysfs.path</b></dt> 
<dd>Path to the sysfs device tree.</dd> 
<dt><b>rt-thread-smart-dm.path</b></dt> 
<dd>Path to the rt-thread smart DM procfs device tree.</dd> 
<dt><b>devmem.path</b></dt> 
<dd>Path to the /dev/mem device or path to the \Device\PhysicalMemory NT section or name of the platform specific physical address access method. Generally on POSIX systems it is path to memory device and on Windows systems it is path to memory NT section. Additionally on 32-bit Windows systems are recognized also platform methods: <i>vxdcall</i>, <i>w32skrnl</i>. On DOS/DJGPP systems are recognized only platform methods: <i>auto</i>, <i>devmap</i>, <i>physmap</i>. DJGPP's <i>devmap</i> method uses DPMI 1.0 functions 0508H (Map Device in Memory Block) and 0509H (Map Conventional Memory in Memory Block). DJGPP's <i>physmap</i> method uses DPMI 0.9 function 0800H (Physical Address Mapping). DJGPP's <i>auto</i> parameter automatically chooses one of the mentioned method supported by the system.</dd> 
<dt><b>mmio-conf1.addrs</b></dt> 
<dd>Physical addresses of memory-mapped I/O ports for Intel configuration mechanism 1. CF8 (address) and CFC (data) I/O port addresses are separated by slash and multiple addresses for different PCI domains are separated by commas. Format: 0xaddr1/0xdata1,0xaddr2/0xdata2,...</dd> 
<dt><b>mmio-conf1-ext.addrs</b></dt> 
<dd>Physical addresses of memory-mapped I/O ports for Extended PCIe Intel configuration mechanism 1. It has same format as <b>mmio-conf1.addrs</b> parameter.</dd> 
<dt><b>ecam.addrs</b></dt> 
<dd>Physical addresses of PCIe ECAM mappings. Each mapping must contains first PCI bus number and physical address where mapping starts. And then it may contain the length of the mapping, the last PCI bus number and PCI domain number. When the last PCI bus number is not provided then it is calculated from the length of the mapping or it is assumed 0xff. When length of the mapping is provided then it is calculated from the last PCI bus number. And when PCI domain is not provided then 0x0 is assumed. All numbers must be supplied in hexadecimal form (leading prefix 0x is not required). Multiple mappings are separated by commas. Format: [domain:]start_bus[-end_bus]:start_addr[+length],...</dd> 
<dt><b>ecam.acpimcfg</b></dt> 
<dd>Path to the ACPI MCFG table. Processed by the <b><a href="/docs/linux/man/3-glob/">glob</a></b>(3) function, so it may contain wildcards (*).</dd> 
<dt><b>ecam.efisystab</b></dt> 
<dd>Path to the EFI system table.</dd> 
<dt><b>ecam.bsd</b></dt> 
<dd>When not set to 0 then use BSD kenv or sysctl to find ACPI MCFG table. Default value is 1 on BSD systems.</dd> 
<dt><b>ecam.x86bios</b></dt> 
<dd>When not set to 0 then scan x86 BIOS memory for ACPI MCFG table. Default value is 1 on x86 systems.</dd> 
<dt><b>win32.cfgmethod</b></dt> 
<dd>Config space access method to use with win32-cfgmgr32 on Windows systems. Value <i>auto</i> or an empty string selects the first access method which supports access to the config space on Windows. Value <i>win32-cfgmgr32</i> or <i>none</i> only builds a read-only virtual emulated config space with information from the Configuration Manager.  </dd>
</dl> <h3>Parameters for resolving of IDs via DNS</h3>
<dl> 
<dt><b>net.domain</b></dt> 
<dd>DNS domain containing the ID database.</dd> 
<dt><b>net.cache_name</b></dt> 
<dd>Name of the file used for caching of resolved IDs. An initial <b>~/</b> is expanded to the user's home directory.  </dd>
</dl> <h3>Parameters for resolving of IDs via UDEV's HWDB</h3>
<dl> 
<dt><b>hwdb.disable</b></dt> 
<dd>Disable use of HWDB if set to a non-zero value.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lspci/">lspci</a></b>(8), <b><a href="/docs/linux/man/8-setpci/">setpci</a></b>(8), <b><a href="/docs/linux/man/5-pci-ids/">pci.ids</a></b>(5), <b><a href="/docs/linux/man/8-update-pciids/">update-pciids</a></b>(8)</p>
 <h2>AUTHOR</h2>
<p>The PCI Utilities are maintained by Martin Mares &lt;mj@ucw.cz&gt;.</p>
