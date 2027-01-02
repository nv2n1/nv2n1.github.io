---
title: "kySdkDbus(8)"
name: "kysdkdbus"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kysdkdbus/"
description: "kysdkdbus – KYLIN SDK System Information D-Bus Service"
---

<p>kysdkdbus – KYLIN SDK System Information D-Bus Service</p>
 <h2>SYNOPSIS</h2>
<pre><code>kysdkdbus</code></pre><h2>DESCRIPTION</h2>
<p><b>kysdkdbus</b> is a comprehensive D-Bus service in the KYLIN SDK system that provides access to various system hardware and software information. This service exposes multiple interfaces through D-Bus to allow other applications to query system information including disk, CPU, network, BIOS, motherboard, USB devices, memory, processes, printers, and more.</p>
<p>The service implements multiple D-Bus interfaces under the `com.kylin.kysdk` namespace, providing a centralized way to access system information through inter-process communication.</p>
 <h2>D-BUS INTERFACES</h2>
<p>The service implements the following D-Bus interfaces:</p>

<dl> 
<dt><b>com.kylin.kysdk.disk</b></dt> 
<dd>Provides disk information including: - Disk list - Sector size - Total size - Model and serial number - Partition information - Disk type (HDD/SSD) - Firmware version - Volume labels - Partition table type - Disk geometry  </dd> 
<dt><b>com.kylin.kysdk.cpuinfo</b></dt> 
<dd>Provides CPU information including: - Architecture - Vendor - Model - Frequency - Core count - Virtualization support - Thread count  </dd> 
<dt><b>com.kylin.kysdk.netcard</b></dt> 
<dd>Provides network card information including: - Network card list - Link status - MAC address - IP addresses (IPv4/IPv6) - Card type (wired/wireless) - Vendor and product information  </dd> 
<dt><b>com.kylin.kysdk.bios</b></dt> 
<dd>Provides BIOS information including: - Vendor - Version  </dd> 
<dt><b>com.kylin.kysdk.mainboard</b></dt> 
<dd>Provides motherboard information including: - Model name - Manufacturing date - Serial number - Vendor  </dd> 
<dt><b>com.kylin.kysdk.peripheralsenum</b></dt> 
<dd>Provides USB peripheral information including: - Connected USB devices - Product and manufacturer names - Device details (PID, VID, serial number)  </dd> 
<dt><b>com.kylin.kysdk.display</b></dt> 
<dd>Provides display adapter information including: - Vendor - Product model - Description - Physical ID - Bus information - Version - Data width - Clock frequency - Capabilities - Configuration - Resources  </dd> 
<dt><b>com.kylin.kysdk.packageinfo</b></dt> 
<dd>Provides package management information including: - Installed package list - Package versions - Installation status  </dd> 
<dt><b>com.kylin.kysdk.resource</b></dt> 
<dd>Provides system resource information including: - Memory statistics (total, usage, available, free) - Swap space information - CPU usage - System uptime  </dd> 
<dt><b>com.kylin.kysdk.process</b></dt> 
<dd>Provides process information including: - CPU and memory usage for specific processes - Process status - Port usage - Start and running time - Command and user information - Process lists  </dd> 
<dt><b>com.kylin.kysdk.sysinfo</b></dt> 
<dd>Provides system information including: - System architecture - OS name and version - Activation status - Serial number - Kernel version - User information - Project names - Product features - Virtualization type - Cloud platform type - System form (immutable/non-immutable) - GRUB menu information  </dd> 
<dt><b>com.kylin.kysdk.net</b></dt> 
<dd>Provides network information including: - Port status - Multiple port statistics - Gateway information - Firewall state - Process-port associations  </dd> 
<dt><b>com.kylin.kysdk.runinfo</b></dt> 
<dd>Provides real-time system information including: - Network speed - Disk rotation rate - CPU and disk temperature - CPU performance counters - CPU queue length  </dd> 
<dt><b>com.kylin.kysdk.gps</b></dt> 
<dd>Provides location information in JSON format.  </dd> 
<dt><b>com.kylin.kysdk.print</b></dt> 
<dd>Provides printer information and management including: - Printer lists (all/available) - Print job management - Printer status - Remote file printing  </dd> 
<dt><b>com.kylin.kysdk.accounts</b></dt> 
<dd>Provides account management functions including: - Password changing  </dd>
</dl> <h2>ARCHITECTURE</h2>
<p>The service is implemented as multiple C++ classes that inherit from QObject and include D-Bus interface definitions. Each class corresponds to a specific system component and exposes its methods through D-Bus.</p>
<p>The service uses dynamic library loading (dlopen/dlsym) to access underlying system information libraries, providing a flexible and modular architecture.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/usr/bin/kysdkdbus</b></dt> 
<dd>Executable file path  </dd>
</dl> <h2>DEPENDENCIES</h2>
<dl> 
<dt><b>libkysysinfo</b></dt> 
<dd>System information library</dd> 
<dt><b>libkydiskinfo</b></dt> 
<dd>Disk information library</dd> 
<dt><b>libkync</b></dt> 
<dd>Network card information library</dd> 
<dt><b>libkybios</b></dt> 
<dd>BIOS information library</dd> 
<dt><b>libkyboard</b></dt> 
<dd>Motherboard information library</dd> 
<dt><b>libkyusb</b></dt> 
<dd>USB device information library</dd> 
<dt><b>libkycpu</b></dt> 
<dd>CPU information library</dd> 
<dt><b>libkydisplay</b></dt> 
<dd>Display information library</dd> 
<dt><b>libkynetinfo</b></dt> 
<dd>Network information library</dd> 
<dt><b>libkyrtinfo</b></dt> 
<dd>Real-time information library</dd> 
<dt><b>libkyprocess</b></dt> 
<dd>Process information library</dd> 
<dt><b>libkyprinter</b></dt> 
<dd>Printer information library</dd> 
<dt><b>libkylocation</b></dt> 
<dd>Location information library</dd> 
<dt><b>libkypackages</b></dt> 
<dd>Package information library</dd> 
<dt><b>libkyaccounts</b></dt> 
<dd>Account management library</dd> 
<dt><b>Qt D-Bus</b></dt> 
<dd>For D-Bus communication implementation  </dd>
</dl> <h2>USAGE</h2>
<p>The service typically runs as a background daemon and responds to D-Bus method calls. It does not usually require direct interaction from users or administrators.</p>
 <h2>AUTHOR</h2>
<p>KylinSoft Co., Ltd.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2023-2025, KylinSoft Co., Ltd.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU Lesser General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dbus-daemon/">dbus-daemon</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b><a href="/docs/linux/man/1-lshw/">lshw</a></b>(1), <b>lsblk</b>(1), <b>lspci</b>(1), <b>lsusb</b>(1)</p>
