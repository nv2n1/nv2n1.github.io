---
title: "kysdk_Resource(3)"
name: "kysdk_resource"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kysdk_resource/"
description: "kysdk.Resource – System resource usage information class used to obtain total physical memory size, physical memory usage rate, physical memory usage size, actually available physical memory size, actually free..."
---

<p>kysdk.Resource – System resource usage information class used to obtain total physical memory size, physical memory usage rate, physical memory usage size, actually available physical memory size, actually free physical memory size, total virtual memory allocated by all applications, total Swap partition size, Swap partition usage rate, Swap partition usage, Swap partition free size, CPU instantaneous usage rate, and operating system uptime</p>
 <h2>SYNOPSIS</h2>
<p>Inherits kysdk.Base.</p><h3>Public Member Functions</h3><p>def __init__ (self) def getMemTotalKiB (self) Get the total physical memory size of the system def getMemUsagePercent (self) Get the physical memory usage rate def getMemUsageKiB (self) Get the physical memory usage size, note that Buffer/Cache is counted as used memory def getMemAvailableKiB (self) Get the actually available physical memory size, this value is approximately equal to Free + Buffer + Cache def getMemFreeKiB (self) Get the actually free physical memory size, note that Buffer/Cache is counted as used memory def getMemVirtAllocKiB (self) Get the total virtual memory allocated by all applications def getMemSwapTotalKiB (self) Get the total Swap partition size of the system def getMemSwapUsagePercent (self) Get the Swap partition usage rate def getMemSwapUsageKiB (self) Get the Swap partition usage def getMemSwapFreeKiB (self) Get the Swap partition free size def getCpuCurrentUsage (self) Get the CPU instantaneous usage rate def getUpTime (self) Get the operating system uptime</p><h3>Additional Inherited Members</h3><h2>Detailed Description</h2>
<p>System resource usage information class used to obtain total physical memory size, physical memory usage rate, physical memory usage size, actually available physical memory size, actually free physical memory size, total virtual memory allocated by all applications, total Swap partition size, Swap partition usage rate, Swap partition usage, Swap partition free size, CPU instantaneous usage rate, and operating system uptime</p>
 <h2>Member Function Documentation</h2> <h3>def kysdk.Resource.getCpuCurrentUsage ( self)</h3>
<p>Get the CPU instantaneous usage rate</p>
<p><b>Returns</b></p>
<p>CPU instantaneous usage rate, this value &lt; 1.00</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemAvailableKiB ( self)</h3>
<p>Get the actually available physical memory size, this value is approximately equal to Free + Buffer + Cache</p>
<p><b>Returns</b></p>
<p>Available physical memory size, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemFreeKiB ( self)</h3>
<p>Get the actually free physical memory size, note that Buffer/Cache is counted as used memory</p>
<p><b>Returns</b></p>
<p>Free physical memory size, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemSwapFreeKiB ( self)</h3>
<p>Get the Swap partition free size</p>
<p><b>Returns</b></p>
<p>Swap partition free size, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemSwapTotalKiB ( self)</h3>
<p>Get the total Swap partition size of the system</p>
<p><b>Returns</b></p>
<p>Swap partition size, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemSwapUsageKiB ( self)</h3>
<p>Get the Swap partition usage</p>
<p><b>Returns</b></p>
<p>Swap partition usage, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemSwapUsagePercent ( self)</h3>
<p>Get the Swap partition usage rate</p>
<p><b>Returns</b></p>
<p>Swap partition usage rate</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemTotalKiB ( self)</h3>
<p>Get the total physical memory size of the system</p>
<p><b>Returns</b></p>
<p>Physical memory size, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemUsageKiB ( self)</h3>
<p>Get the physical memory usage size, note that Buffer/Cache is counted as used memory</p>
<p><b>Returns</b></p>
<p>Physical memory usage size, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemUsagePercent ( self)</h3>
<p>Get the physical memory usage rate</p>
<p><b>Returns</b></p>
<p>Physical memory usage rate</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getMemVirtAllocKiB ( self)</h3>
<p>Get the total virtual memory allocated by all applications</p>
<p><b>Returns</b></p>
<p>Total virtual memory allocated, in KiB</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p> <h3>def kysdk.Resource.getUpTime ( self)</h3>
<p>Get the operating system uptime</p>
<p><b>Returns</b></p>
<p>System uptime</p>
<p>References kysdk.SessionBase.interface, and kysdk.Base.interface.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for kysdk.py from the source code.</p>
