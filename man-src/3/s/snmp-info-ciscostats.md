---
title: "SNMP::Info::CiscoStats(3)"
name: "snmp-info-ciscostats"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscostats/"
description: "SNMP::Info::CiscoStats – Perl5 Interface to CPU and Memory stats for Cisco Devices"
---

<p>SNMP::Info::CiscoStats – Perl5 Interface to CPU and Memory stats for Cisco Devices</p> <h2>AUTHOR</h2>
<p>Eric Miller, Max Baker, Sam Stickland</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ciscostats = new SNMP::Info(
                    AutoSpecify =&gt; 1,
                    Debug       =&gt; 1,
                    # These arguments are passed directly on to SNMP::Session
                    DestHost    =&gt; 'myswitch',
                    Community   =&gt; 'public',
                    Version     =&gt; 2
                    )
    or die "Can't connect to DestHost.\n";
 my $class      = $ciscostats-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::CiscoStats is a subclass of SNMP::Info that provides cpu, memory, os and version information about Cisco Devices.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-PRODUCTS-MIB</i></dt> 
 
<dt><i>CISCO-PROCESS-MIB</i></dt> 
 
<dt><i>CISCO-MEMORY-POOL-MIB</i></dt> 
 
<dt><i>SNMPv2-MIB</i></dt> 
 
<dt><i>OLD-CISCO-SYSTEM-MIB</i></dt> 
 
<dt><i>CISCO-STACK-MIB</i></dt> 
 
<dt><i>CISCO-ENTITY-VENDORTYPE-OID-MIB</i></dt> 
 
<dt><i>CISCO-FLASH-MIB</i></dt> 
 
<dt><i>ENTITY-MIB</i></dt> 
 
<dt><i>CISCO-IMAGE-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<dl> 
<dt>$ciscostats-&gt;<b>cpu()</b></dt> 
<dd>Returns <b>ios_cpu()</b> or <b>cat_cpu()</b>, whichever is available.</dd> 
<dt>$ciscostats-&gt;<b>cpu_1min()</b></dt> 
<dd>Returns <b>ios_cpu_1min()</b> or <b>cat_cpu1min()</b>, whichever is available.</dd> 
<dt>$ciscostats-&gt;<b>cpu_5min()</b></dt> 
<dd>Returns <b>ios_cpu_5min()</b> or <b>cat_cpu5min()</b>, whichever is available.</dd> 
<dt>$ciscostats-&gt;<b>mem_total()</b></dt> 
<dd>Returns <b>mem_free()</b> + <b>mem_used()</b></dd> 
<dt>$ciscostats-&gt;<b>vendor()</b></dt> 
<dd> <pre> 'cisco'
    </pre> </dd> 
<dt>$ciscostats-&gt;<b>os()</b></dt> 
<dd>Tries to parse if device is running 'IOS', 'CatOS', 'IOS-XE' or something else from <b>description()</b> <p>Available values:</p>  <pre> 'ios'          for Cisco IOS
 'ios-xe'       for Cisco IOS XE
 'ios-xr'       for Cisco IOS XR
 'pix'          for Cisco PIX
 'asa'          for Cisco ASA
 'fwsm'         for Single-mode FWSM
 'fwsm-admin'   for Admin context of multi-context FWSM
 'fwsm-context' for Standard context of multi-context FWSM
 'ace-admin'    for Admin context of ACE module
 'ace-context'  for Standard context of ACE module (NB: No OS version
                     detection is available, but will be the same as it's
                     'ace admin')
 'css'          for Cisco Content Switch
 'css-sca'      for Cisco Content Switch Secure Content Acceleration
 'san-os'       for Cisco SAN-OS
    </pre> </dd> 
<dt>$ciscostats-&gt;<b>os_ver()</b></dt> 
<dd>Tries to parse device operating system version from <b>description()</b>, falls back to parsing &quot;CISCO-IMAGE-MIB::ciscoImageString&quot; if needed</dd> 
<dt>$ciscostats-&gt;<b>os_bin()</b></dt> 
<dd>Tries to parse &quot;ROMMON&quot; version from <b>rom_id()</b> string</dd> 
<dt>$ciscostats-&gt;<b>ios_cpu()</b></dt> 
<dd>Current CPU usage in percent. <p>1.3.6.1.4.1.9.2.1.56.0 = &quot;OLD-CISCO-CPU-MIB:avgBusyPer&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>ios_cpu_1min()</b></dt> 
<dd>Average CPU Usage in percent over the last minute. <p>1.3.6.1.4.1.9.2.1.57.0</p> </dd> 
<dt>$ciscostats-&gt;<b>ios_cpu_5min()</b></dt> 
<dd>Average CPU Usage in percent over the last 5 minutes. <p>1.3.6.1.4.1.9.2.1.58.0</p> </dd> 
<dt>$ciscostats-&gt;<b>cat_cpu()</b></dt> 
<dd>Current CPU usage in percent. <p>&quot;CISCO-PROCESS-MIB::cpmCPUTotal5sec.9&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>cat_cpu_1min()</b></dt> 
<dd>Average CPU Usage in percent over the last minute. <p>&quot;CISCO-PROCESS-MIB::cpmCPUTotal1min.9&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>cat_cpu_5min()</b></dt> 
<dd>Average CPU Usage in percent over the last 5 minutes. <p>&quot;CISCO-PROCESS-MIB::cpmCPUTotal5min.9&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>mem_free()</b></dt> 
<dd>Main DRAM free of the device in bytes. <p>&quot;CISCO-MEMORY-POOL-MIB::ciscoMemoryPoolFree&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>mem_used()</b></dt> 
<dd>Main DRAM used of the device in bytes. <p>&quot;CISCO-MEMORY-POOL-MIB::ciscoMemoryPoolUsed&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>mem_total()</b></dt> 
<dd>Main DRAM of the device in bytes. <p>&quot;CISCO-MEMORY-POOL-MIB::ciscoMemoryPoolFree&quot; + &quot;CISCO-MEMORY-POOL-MIB::ciscoMemoryPoolUsed&quot;</p> </dd> 
<dt>$ciscostats-&gt;<b>flashmem_total()</b></dt> 
<dd>Flash memory of the device in bytes. <p>&quot;CISCO-FLASH-MIB::ciscoFlashDeviceSize&quot;</p> </dd>
</dl> <h2>TABLE METHODS</h2> <h3>Cisco Memory Pool Table (&quot;ciscoMemoryPoolTable&quot;)</h3>
<dl> 
<dt>$ciscostats-&gt;<b>cisco_mem_free()</b></dt> 
<dd>The number of bytes from the memory pool that are currently unused on the managed device. <p>(&quot;ciscoMemoryPoolFree&quot;)</p> </dd> 
<dt>$ciscostats-&gt;<b>cisco_mem_used()</b></dt> 
<dd>The number of bytes from the memory pool that are currently in use by applications on the managed device. <p>(&quot;ciscoMemoryPoolUsed&quot;)</p> </dd>
</dl> <h3>Cisco Flash Device Table (&quot;ciscoFlashDeviceTable&quot;)</h3>
<dl> 
<dt>$ciscostats-&gt;<b>cisco_flash_size()</b></dt> 
<dd>Total size of the Flash device. For a removable device, the size will be zero if the device has been removed. <p>(&quot;ciscoFlashDeviceSize&quot;)</p> </dd>
</dl> <h3>Cisco Image Table (&quot;ciscoImageTable&quot;)</h3>
<dl> 
<dt>$ci-&gt;<b>ci_images()</b></dt> 
<dd>Returns the table of image strings. <p>&quot;ciscoImageString&quot;</p> </dd>
</dl>
