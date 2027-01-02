---
title: "hypervisor_mode(7)"
name: "hypervisor_mode"
section: "7"
letter: "h"
url: "/docs/linux/man/7-hypervisor_mode/"
description: "hypervisor_mode – allows you to run simultaneously many virtual router instances, and to simulate ATM, Ethernet or Frame‐Relay networks."
---

<p>hypervisor_mode – allows you to run simultaneously many virtual router instances, and to simulate ATM, Ethernet or Frame‐Relay networks.</p> <h2>SYNOPSIS</h2>
<pre><code>dynamips -H [ip_address:]tcp_port</code></pre><h2>DESCRIPTION</h2>
<p>You can connect directly to the TCP control port with telnet, or use dynagen/dynagui that will pass commands transparently. The second method is highly recommended. <br/> The command syntax is simple: &lt;module&gt; &lt;function&gt; [arguments...] For example: &quot;vm start R1&quot; starts virtual instance named &quot;R1&quot;.</p>
<dl> 
<dt>Available since version 0.2.5.</dt> 
 
<dt><b>The modules that are currently defined are given below:</b></dt> 
<dd></dd>
</dl>
<p><b>hypervisor</b> General hypervisor management</p><dl> 
<dt><b>vm</b></dt> 
<dd>General virtual machine (VM) management</dd> 
<dt><b>vm_debug</b></dt> 
<dd>General virtual machine (VM) debugging</dd> 
<dt><b>c7200</b></dt> 
<dd>Virtual instances of Cisco 7200</dd> 
<dt><b>c3745</b></dt> 
<dd>Virtual instances of Cisco 3745</dd> 
<dt><b>c3725</b></dt> 
<dd>Virtual instances of Cisco 3725</dd> 
<dt><b>c3600</b></dt> 
<dd>Virtual instances of Cisco 3600</dd> 
<dt><b>c2691</b></dt> 
<dd>Virtual instances of Cisco 2691</dd> 
<dt><b>c2600</b></dt> 
<dd>Virtual instances of Cisco 2600</dd> 
<dt><b>c1700</b></dt> 
<dd>Virtual instances of Cisco 1700</dd> 
<dt><b>nio</b></dt> 
<dd>Network Input/Output (NIO) descriptors</dd> 
<dt><b>nio_bridge</b></dt> 
<dd>NIO bridges (shared media)</dd> 
<dt><b>atmsw</b></dt> 
<dd>ATM switches</dd> 
<dt><b>atm_bridge</b></dt> 
<dd>ATM bridges</dd> 
<dt><b>frsw</b></dt> 
<dd>Frame‐Relay switches</dd> 
<dt><b>ethsw</b></dt> 
<dd>Ethernet switches</dd> 
<dt><b>object_store</b></dt> 
<dd>Object store</dd>
</dl> <dl> 
<dt><b>Hypervisor management module (&quot;hypervisor&quot;)</b></dt> 

</dl> <dl> 
<dt><b>hypervisor version</b></dt> 
<dd>Display the version of dynamips.</dd> 
<dt><b>hypervisor module_list</b></dt> 
<dd>Display the module list.</dd> 
<dt><b>hypervisor cmd_list &lt;module&gt;</b></dt> 
<dd>Display commands recognized by the specified module.</dd> 
<dt><b>hypervisor close</b></dt> 
<dd>Close the current session.</dd> 
<dt><b>hypervisor stop</b></dt> 
<dd>Destroy all objects and stop hypervisor.</dd> 
<dt><b>hypervisor reset</b></dt> 
<dd>Destroy all objects. (used to get an empty configuration)</dd> 
<dt><b>hypervisor working_dir &lt;directory&gt;</b></dt> 
<dd>Set the directory to use to store files.</dd> 
<dt><b>hypervisor save_config &lt;filename&gt;</b></dt> 
<dd>Save the configuration of all objects into the specified file.</dd> 
<dt><b>hypervisor parser_test [&lt;a1&gt; [... &lt;a10&gt;]]</b></dt> 
<dd>Display up to 10 arguments. (since version 0.2.6-RC1)</dd> 
<dt><b>hypervisor tsg_stats</b></dt> 
<dd>Dump statistics about JIT code sharing to the console. (since version 0.2.8-RC3, unstable)</dd>
</dl> <dl> 
<dt><b>Virtual Machine module (&quot;vm&quot;)</b></dt> 

</dl> <dl> 
<dt><b>vm list</b></dt> 
<dd>List all VM instances. (c7200, c3745, c3725, c3600, c2691, c2600, c1700)</dd> 
<dt><b>vm list_con_ports</b></dt> 
<dd>List all VM console TCP port. (since version 0.2.6-RC5)</dd> 
<dt><b>vm create &lt;instance_name&gt; &lt;instance_id&gt; &lt;platform&gt;</b></dt> 
<dd>Create a new router instance. The ID must be unique and is used to name files on disk. (since version 0.2.8-RC1)</dd> 
<dt><b>vm rename &lt;instance_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename a router instance. (since version 0.2.11)</dd> 
<dt><b>vm delete &lt;instance_name&gt;</b></dt> 
<dd>Delete the specified instance. (since version 0.2.8-RC1)</dd> 
<dt><b>vm start &lt;instance_name&gt;</b></dt> 
<dd>Start the instance. At least the IOS image must be set. (since version 0.2.8-RC1)</dd> 
<dt><b>vm stop &lt;instance_name&gt;</b></dt> 
<dd>Stop the instance. The settings are kept. (since version 0.2.8-RC1)</dd> 
<dt><b>vm get_status &lt;instance_name&gt;</b></dt> 
<dd>Get the status of a VM instance. Return values: 0=inactive, 1=shutting down, 2=running, 3=suspended. (since version 0.2.11)</dd> 
<dt><b>vm set_tsg &lt;instance_name&gt; &lt;group_id&gt;</b></dt> 
<dd>Set translation sharing group. (since version 0.2.8-RC3-community, unstable)</dd> 
<dt><b>vm set_debug_level &lt;instance_name&gt; &lt;level&gt;</b></dt> 
<dd>Set the debug level (which is a number) for a VM. By default, no specific debug is enabled (level = 0).</dd> 
<dt><b>vm set_ios &lt;instance_name&gt; &lt;ios_file&gt;</b></dt> 
<dd>Set the IOS image file to use. There is no default.</dd> 
<dt><b>vm set_config &lt;instance_name&gt; &lt;startup_file&gt; [&lt;private_file&gt;]</b></dt> 
<dd>Set the config files that are pushed to startup-config and private-config in NVRAM when the instance is started. To keep existing data, use an empty string ('') for the filename. The optional &lt;private_file&gt; is an empty string by default. (supports &lt;private_file&gt; since version 0.2.10)</dd> 
<dt><b>vm extract_config &lt;instance_name&gt;</b></dt> 
<dd>Get the contents of the config files startup-config and private-config from NVRAM. The data of each file is encoded in a Base64 string, surrounded by single quotes. (returns private-config since version 0.2.10)</dd> 
<dt><b>vm push_config &lt;instance_name&gt; &lt;startup_cfg&gt; [&lt;private_cfg&gt;]</b></dt> 
<dd>Push configuration to the config files startup-config and private-config in NVRAM. The data is a Base64 encoded string, or '(keep)' to keep existing data. The optional &lt;private_cfg&gt; is '(keep)' by default. (supports &lt;private_cfg&gt; since version 0.2.11)</dd> 
<dt><b>vm set_ram &lt;instance_name&gt; &lt;ram_size&gt;</b></dt> 
<dd>Set the RAM size, specified in Mbytes.</dd> 
<dt><b>vm set_nvram &lt;instance_name&gt; &lt;nvram_size&gt;</b></dt> 
<dd>Set the NVRAM size, specified in Kbytes.</dd> 
<dt><b>vm set_ram_mmap &lt;instance_name&gt; &lt;0|1&gt;</b></dt> 
<dd>Enable/Disable use of a mapped file to simulate router memory. By default, a mapped file is used. This is a bit slower, but requires less memory.</dd> 
<dt><b>vm set_sparse_mem &lt;instance_name&gt; &lt;0|1&gt;</b></dt> 
<dd>Enable/disable use of sparse memory. (since version 0.2.7-RC1)</dd> 
<dt><b>vm suspend &lt;instance_name&gt;</b></dt> 
<dd>Suspend execution of the instance.</dd> 
<dt><b>vm resume &lt;instance_name&gt;</b></dt> 
<dd>Resume execution of the instance.</dd> 
<dt><b>vm set_clock_divisor &lt;instance_name&gt; &lt;clock_div&gt;</b></dt> 
<dd>Set the clock divisor value. The higher is the value, the faster is the clock in the virtual machine. The default is 4, but it is often required to adjust it.</dd> 
<dt><b>vm set_blk_direct_jump &lt;instance_name&gt; &lt;0|1&gt;</b></dt> 
<dd>Enable/disable use of block direct jump. (compatibility option, since version 0.2.7-RC2)</dd> 
<dt><b>vm set_idle_pc &lt;instance_name&gt; &lt;pc_value&gt;</b></dt> 
<dd>Set the idle Pointer Counter (PC). You must determine it through the method explained in the main README file.</dd> 
<dt><b>vm set_idle_pc_online &lt;instace_name&gt; &lt;cpu_id&gt; &lt;pc_value&gt;</b></dt> 
<dd>Set the idle PC value when the CPU is online. (since version 0.2.6-RC2)</dd> 
<dt><b>vm get_idle_pc_prop &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Get the idle PC proposals. Takes 1000 measurements and records up to 10 idle PC proposals. There is a 10ms wait between each measurement. (since version 0.2.6-RC2)</dd> 
<dt><b>vm show_idle_pc_prop &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Dump the idle PC proposals. (since version 0.2.6-RC2)</dd> 
<dt><b>vm set_idle_max &lt;instance_name&gt; &lt;cpu_id&gt; &lt;idle_max&gt;</b></dt> 
<dd>Set CPU idle max value. (since version 0.2.6-RC2)</dd> 
<dt><b>vm set_idle_sleep_time &lt;instance_name&gt; &lt;cpu_id&gt; &lt;idle_sleep_time&gt;</b></dt> 
<dd>Set CPU idle sleep time value. (since version 0.2.6-RC2)</dd> 
<dt><b>vm show_timer_drift &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Show info about potential timer drift. (since version 0.2.6-RC3)</dd> 
<dt><b>vm set_ghost_file &lt;instance_name&gt; &lt;ghost_ram_filename&gt;</b></dt> 
<dd>Set ghost RAM file. (since version 0.2.6-RC3, needs an extra bogus argument before version 0.2.6-RC4)</dd> 
<dt><b>vm set_ghost_status &lt;instance_name&gt; &lt;ghost_status&gt;&quot;</b></dt> 
<dd>Set ghost RAM status. (since version 0.2.6-RC3, needs an extra bogus argument before version 0.2.6-RC4)</dd> 
<dt><b>vm set_exec_area &lt;instance_name&gt; &lt;area_size&gt;</b></dt> 
<dd>Set the exec area size. The exec area is a pool of host memory used to store pages translated by the JIT (they contain the native code corresponding to MIPS code pages).</dd> 
<dt><b>vm set_disk0 &lt;instance_name&gt; &lt;value&gt;</b></dt> 
<dd>Set size of PCMCIA ATA disk0.</dd> 
<dt><b>vm set_disk1 &lt;instance_name&gt; &lt;value&gt;</b></dt> 
<dd>Set size of PCMCIA ATA disk1.</dd> 
<dt><b>vm set_conf_reg &lt;instance_name&gt; &lt;value&gt;</b></dt> 
<dd>Set the config register value. The default is 0x2102.</dd> 
<dt><b>vm set_con_tcp_port &lt;instance_name&gt; &lt;tcp_port&gt;</b></dt> 
<dd>Set the TCP port to use for console. By default, no TCP port is chosen, meaning that you cannot get access to the console.</dd> 
<dt><b>vm set_aux_tcp_port &lt;instance_name&gt; &lt;tcp_port&gt;</b></dt> 
<dd>Set the TCP port to use for AUX port. By default, no TCP port is chosen, meaning that you cannot get access to the AUX port.</dd> 
<dt><b>vm cpu_info &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Show info about the CPU identified by &quot;cpu_id&quot;. The boot CPU (which is typically the only CPU) has ID 0.</dd> 
<dt><b>vm cpu_usage &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Show cpu usage of dynamips in seconds. (experimental) <br/> The instance must exist, &quot;cpu_id&quot; is ignored. (since version 0.2.8-RC5-community)</dd> 
<dt><b>vm send_con_msg &lt;instance_name&gt; &lt;str&gt; [&lt;format&gt;]</b></dt> 
<dd>(since version 0.2.6-RC3) Send a message on the console. It only writes the bytes that fit in the console buffer.</dd>
</dl> <p>(since version 0.2.14) The optional argument &lt;format&gt; indicates the string format. On success it will report &quot;X byte(s) written&quot;.</p>
<p>String formats: <br/> * plain - plain string (default, old behavior) <br/> * base64 - base64 encoded string</p> <dl> 
<dt><b>vm send_aux_msg &lt;instance_name&gt; &lt;str&gt; [&lt;format&gt;]</b></dt> 
<dd>(since version 0.2.6-RC3) Send a message on the AUX port. It only writes the bytes that fit in the aux buffer.</dd>
</dl> <p>(since version 0.2.14) The optional argument &lt;format&gt; indicates the string format. On success it will report &quot;X byte(s) written&quot;.</p>
<p>String formats: <br/> * plain - plain string (default, old behavior) <br/> * base64 - base64 encoded string</p> <dl> 
<dt><b>vm slot_bindings &lt;instance_name&gt;</b></dt> 
<dd>Show slot bindings. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_nio_bindings &lt;instance_name&gt; &lt;slot_id&gt;</b></dt> 
<dd>Show NIO bindings for the specified slot. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_add_binding &lt;instance_name&gt; &lt;slot_id&gt; &lt;port_id&gt; &lt;dev_type&gt;</b></dt> 
<dd>Add a slot binding. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_remove_binding &lt;instance_name&gt; &lt;slot_id&gt; &lt;port_id&gt;</b></dt> 
<dd>Remove a slot binding . (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_add_nio_binding &lt;instance_name&gt; &lt;slot_id&gt; &lt;port_id&gt; &lt;nio_name&gt;</b></dt> 
<dd>Add a NIO binding for a slot/port. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_remove_nio_binding &lt;instance_name&gt; &lt;slot_id&gt; &lt;port_id&gt;</b></dt> 
<dd>Remove a NIO binding for a slot/port. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_enable_nio &lt;instance_name&gt; &lt;slot_id&gt; &lt;port_id&gt;</b></dt> 
<dd>Enable NIO of the specified slot/port. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_disable_nio &lt;instance_name&gt; &lt;slot_id&gt; &lt;port_id&gt;</b></dt> 
<dd>Disable NIO of the specified slot/port. (since version 0.2.8-RC1)</dd> 
<dt><b>vm slot_oir_start &lt;instance_name&gt; &lt;slot_id&gt; &lt;subslot_id&gt;</b></dt> 
<dd>OIR to start a slot/subslot. (since version 0.2.8-RC3-community)</dd> 
<dt><b>vm slot_oir_stop &lt;isntance_name&gt; &lt;slot_id&gt; &lt;subslot_id&gt;</b></dt> 
<dd>OIR to stop a slot/subslot. (since version 0.2.8-RC3-community)</dd>
</dl> <dl> 
<dt><b>Virtual Machine debugging module (&quot;vm_debug&quot;)</b></dt> 

</dl> <dl> 
<dt>Available since version 0.2.6-RC1.</dt> 
 
<dt><b>vm_debug show_cpu_regs &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Dump CPU registers to the console.</dd> 
<dt><b>vm_debug show_cpu_mmu &lt;instance_name&gt; &lt;cpu_id&gt;</b></dt> 
<dd>Dump CPU MMU info to the console. (since version 0.2.7-RC1)</dd> 
<dt><b>vm_debug set_cpu_reg &lt;instance_name&gt; &lt;cpu_id&gt; &lt;reg_id&gt; &lt;value&gt;</b></dt> 
<dd>Set the value of a CPU register.</dd> 
<dt><b>vm_debug add_cpu_breakpoint &lt;instance_name&gt; &lt;cpu_id&gt; &lt;address&gt;</b></dt> 
<dd>Add a breakpoint.</dd> 
<dt><b>vm_debug remove_cpu_breakpoint &lt;instance_name&gt; &lt;cpu_id&gt; &lt;address&gt;</b></dt> 
<dd>Remove a breakpoint.</dd> 
<dt><b>vm_debug pmem_w32 &lt;instance_name&gt; &lt;cpu_id&gt; &lt;address&gt; &lt;value&gt;</b></dt> 
<dd>Write a 32-bit memory word to physical memory.</dd> 
<dt><b>vm_debug pmem_r32 &lt;instance_name&gt; &lt;cpu_id&gt; &lt;address&gt;</b></dt> 
<dd>Read a 32-bit memory word from physical memory.</dd> 
<dt><b>vm_debug pmem_w16 &lt;instance_name&gt; &lt;cpu_id&gt; &lt;address&gt; &lt;value&gt;</b></dt> 
<dd>Write a 16-bit memory word to physical memory.</dd> 
<dt><b>vm_debug pmem_r16 &lt;instance_name&gt; &lt;cpu_id&gt; &lt;address&gt;</b></dt> 
<dd>Read a 16-bit memory word from physical memory.</dd> 
<dt><b>vm_debug pmem_cfind &lt;instance_name&gt; &lt;cpu_id&gt; &lt;bytes&gt; [&lt;first&gt; [&lt;last&gt;]]</b></dt> 
<dd>Find a sequence of bytes in physical memory interval [first,last]. The byte sequence is composed of hexadecimal characters and must have a length multiple of 2. The interval defaults to the complete memory space. Only the memory of cacheable devices (ram, rom, disks, ...) is searched. (since version 0.2.12)</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 7200 instances module (&quot;c7200&quot;)</b></dt> 

</dl> <dl> 
<dt><b>c7200 list</b></dt> 
<dd>List all existing Cisco 7200 instances.</dd> 
<dt><b>c7200 set_npe &lt;instance_name&gt; &lt;npe_name&gt;</b></dt> 
<dd>Set the NPE model. For example: npe‐100, npe‐400, ... The default is &quot;npe‐400&quot;.</dd> 
<dt><b>c7200 set_midplane &lt;instance_name&gt; &lt;midplane_name&gt;</b></dt> 
<dd>Set the midplane model, it can be either &quot;std&quot; or &quot;vxr&quot;. The default is &quot;vxr&quot;.</dd> 
<dt><b>c7200 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : ca&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c7200 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. ca01.1234.0000) or the standard format (e.g. ca:01:12:34:00:00).</dd> 
<dt><b>c7200 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c7200 set_temp_sensor &lt;instance_name&gt; &lt;sensor_id&gt; &lt;temperature&gt;</b></dt> 
<dd>Set temperature for a DS1620 sensor. This can be used to simulate environmental problems like overheat. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c7200 set_power_supply &lt;instance_name&gt; &lt;power_supply_id&gt; &lt;0|1&gt;</b></dt> 
<dd>Set power supply status. This can be used to simulate environmental problems like power loss. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c7200 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 3745 instances module (&quot;c3745&quot;)</b></dt> 

</dl> <dl> 
<dt><b>c3745 list</b></dt> 
<dd>List all existing Cisco 3745 instances.</dd> 
<dt><b>c3745 set_iomem &lt;instance_name&gt; &lt;size&gt;</b></dt> 
<dd>Set the I/O mem size.</dd> 
<dt><b>c3745 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : c4&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c3745 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. c401.1234.0000) or the standard format (e.g. c4:01:12:34:00:00).</dd> 
<dt><b>c3745 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c3745 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 3725 instances module (&quot;c3725&quot;)</b></dt> 

</dl> <dl> 
<dt><b>c3725 list</b></dt> 
<dd>List all existing Cisco 3725 instances.</dd> 
<dt><b>c3725 set_iomem &lt;instance_name&gt; &lt;size&gt;</b></dt> 
<dd>Set the I/O mem size.</dd> 
<dt><b>c3725 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : c2&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c3725 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. c201.1234.0000) or the standard format (e.g. c2:01:12:34:00:00).</dd> 
<dt><b>c3725 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c3725 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 3600 instances module (&quot;c3600&quot;)</b></dt> 

</dl> <dl> 
<dt><b>c3600 list</b></dt> 
<dd>List all existing Cisco 3600 instances.</dd> 
<dt><b>c3600 set_chassis &lt;instance_name&gt; &lt;chassis_name&gt;</b></dt> 
<dd>Set the chassis model. Possible values: 3620, 3640, 3660. The default is &quot;3640&quot;.</dd> 
<dt><b>c3600 set_iomem &lt;instance_name&gt; &lt;size&gt;</b></dt> 
<dd>Set the I/O mem size.</dd> 
<dt><b>c3600 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : cc&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c3600 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. cc01.1234.0000) or the standard format (e.g. cc:01:12:34:00:00).</dd> 
<dt><b>c3600 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c3600 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 2691 instances module (&quot;c2691&quot;)</b></dt> 

</dl> <dl> 
<dt><b>c2691 list</b></dt> 
<dd>List all existing Cisco 2691 instances.</dd> 
<dt><b>c2691 set_iomem &lt;instance_name&gt; &lt;size&gt;</b></dt> 
<dd>Set the I/O mem size.</dd> 
<dt><b>c2691 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : c0&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c2691 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. c001.1234.0000) or the standard format (e.g. c0:01:12:34:00:00).</dd> 
<dt><b>c2691 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.11)</dd> 
<dt><b>c2691 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 2600 instances module (&quot;c2600&quot;)</b></dt> 

</dl> <dl> 
<dt>Available since version 0.2.7-RC1.</dt> 
 
<dt><b>c2600 list</b></dt> 
<dd>List all existing Cisco 2600 instances.</dd> 
<dt><b>c2600 set_chassis &lt;instance_name&gt; &lt;chassis_name&gt;</b></dt> 
<dd>Set the chassis model. Possible values: 2610, 2611, 2620, 2621, 2610XM, 2611XM, 2620XM, 2621XM, 2650XM, 2651XM. The default is &quot;2610&quot;.</dd> 
<dt><b>c2600 set_iomem &lt;instance_name&gt; &lt;size&gt;</b></dt> 
<dd>Set the I/O mem size.</dd> 
<dt><b>c2600 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : c8&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c2600 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. c801.1234.0000) or the standard format (e.g. c8:01:12:34:00:00).</dd> 
<dt><b>c2600 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c2600 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Virtual Cisco 1700 instances module (&quot;c1700&quot;)</b></dt> 

</dl> <dl> 
<dt>Available since version 0.2.8-RC1.</dt> 
 
<dt><b>c1700 list</b></dt> 
<dd>List all existing Cisco 1700 instances.</dd> 
<dt><b>c1700 set_chassis &lt;instance_name&gt; &lt;chassis_name&gt;</b></dt> 
<dd>Set the chassis model. Possible values: 1710, 1720, 1721, 1750, 1751, 1760. The default is &quot;1720&quot;.</dd> 
<dt><b>c1700 set_iomem &lt;instance_name&gt; &lt;size&gt;</b></dt> 
<dd>Set the I/O mem size.</dd> 
<dt><b>c1700 get_mac_addr &lt;instance_name&gt;</b></dt> 
<dd>Get the base MAC address of the router. By default, the address is automatically generated with this pattern : d0&lt;instance_id&gt;.&lt;process_pid&gt;.0000 (Cisco format). (since version 0.2.11)</dd> 
<dt><b>c1700 set_mac_addr &lt;instance_name&gt; &lt;mac_addr&gt;</b></dt> 
<dd>Set the base MAC address of the router. The MAC address patern can be the Cisco format (e.g. d001.1234.0000) or the standard format (e.g. d0:01:12:34:00:00).</dd> 
<dt><b>c1700 set_system_id &lt;instance_name&gt; &lt;system_id&gt;</b></dt> 
<dd>Set the system id. (since version 0.2.8-RC3-community)</dd> 
<dt><b>c1700 show_hardware &lt;instance_name&gt;</b></dt> 
<dd>Display virtual hardware info about the instance.</dd>
</dl> <dl> 
<dt><b>Network Input/Output (NIO) module (&quot;nio&quot;)</b></dt> 

</dl> <dl> 
<dt><b>nio list</b></dt> 
<dd>List all exiting NIOs.</dd> 
<dt><b>nio create_udp &lt;nio_name&gt; &lt;local_port&gt; &lt;remote_host&gt; &lt;remote_port&gt;</b></dt> 
<dd>Create an UDP NIO with the specified parameters.</dd> 
<dt><b>nio create_udp_auto &lt;nio_name&gt; &lt;local_addr&gt; &lt;local_port_start&gt; &lt;local_port_end&gt;</b></dt> 
<dd>Create an auto UDP NIO. (since version 0.2.8-RC3-community)</dd> 
<dt><b>nio connect_udp_auto &lt;nio_name&gt; &lt;remote_host&gt; &lt;remote_port&gt;</b></dt> 
<dd>Connect an UDP Auto NIO to a remote host/port. (since version 0.2.8-RC3-community)</dd> 
<dt><b>nio create_unix &lt;nio_name&gt; &lt;local_file&gt; &lt;remote_file&gt;</b></dt> 
<dd>Create an UNIX NIO with the specified parameters.</dd> 
<dt><b>nio create_vde &lt;nio_name&gt; &lt;control_file&gt; &lt;local_file&gt;</b></dt> 
<dd>Create a VDE NIO with the specified parameters. VDE stands for &quot;Virtual Distributed Ethernet&quot; and is compatible with UML (User‐Mode‐Linux) switch.</dd> 
<dt><b>nio create_tap &lt;nio_name&gt; &lt;tap_device&gt;</b></dt> 
<dd>Create a TAP NIO. TAP devices are supported only on Linux and FreeBSD and require root access.</dd> 
<dt><b>nio create_gen_eth &lt;nio_name&gt; &lt;eth_device&gt;</b></dt> 
<dd>Create a generic ethernet NIO, using PCAP (0.9.4 and greater). It requires root access. Available if compiled with GEN_ETH.</dd> 
<dt><b>nio create_linux_eth &lt;nio_name&gt; &lt;eth_device&gt;</b></dt> 
<dd>Create a Linux ethernet NIO. It requires root access and is supported only on Linux platforms. Available if compiled with LINUX_ETH.</dd> 
<dt><b>nio create_null &lt;nio_name&gt;</b></dt> 
<dd>Create a Null NIO.</dd> 
<dt><b>nio create_fifo &lt;nio_name&gt;</b></dt> 
<dd>Create a Null NIO.</dd> 
<dt><b>nio crossconnect_fifo &lt;nio_name&gt; &lt;nio_name&gt;</b></dt> 
<dd>Establish a cross-connect between 2 FIFO NIO.</dd> 
<dt><b>nio rename &lt;nio_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename a NIO. (since version 0.2.11)</dd> 
<dt><b>nio delete &lt;nio_name&gt;</b></dt> 
<dd>Delete the specified NIO. The NIO can be deleted only when it is not anymore in use by another object.</dd> 
<dt><b>nio set_debug &lt;nio_name&gt; &lt;debug&gt;</b></dt> 
<dd>Enable/Disable debugging for the specified NIO. When debugging is enabled, received and emitted packets are displayed at screen. It is mainly used to debug interface drivers.</dd> 
<dt><b>nio bind_filter &lt;nio_name&gt; &lt;direction&gt; &lt;filter_name&gt;</b></dt> 
<dd>Bind a packet filter. Direction is 0 for receiving, 1 for sending, 2 for both. Filter <b>freq_drop</b> drops packets. Filter <b>capture</b> captures packets and is only available if compiled with GEN_ETH.</dd> 
<dt><b>nio unbind_filter &lt;nio_name&gt; &lt;direction&gt;</b></dt> 
<dd>Unbind a packet filter.</dd> 
<dt><b>nio setup_filter &lt;nio_name&gt; &lt;direction&gt; [&lt;a3&gt; [...&lt;a10&gt;]]</b></dt> 
<dd>Setup a packet filter for a given NIO. The arguments are passed on to the setup function of the filter. <br/> Filter <b>freq_drop</b> has 1 argument <b>&lt;frequency&gt;</b> . It will drop everything with a -1 frequency, drop every Nth packet with a positive frequency, or drop nothing. <br/> Filter <b>capture</b> has 2 arguments <b>&lt;link_type_name&gt; &lt;output_file&gt;</b> . It will capture packets to the target output file. The link type name is a case‐insensitive DLT_ name from the pcap library constants with the DLT_ part removed.</dd> 
<dt><b>nio get_stats &lt;nio_name&gt;</b></dt> 
<dd>Get statistics of a NIO. (since version 0.2.8-RC3-community)</dd> 
<dt><b>nio reset_stats &lt;nio_name&gt;</b></dt> 
<dd>Reset statistics of a NIO. (since version 0.2.8-RC3-community)</dd> 
<dt><b>nio set_bandwidth &lt;nio_name&gt; &lt;bandwidth&gt;</b></dt> 
<dd>Set bandwidth constraint. (since version 0.2.8-RC3-community)</dd>
</dl> <dl> 
<dt><b>NIO bridge module (&quot;nio_bridge&quot;)</b></dt> 

</dl> <dl> 
<dt><b>nio_bridge list</b></dt> 
<dd>List all NIO bridges.</dd> 
<dt><b>nio_bridge create &lt;bridge_name&gt;</b></dt> 
<dd>Create a NIO bridge. A NIO bridge acts as a shared media (a kind of hub).</dd> 
<dt><b>nio_bridge rename &lt;bridge_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename a NIO bridge. (since version 0.2.11)</dd> 
<dt><b>nio_bridge delete &lt;bridge_name&gt;</b></dt> 
<dd>Delete a NIO bridge.</dd> 
<dt><b>nio_bridge add_nio &lt;bridge_name&gt; &lt;nio_name&gt;</b></dt> 
<dd>Add a NIO as new port in a NIO bridge. The NIO must be created through the &quot;nio&quot; module.</dd> 
<dt><b>nio_bridge remove_nio &lt;bridge_name&gt; &lt;nio_name&gt;</b></dt> 
<dd>Remove the specified NIO as member of the NIO bridge.</dd>
</dl> <dl> 
<dt><b>Virtual Ethernet switch module (&quot;ethsw&quot;)</b></dt> 

</dl> <dl> 
<dt><b>ethsw list</b></dt> 
<dd>List all Ethernet switches.</dd> 
<dt><b>ethsw create &lt;switch_name&gt;</b></dt> 
<dd>Create a new Ethernet switch.</dd> 
<dt><b>ethsw rename &lt;switch_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename an Ethernet switch. (since version 0.2.11)</dd> 
<dt><b>ethsw delete &lt;switch_name&gt;</b></dt> 
<dd>Delete the specified Ethernet switch.</dd> 
<dt><b>ethsw add_nio &lt;switch_name&gt; &lt;nio_name&gt;</b></dt> 
<dd>Add a NIO as new port in an Ethernet switch. The NIO must be created through the &quot;nio&quot; module.</dd> 
<dt><b>ethsw remove_nio &lt;switch_name&gt; &lt;nio_name&gt;</b></dt> 
<dd>Remove the specified NIO as member of the Ethernet switch.</dd> 
<dt><b>ethsw set_access_port &lt;switch_name&gt; &lt;nio_name&gt; &lt;vlan_id&gt;</b></dt> 
<dd>Set the specified port as an ACCESS port in VLAN &lt;vlan_id&gt;.</dd> 
<dt><b>ethsw set_dot1q_port &lt;switch_name&gt; &lt;nio_name&gt; &lt;native_vlan&gt;</b></dt> 
<dd>Set the specified port as a 802.1Q trunk port, with native VLAN &lt;native_vlan&gt;.</dd> 
<dt><b>ethsw set_qinq_port &lt;switch_name&gt; &lt;nio_name&gt; &lt;outer_vlan&gt;</b></dt> 
<dd>Set the specified port as a trunk (QinQ) port. (since version 0.2.3-RC3-community)</dd> 
<dt><b>ethsw clear_mac_addr_table &lt;switch_name&gt;</b></dt> 
<dd>Clear the MAC address table.</dd> 
<dt><b>ethsw show_mac_addr_table &lt;switch_name&gt;</b></dt> 
<dd>Show the MAC address table (output format: Ethernet address, VLAN, NIO)</dd>
</dl> <dl> 
<dt><b>Virtual ATM switch module (&quot;atmsw&quot;)</b></dt> 

</dl> <dl> 
<dt><b>atmsw list</b></dt> 
<dd>List all ATM switches.</dd> 
<dt><b>atmsw create &lt;switch_name&gt;</b></dt> 
<dd>Create a new ATM switch.</dd> 
<dt><b>atmsw rename &lt;switch_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename an ATM switch. (since version 0.2.11)</dd> 
<dt><b>atmsw delete &lt;switch_name&gt;</b></dt> 
<dd>Delete the specified ATM switch.</dd> 
<dt><b>atmsw create_vpc &lt;switch_name&gt; &lt;input_nio&gt; &lt;input_vpi&gt; &lt;output_nio&gt; &lt;output_vpi&gt;</b></dt> 
<dd>Create a new Virtual Path connection (unidirectional).</dd> 
<dt><b>atmsw delete_vpc &lt;switch_name&gt; &lt;input_nio&gt; &lt;input_vpi&gt; &lt;output_nio&gt; &lt;output_vpi&gt;</b></dt> 
<dd>Delete a Virtual Path connection (unidirectional).</dd> 
<dt><b>atmsw create_vcc &lt;switch_name&gt; &lt;input_nio&gt; &lt;input_vpi&gt; &lt;input_vci&gt; &lt;output_nio&gt; &lt;output_vpi&gt; &lt;output_vci&gt;</b></dt> 
<dd>Create a new Virtual Channel connection (unidirectional).</dd> 
<dt><b>atmsw delete_vcc &lt;switch_name&gt; &lt;input_nio&gt; &lt;input_vpi&gt; &lt;input_vci&gt; &lt;output_nio&gt; &lt;output_vpi&gt; &lt;output_vci&gt;</b></dt> 
<dd>Delete a Virtual Channel connection (unidirectional).</dd>
</dl> <dl> 
<dt><b>Virtual ATM bridge module (&quot;atm_bridge&quot;)</b></dt> 

</dl> <dl> 
<dt>Available since version 0.2.8-RC2.</dt> 
 
<dt><b>atm_bridge list</b></dt> 
<dd>List all ATM bridges.</dd> 
<dt><b>atm_bridge create &lt;bridge_name&gt;</b></dt> 
<dd>Create a new ATM bridge.</dd> 
<dt><b>atm_bridge rename &lt;bridge_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename an ATM bridge. (since version 0.2.11)</dd> 
<dt><b>atm_bridge delete &lt;bridge_name&gt;</b></dt> 
<dd>Delete an ATM bridge.</dd> 
<dt><b>atm_bridge configure &lt;bridge_name&gt; &lt;eth_nio&gt; &lt;atm_nio&gt; &lt;vpi&gt; &lt;vci&gt;</b></dt> 
<dd>Configure an ATM bridge.</dd> 
<dt><b>atm_bridge unconfigure &lt;bridge_name&gt;</b></dt> 
<dd>Unconfigure an ATM bridge.</dd>
</dl> <dl> 
<dt><b>Virtual Frame‐Relay switch module (&quot;frsw&quot;)</b></dt> 

</dl> <dl> 
<dt><b>frsw list</b></dt> 
<dd>List all Frame‐Relay switches.</dd> 
<dt><b>frsw create &lt;switch_name&gt;</b></dt> 
<dd>Create a new Frame‐Relay switch.</dd> 
<dt><b>frsw rename &lt;switch_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename a Frame-Relay switch. (since version 0.2.11)</dd> 
<dt><b>frsw delete &lt;switch_name&gt;</b></dt> 
<dd>Delete the specified Frame‐Relay switch. frsw create_vc &lt;switch_name&gt; &lt;input_nio&gt; &lt;input_dlci&gt; &lt;output_nio&gt; &lt;output_dlci&gt; Create a new Virtual Circuit connection (unidirectional).</dd> 
<dt><b>frsw delete_vc &lt;switch_name&gt; &lt;input_nio&gt; &lt;input_dlci&gt; &lt;output_nio&gt; &lt;output_dlci&gt;</b></dt> 
<dd>Delete a Virtual Circuit connection (unidirectional).</dd>
</dl> <dl> 
<dt><b>Object store module (&quot;object_store&quot;)</b></dt> 

</dl> <dl> 
<dt>Available since version 0.2.8-RC2.</dt> 
 
<dt><b>object_store write &lt;object_name&gt; &lt;data&gt;</b></dt> 
<dd>Write an object, data provided in base64 encoding.</dd> 
<dt><b>object_store read &lt;object_name&gt;</b></dt> 
<dd>Read an object and return data in base64 encoding.</dd> 
<dt><b>object_store rename &lt;object_name&gt; &lt;new_name&gt;</b></dt> 
<dd>Rename an object. (since version 0.2.11)</dd> 
<dt><b>object_store delete &lt;object_name&gt;</b></dt> 
<dd>Delete an object from the store.</dd> 
<dt><b>object_store delete_all</b></dt> 
<dd>Delete all objects from the store</dd> 
<dt><b>object_store list</b></dt> 
<dd>Object list.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please send bug reports to <a href="https://github.com/GNS3/dynamips/issues">https://github.com/GNS3/dynamips/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dynamips</b>(1), <b>nvram_export</b>(1), <b>dynagen</b>(1), <b>dynagui</b>(1) <br/> <a href="http://www.gns3.net/dynamips/">http://www.gns3.net/dynamips/</a> <br/> <a href="http://forum.gns3.net/">http://forum.gns3.net/</a> <br/> <a href="https://github.com/GNS3/dynamips">https://github.com/GNS3/dynamips</a></p> <h2>OLD WEBSITES</h2>
<p><a href="http://www.ipflow.utc.fr/index.php/">http://www.ipflow.utc.fr/index.php/</a> <br/> <a href="http://www.ipflow.utc.fr/blog/">http://www.ipflow.utc.fr/blog/</a> <br/> <a href="http://hacki.at/7200emu/index.php">http://hacki.at/7200emu/index.php</a></p> <h2>AUTHOR</h2>
<p><b>dynamips</b> is being maintained by Flávio J. Saraiva &lt;flaviojs2005@gmail.com&gt;. This manual page was initially written by Erik Wenzel &lt;erik@debian.org&gt; for the Debian GNU/Linux system.</p>
