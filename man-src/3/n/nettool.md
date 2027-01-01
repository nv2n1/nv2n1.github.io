---
title: "nettool(3)"
name: "nettool"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nettool/"
description: "nettool – Tools for networked applications"
---

<p>nettool – Tools for networked applications</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require nettool ?0.5.4?</p><p>package require twapi 3.1</p><p>package require ip 0.2</p><p>package require platform 0.2</p><p>::cat filename</p><p>::nettool::allocate_port startingport</p><p>::nettool::arp_table</p><p>::nettool::broadcast_list</p><p>::nettool::claim_port port ?protocol?</p><p>::nettool::cpuinfo args</p><p>::nettool::find_port startingport</p><p>::nettool::hwid_list</p><p>::nettool::ip_list</p><p>::nettool::mac_list</p><p>::nettool::network_list</p><p>::nettool::port_busy port</p><p>::nettool::release_port port ?protocol?</p><p>::nettool::status</p><p>::nettool::user_data_root appname</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>nettool</b> package consists of a Pure-tcl set of tools to perform common network functions that would normally require different packages or calls to exec, in a standard Tcl interface. At present nettool has reference implementations for the following operating systems: Windows, MacOSX, and Linux (debian).</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::cat</b> <i>filename</i></dt> 
<dd>Dump the contents of a file as a result.</dd> 
<dt><b>::nettool::allocate_port</b> <i>startingport</i></dt> 
<dd>Attempt to allocate <i>startingport</i>, or, if busy, advance the port number sequentially until a free port is found, and claim that port. This command uses a built-in database of known ports to avoid returning a port which is in common use. (For example: http (80))</dd> 
<dt><b>::nettool::arp_table</b></dt> 
<dd>Dump the contents of this computer's Address Resolution Protocol (ARP) table. The result will be a Tcl formatted list: <i>macid</i> <i>ipaddrlist</i> ...</dd> 
<dt><b>::nettool::broadcast_list</b></dt> 
<dd>Returns a list of broadcast addresses (suitable for UDP multicast) that this computer is associated with.</dd> 
<dt><b>::nettool::claim_port</b> <i>port</i> ?<i>protocol</i>?</dt> 
<dd>Mark <i>port</i> as busy, optionally as either <b>tcp</b> (default) or <b>udp</b>.</dd> 
<dt><b>::nettool::cpuinfo</b> <i>args</i></dt> 
<dd>If no arguments are given, return a key/value list describing the CPU of the present machine. Included in the matrix is info on the number of cores/processors that are available for parallel tasking, installed physical RAM, and processor family. <p>The exact contents are platform specific.</p> <p>For Linux, information is drawn from /proc/cpuinfo and /proc/meminfo.</p> <p>For MacOSX, information is drawn from sysctl</p> <p>For Windows, information is draw from TWAPI.</p> <p>If arguments are given, the result with be a key/value list limited to the fields requested.</p> <p>Canonical fields for all platforms:</p> </dd>
</dl> <dl> 
<dt>cpus</dt> 
<dd>Count of CPUs/cores/execution units</dd> 
<dt>speed</dt> 
<dd>Clock speed of processor(s) in Mhz</dd> 
<dt>memory</dt> 
<dd>Installed RAM (in MB)</dd> 
<dt>vendor</dt> 
<dd>Manufacturer</dd>
</dl> <dl> 
<dt><b>::nettool::find_port</b> <i>startingport</i></dt> 
<dd>Return <i>startingport</i> if it is available, or the next free port after <i>startingport</i>. Note: Unlike <b>::nettool::allocate_port</b>, this command does not claim the port. <p>This command uses a built-in database of known ports to avoid returning a port which is in common use. (For example: http (80))</p> </dd> 
<dt><b>::nettool::hwid_list</b></dt> 
<dd>Return a list of hardware specific identifiers from this computer. The source and content will vary by platform. <p>For MacOSX, the motherboard serial number and macids for all network devices is returned.</p> <p>For Windows, the volume serial number of C and macids for all network devices is returned.</p> <p>For Linux, macids for all network devices is returned.</p> </dd> 
<dt><b>::nettool::ip_list</b></dt> 
<dd>Return a list of IP addresses associated with this computer.</dd> 
<dt><b>::nettool::mac_list</b></dt> 
<dd>Return a list of MACIDs for the network cards attached to this machine. The MACID of the primary network card is returned first.</dd> 
<dt><b>::nettool::network_list</b></dt> 
<dd>Return a list of networks associated with this computer. Networks are formated with <b>ip::nativeToPrefix</b>.</dd> 
<dt><b>::nettool::port_busy</b> <i>port</i></dt> 
<dd>Return true if <i>port</i> is claimed, false otherwise.</dd> 
<dt><b>::nettool::release_port</b> <i>port</i> ?<i>protocol</i>?</dt> 
<dd>Mark <i>port</i> as not busy, optionally as either <b>tcp</b> (default) or <b>udp</b>.</dd> 
<dt><b>::nettool::status</b></dt> 
<dd>Return a key/value list describing the status of the computer. The output is designed to be comparable to the output of <b>top</b> for all platforms. <p>Common fields include:</p> </dd>
</dl> <dl> 
<dt>load</dt> 
<dd>Processes per processing unit</dd> 
<dt>memory_total</dt> 
<dd>Total physical RAM (MB)</dd> 
<dt>memory_free</dt> 
<dd>Total physical RAM unused (MB)</dd>
</dl> <dl> 
<dt><b>::nettool::user_data_root</b> <i>appname</i></dt> 
<dd>Return a fully qualified path to a folder where <i>appname</i> should store it's data. The path is not created, only computed, by this command.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>odie</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>nettool, odie</p> <h2>CATEGORY</h2>
<p>System</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015-2018 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
